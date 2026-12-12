import asyncio
import os

from dotenv import load_dotenv
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from app.models import Base


async def main():
    load_dotenv()
    test_url = os.getenv("TEST_DATABASE_URL")

    if not test_url:
        raise ValueError("TEST_DATABASE_URL is not set")

    engine = create_async_engine(test_url)

    try:
        async with engine.begin() as conn:
            db_name = await conn.scalar(
                text("SELECT current_database()")
            )

            if db_name != "ai_life_test":
                raise ValueError("Wrong test database!")

            await conn.run_sync(Base.metadata.create_all)

        print("Таблицы тестовой БД готовы!")

    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())