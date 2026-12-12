from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.category_repository import get_all_categories
from app.schemas import CategoryResponse

category = APIRouter(prefix="/categories")

@category.get(path="", response_model=list[CategoryResponse])
async def get_categories(session: AsyncSession = Depends(get_db)):
    return await get_all_categories(session= session)
