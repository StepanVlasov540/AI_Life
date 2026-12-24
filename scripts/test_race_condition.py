import asyncio

import httpx

async def post_doc(client: httpx.AsyncClient):
    response = await client.post(
        "http://127.0.0.1:8002/knowledge",
        json={
          "user_id": 1,
          "title": "Транзакции PostgreSQL",
          "content": "Транзакция представляет собой последовательность операций с базой данных. COMMIT фиксирует изменения, а ROLLBACK отменяет незавершённые изменения. Ограничения UNIQUE обеспечивают уникальность данных даже при конкурентных запросах."
        }
    )

    return response

async def main():

    async with httpx.AsyncClient(timeout=120) as client:

        results = await asyncio.gather(
            post_doc(client),
            post_doc(client),
            post_doc(client),
            post_doc(client),
            post_doc(client)
        )

        for key, response in enumerate(results):
            print(key, "-----", response.text, " - -- ", response.status_code)

if __name__ == "__main__":
    asyncio.run(main())