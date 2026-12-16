import asyncio

from ollama import AsyncClient


async def main():
    client = AsyncClient(host="http://localhost:11434")

    texts =[
        "Python высокоуровневый язык, в котором очень простой синтаксис по сравнению с другими языками.",
        "Docker позволяет открывать приложения в контейнере",
        "PostgreSQL очень классная бд, которая схожа на sql и имеет похожий синтаксис."
    ]

    response = await client.embed(
        model="embeddinggemma-2:270m",
        input=texts,
    )

    for vector in response.embeddings:
        print(len(vector))

    print(len(response.embeddings))

    assert len(texts) == len(response.embeddings)

if __name__ == "__main__":
    asyncio.run(main())