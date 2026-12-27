import pytest

from unittest.mock import AsyncMock

from sqlalchemy.ext.asyncio import AsyncSession

from app.models import KnowledgeDocument
from app.exceptions import KnowledgeDocumentNotFoundErrorDocId
from app.services.knowledge_processing_service import (
    get_knowledge_document_by_document_id
)

@pytest.mark.asyncio
async def test_get_existing_document():
    session = AsyncMock(spec=AsyncSession)

    document = KnowledgeDocument(
        id = 25,
        user_id = 1,
        title = "test",
        content = "test",
        content_hash = "test",
        status = "pending"
    )

    session.get.return_value = document
    awaited_document = await get_knowledge_document_by_document_id(document.id, session)

    assert awaited_document is document
    session.get.assert_awaited_once_with(KnowledgeDocument, document.id)

@pytest.mark.asyncio
async def test_get_missing_document():
    session = AsyncMock(spec=AsyncSession)
    session.get.return_value = None

    with pytest.raises(KnowledgeDocumentNotFoundErrorDocId) as exc_info:
        await get_knowledge_document_by_document_id(doc_id=999, session=session)

    assert exc_info.value.doc_id == 999

    session.get.assert_awaited_once_with(KnowledgeDocument, 999)

@pytest.mark.asyncio
async def test_get_document_database_error():
    session = AsyncMock(spec=AsyncSession)
    session.get.side_effect = ConnectionError("Database unavailable")

    with pytest.raises(ConnectionError):
        await get_knowledge_document_by_document_id(doc_id=999, session=session)

    session.get.assert_awaited_once_with(KnowledgeDocument, 999)