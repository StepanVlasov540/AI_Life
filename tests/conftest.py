import asyncio
import os

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.database import DB_URL

TEST_DB_URL = os.getenv("TEST_DATABASE_URL")


if TEST_DB_URL is None:
    raise ValueError("TEST_DB is not set")


test_engine = create_async_engine(
    TEST_DB_URL
)

TestSessionLocal = async_sessionmaker(
    bind=test_engine,
    expire_on_commit=False
)

if DB_URL == TEST_DB_URL:
    raise ValueError(
        "Test database must differ from production database"
    )

async def check_database():
    async with test_engine.connect() as connection:
        database_name = await connection.scalar(
            text("SELECT current_database()")
        )

    assert database_name == "ai_life_test"


async def get_test_db():
    async with TestSessionLocal() as test_session:
        yield test_session

if __name__ == "__main__":
    result = (
        asyncio.run(check_database()))
    print(result)
