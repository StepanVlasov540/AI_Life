import os

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.exceptions import KnowledgeDocumentNotFoundErrorDocId
from app.models import KnowledgeChunk, KnowledgeDocument
from app.repositories.knowledge_repository import get_knowledge_documents_by_id, create_knowledge_chunks_repository
from app.services.embedding_service import get_chunks_with_embeddings

async def get_knowledge_document_by_document_id(doc_id: int, session: AsyncSession) -> KnowledgeDocument:
    result = await get_knowledge_documents_by_id(doc_id = doc_id, session = session)
    if result is None:
        raise KnowledgeDocumentNotFoundErrorDocId(doc_id)

    return result

async def process_knowledge_document(document_id: int) -> None:
    database_url = os.environ["DATABASE_URL"]

    engine = create_async_engine(database_url)

    session_factory = async_sessionmaker(
        engine,
        expire_on_commit=False
    )

    try:

        async with session_factory() as session:
            document = await get_knowledge_document_by_document_id(doc_id=document_id, session=session)

            if document.status == "ready":
                return None

            document_content = document.content
            document.status = "processing"

            await session.commit()


        list_chunks = await get_chunks_with_embeddings(document_content)

        async with session_factory() as session:
            document = await get_knowledge_document_by_document_id(doc_id=document_id, session=session)

            knowledge_chunks = [
                KnowledgeChunk(
                    content=content_chunk,
                    embedding=embedding_chunk,
                    document_id=document.id,
                    position=position
                )
                for position, (content_chunk, embedding_chunk) in enumerate(list_chunks)
            ]

            await create_knowledge_chunks_repository(knowledge_chunks=knowledge_chunks, session=session)

            document.status = "ready"
            document.error_message = None

            await session.commit()

    except KnowledgeDocumentNotFoundErrorDocId:
        raise

    except Exception as exc:
        async with session_factory() as session:
            document = await get_knowledge_documents_by_id(doc_id=document_id, session=session)

            if document and document.status == "processing":

                document.status = "failed"
                document.error_message = f"{type(exc).__name__}: {exc}"

                await session.commit()

        raise

    finally:
        await engine.dispose()
