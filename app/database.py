import os

from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio import async_sessionmaker
load_dotenv()

DB_URL = os.getenv("DATABASE_URL")


if DB_URL is None:
    raise ValueError("DATABASE_URL is not set")

engine = create_async_engine(
    DB_URL
)

SessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False
)


async def get_db():
    async with SessionLocal() as session:
        yield session
