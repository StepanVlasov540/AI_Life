import asyncio

from ollama import AsyncClient


async def main():
    client = AsyncClient(host="http://localhost:11434", timeout=60.0)

    response = await client.chat(
        model="qwen3:1.7b",
        messages=[
            {
                "role": "system",
                "content": (
                    "Ты финансовый помощник. "
                    "Отвечай на русском языке. "
                    "Не придумывай финансовые показатели."
                ),
            },
            {
                "role": "user",
                "content": (
                    "Доход за октябрь: 2500 BYN. "
                    "Расход: 700 BYN. "
                    "Баланс: 1800 BYN. "
                    "Объясни финансовую ситуацию простыми словами."
                ),
            },
        ],
        think=False,
        options={"num_predict": 250},
    )

    print(response.message.content)


if __name__ == "__main__":
    asyncio.run(main())