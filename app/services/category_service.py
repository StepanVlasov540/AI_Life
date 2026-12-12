from sqlalchemy.ext.asyncio import AsyncSession

from app.exceptions import CategoryNotFoundError
from app.models import Category
from app.repositories.category_repository import get_category_by_id_repository


async def get_category_by_id(category_id: int, session: AsyncSession) -> Category:
    category = await get_category_by_id_repository(category_id = category_id, session = session)

    if not category:
        raise CategoryNotFoundError(category_id= category_id)

    return category

