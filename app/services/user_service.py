from sqlalchemy.ext.asyncio import AsyncSession

from app.exceptions import UserNotFoundError
from app.models import User
from app.repositories.user_repository import get_user_by_id_repository, add_user_to_session
from app.schemas import UserCreate


async def get_user_by_id(user_id: int, session: AsyncSession):
    user = await get_user_by_id_repository(user_id = user_id, session = session)

    if not user:
        raise UserNotFoundError(user_id = user_id)

    return user

async def create_user(data: UserCreate, session: AsyncSession):
    new_user = User(
        username = data.username,
        password_hash = data.password
    )

    await add_user_to_session(user=new_user, session=session)
    await session.commit()

    return new_user