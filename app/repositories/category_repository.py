from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Category

async def get_category_by_id_repository(category_id: int, session: AsyncSession) -> Category | None:
    result = await session.execute(
        select(Category).where(Category.id == category_id)
    )

    return result.scalar_one_or_none()


async def get_all_categories(session: AsyncSession) -> Sequence[Category]:
    result = await session.execute(
        select(Category)
    )

    return result.scalars().all()
