from fastapi import Depends, Query, APIRouter
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import MonthlyReportResponse
from app.services.report_service import get_monthly_report

report = APIRouter(prefix="/reports")

@report.get(path="/monthly", response_model=MonthlyReportResponse)
async def monthly_report(
    user_id: int = Query(gt=0),
    year: int = Query(gt=2000, lt=2100),
    month: int = Query(ge=1, le=12),
    session: AsyncSession = Depends(get_db)
):
    return await get_monthly_report(
        user_id=user_id,
        year=year,
        month=month,
        session=session
    )