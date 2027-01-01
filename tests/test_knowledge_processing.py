import os

import pytest

from unittest.mock import AsyncMock, MagicMock, patch

from sqlalchemy.ext.asyncio import AsyncSession, AsyncEngine

from app.models import KnowledgeDocument, KnowledgeChunk
from app.exceptions import KnowledgeDocumentNotFoundErrorDocId, OllamaConnectionError
from app.services.knowledge_processing_service import (
    get_knowledge_document_by_document_id,
    process_knowledge_document
)

def save_status(history: list[str], current_document: KnowledgeDocument) -> None:
    history.append(current_document.status)

@pytest.fixture
def document():
    return KnowledgeDocument(
        id=25,
        user_id=1,
        title="Test document",
        content="Test content",
        content_hash="test_hash",
        status="pending",
        error_message=None
    )

@pytest.fixture
def session():
    return AsyncMock(spec=AsyncSession)

@pytest.fixture
def engine():
    return MagicMock(spec=AsyncEngine)


@pytest.fixture
def processing_environment(session, engine):
    with (
        patch.dict(
            os.environ,
            {"DATABASE_URL": "test_database"}
        ),
        patch(
            "app.services.knowledge_processing_service.create_async_engine",
            return_value=engine
        ),
        patch(
            "app.services.knowledge_processing_service.async_sessionmaker",
        ) as mock_sessionmaker,
        patch(
            "app.services.knowledge_processing_service.get_chunks_with_embeddings",
            new_callable=AsyncMock
        ) as mock_chunks_embedding,
        patch(
            "app.services.knowledge_processing_service.create_knowledge_chunks_repository",
            new_callable=AsyncMock
        ) as mock_create_chunks
    ):
        factory = mock_sessionmaker.return_value
        factory.return_value.__aenter__.return_value = session

        yield {
            "embedding": mock_chunks_embedding,
            "chunks_create": mock_create_chunks
        }


@pytest.mark.asyncio
async def test_process_already_ready_document(document, session, engine, processing_environment):

    session.get.return_value = document
    document.status="ready"

    await process_knowledge_document(document_id=document.id)

    session.get.assert_awaited_once_with(KnowledgeDocument, document.id)
    assert document.status == "ready"
    processing_environment["embedding"].assert_not_called()
    processing_environment["chunks_create"].assert_not_called()
    session.commit.assert_not_called()
    engine.dispose.assert_awaited_once()

@pytest.mark.parametrize("doc_id", [1, 25, 100, 999])
@pytest.mark.asyncio
async def test_process_document_success(
    doc_id, document, session, engine, processing_environment
):
    document.id = doc_id
    document.status = "pending"
    document.error_message = "Previous processing error"
    chunks = [
        ("First chunk", [0.1] * 768),
        ("Second chunk", [0.2] * 768)
    ]

    session.get.return_value = document

    processing_environment["embedding"].return_value = chunks

    history = []

    session.commit.side_effect = lambda: save_status(history=history, current_document=document)

    await process_knowledge_document(document_id=document.id)

    assert document.status == "ready"
    assert document.error_message is None
    assert history == ["processing", "ready"]

    assert session.get.await_count == 2
    assert session.commit.await_count == 2
    processing_environment["chunks_create"].assert_awaited_once()

    processing_environment["embedding"].assert_awaited_once_with(document.content)

    create_chunks_args = processing_environment["chunks_create"].await_args
    created_chunks = create_chunks_args.kwargs["knowledge_chunks"]

    assert len(created_chunks) == len(chunks)

    for index, (created_chunk, (exp_content, exp_embed)) in enumerate(zip(created_chunks, chunks)):
        assert isinstance(created_chunk, KnowledgeChunk)
        assert created_chunk.content == exp_content
        assert created_chunk.position == index
        assert created_chunk.document_id == document.id
        assert created_chunk.embedding == exp_embed

    engine.dispose.assert_awaited_once()


@pytest.mark.asyncio
async def test_get_existing_document(
        session, document
):
    session.get.return_value = document
    awaited_document = await get_knowledge_document_by_document_id(document.id, session)

    assert awaited_document is document
    session.get.assert_awaited_once_with(KnowledgeDocument, document.id)


@pytest.mark.asyncio
async def test_get_missing_document(
        session
):
    session.get.return_value = None

    with pytest.raises(KnowledgeDocumentNotFoundErrorDocId) as exc_info:
        await get_knowledge_document_by_document_id(doc_id=999, session=session)

    assert exc_info.value.doc_id == 999

    session.get.assert_awaited_once_with(KnowledgeDocument, 999)


@pytest.mark.asyncio
async def test_get_document_database_error(
        session
):
    session.get.side_effect = ConnectionError("Database unavailable")

    with pytest.raises(ConnectionError):
        await get_knowledge_document_by_document_id(doc_id=999, session=session)

    session.get.assert_awaited_once_with(KnowledgeDocument, 999)


@pytest.mark.asyncio
async def test_process_document_embedding_error(
    document, session, engine, processing_environment
):
    document.status = "pending"
    history = []
    error = OllamaConnectionError()

    session.get.return_value = document

    session.commit.side_effect = lambda : save_status(history=history, current_document=document)

    processing_environment["embedding"].side_effect = error

    with pytest.raises(OllamaConnectionError) as exc_info:
        await process_knowledge_document(document_id=document.id)

    assert exc_info.value is error

    assert document.status == "failed"
    assert document.error_message == f"{type(error).__name__}: {error}"

    assert history == ["processing", "failed"]

    assert session.get.await_count == 2
    assert session.commit.await_count == 2
    processing_environment["chunks_create"].assert_not_called()

    processing_environment["embedding"].assert_awaited_once_with(document.content)

    engine.dispose.assert_awaited_once()


@pytest.mark.asyncio
async def test_process_document_not_found(
        session, engine, processing_environment
):

    session.get.return_value = None

    with pytest.raises(KnowledgeDocumentNotFoundErrorDocId) as exc_info:
        await process_knowledge_document(999)

    assert exc_info.value.doc_id == 999
    session.get.assert_awaited_once_with(KnowledgeDocument, 999)
    processing_environment["embedding"].assert_not_called()
    processing_environment["chunks_create"].assert_not_called()
    session.commit.assert_not_called()
    engine.dispose.assert_awaited_once()
