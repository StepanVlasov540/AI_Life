from sqlalchemy.ext.asyncio import AsyncSession
from app.models import KnowledgeChunk

async def create_knowledge_chunks_repository(knowledge_chunks: list[KnowledgeChunk], session: AsyncSession) -> None:

    session.add_all(knowledge_chunks)
    await session.commit()