from fastapi import Depends, Query, APIRouter
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.services.ai_service import get_ai_report_monthly

ai_report = APIRouter(prefix="/ai/reports")

@ai_report.get(path="/monthly")
async def ai_monthly_report(
    user_id: int = Query(gt=0),
    year: int = Query(gt=2000, lt=2100),
    month: int = Query(ge=1, le=12),
    session: AsyncSession = Depends(get_db)
):
    return await get_ai_report_monthly(
        user_id=user_id,
        year=year,
        month=month,
        session=session
    )