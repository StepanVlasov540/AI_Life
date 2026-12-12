from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.user_repository import get_all_users
from app.schemas import UserResponse

user = APIRouter(prefix="/users")

@user.get(path="", response_model=list[UserResponse])
async def get_users(session: AsyncSession = Depends(get_db)):
    return await get_all_users(session= session)

