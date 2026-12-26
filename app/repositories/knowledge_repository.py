from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import KnowledgeChunk, KnowledgeDocument


async def create_knowledge_chunks_repository(knowledge_chunks: list[KnowledgeChunk], session: AsyncSession) -> None:

    session.add_all(knowledge_chunks)

async def get_chunks_by_user_id(
    user_id: int,
    embedding_query: Sequence[float],
    top_k: int,
    session: AsyncSession
):
    distance = KnowledgeChunk.embedding.cosine_distance(embedding_query)

    chunks = await session.execute(
        select(KnowledgeChunk, distance.label("distance"), KnowledgeDocument.id, KnowledgeDocument.title)
        .join(KnowledgeDocument, KnowledgeChunk.document_id == KnowledgeDocument.id)
        .where(
            KnowledgeDocument.user_id == user_id,
            KnowledgeDocument.status == "ready"
        )
        .order_by(distance)
        .limit(top_k)
    )

    return chunks.all()

async def get_knowledge_documents_user_id(user_id: int, session: AsyncSession):
    result = await session.execute(
        select(KnowledgeDocument).where(KnowledgeDocument.user_id == user_id)
    )

    return result.scalars().all()

async def get_knowledge_documents_by_hash(user_id: int, content_hash:str ,session: AsyncSession):
    result = await session.execute(
        select(KnowledgeDocument).where(KnowledgeDocument.user_id == user_id, KnowledgeDocument.content_hash == content_hash)
    )

    return result.scalar_one_or_none()

async def get_knowledge_documents_by_id(doc_id: int ,session: AsyncSession):
    result = await session.get(KnowledgeDocument, doc_id)

    return result

async def add_document_to_session(document: KnowledgeDocument, session: AsyncSession):
    session.add(document)