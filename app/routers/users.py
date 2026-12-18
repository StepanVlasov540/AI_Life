from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from watchfiles import awatch

from app.database import get_db
from app.repositories.user_repository import get_all_users
from app.schemas import UserResponse, UserCreate
from app.services.user_service import create_user

user = APIRouter(prefix="/users")

@user.get(path="", response_model=list[UserResponse])
async def get_users(session: AsyncSession = Depends(get_db)):
    return await get_all_users(session= session)

@user.post(path="", response_model=UserResponse)
async def create_user_router(userData: UserCreate, session: AsyncSession = Depends(get_db)):
    return await create_user(data = userData , session= session)