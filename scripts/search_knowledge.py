import asyncio

from ollama import AsyncClient
from sqlalchemy import select

from app.database import SessionLocal
from app.models import KnowledgeChunk


async def search_knowledge(
    query: str,
    user_id: int,
    top_k: int
):
    client = AsyncClient(host="http://localhost:11434")

    result = await client.embed(
        model="embeddinggemma-2:270m",
        input=query
    )

    async with SessionLocal() as session:


        embedding_query = result.embeddings[0]
        distance = KnowledgeChunk.embedding.cosine_distance(embedding_query)


        stmt = (
            select(KnowledgeChunk, distance.label("distance"))
            .where(KnowledgeChunk.user_id == user_id)
            .order_by(
                distance
            )
            .limit(top_k)

        )

        result = await session.execute(stmt)

        for knowledge_chunk, distance in result.all():
            print(f"chunk: {knowledge_chunk.content} - similarity {1 - distance}")

asyncio.run(
    search_knowledge(
        query="Как заставить нейросеть отвечать на основе моих документов?",
        user_id=1,
        top_k=3
    )
)