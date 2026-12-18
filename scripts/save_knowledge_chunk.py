import asyncio

from ollama import AsyncClient

from app.database import SessionLocal
from app.models import KnowledgeChunk
texts = [
    "Docker Volume позволяет хранить данные независимо от жизненного цикла контейнера. При удалении контейнера данные в именованном томе сохраняются и могут быть подключены к новому контейнеру.",

    "Индексы PostgreSQL позволяют ускорить поиск записей в таблицах. Вместо полного перебора строк база данных может использовать индекс для быстрого нахождения необходимых данных.",

    "Redis представляет собой хранилище данных в оперативной памяти. Его используют для кеширования результатов запросов, хранения пользовательских сессий и реализации очередей задач.",

    "RAG позволяет языковой модели использовать информацию из внешней базы знаний. Перед генерацией ответа система находит релевантные документы и передаёт их в контекст модели.",

    "JWT представляет собой подписанный токен, который используется для аутентификации пользователей. Сервер может проверить подпись токена и получить идентификатор пользователя."
]

async def save_knowledge(content: str, embedding: list[float], user_id: int):
    new_chunk = KnowledgeChunk(
        content = content,
        embedding = embedding,
        user_id = user_id
    )

    async with SessionLocal() as session:

        session.add(new_chunk)
        await session.commit()

    return new_chunk


async def main():
    client = AsyncClient(host="http://localhost:11434")
    for text in texts:
        response = await client.embed(
            model = "embeddinggemma-2:270m",
            input = text
        )

        embedding = response.embeddings[0]

        await save_knowledge(text, embedding, user_id=1)



if __name__ == "__main__":
    asyncio.run(main())