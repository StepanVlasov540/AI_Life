from sqlalchemy.ext.asyncio import AsyncSession

from app.exceptions import UserNotFoundError
from app.repositories.user_repository import get_user_by_id_repository


async def get_user_by_id(user_id: int, session: AsyncSession):
    user = await get_user_by_id_repository(user_id = user_id, session = session)

    if not user:
        raise UserNotFoundError(user_id = user_id)

    return user
