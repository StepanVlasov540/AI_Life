from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from collections.abc import Sequence
from app.models import User


async def get_user_by_id_repository(user_id: int, session: AsyncSession) -> User | None:
    result = await session.execute(
        select(User).where(User.id == user_id)
    )

    return result.scalar_one_or_none()

async def get_all_users(session: AsyncSession) -> Sequence[User]:
    result = await session.execute(
        select(User)
    )

    return result.scalars().all()

async def add_user_to_session(user: User, session: AsyncSession):
    session.add(user)