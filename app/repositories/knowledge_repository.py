from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import KnowledgeChunk

async def create_knowledge_chunks_repository(knowledge_chunks: list[KnowledgeChunk], session: AsyncSession) -> None:

    session.add_all(knowledge_chunks)
    await session.commit()


async def get_chunks_by_user_id(user_id: int, embedding_query: Sequence[float], top_k:int, session: AsyncSession):
    distance = KnowledgeChunk.embedding.cosine_distance(embedding_query)

    chunks = await session.execute(
        select(KnowledgeChunk, distance.label("distance"))
        .where(KnowledgeChunk.user_id == user_id)
        .limit(top_k)
        .order_by(distance)
    )

    return chunks