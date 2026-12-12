from datetime import timezone
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.report_repository import expense_by_categories, calculate_monthly_totals
from app.services.user_service import get_user_by_id

from datetime import datetime

def date_statement( month: int, year: int):

    if 0 < month < 12:
        date_start = datetime(year, month, 1, tzinfo = timezone.utc)
        date_finish = datetime(year, month+1, 1, tzinfo=timezone.utc)

    elif month == 12:
        date_start = datetime(year, month, 1, tzinfo=timezone.utc)
        date_finish = datetime(year+1, 1, 1, tzinfo=timezone.utc)

    else:
        raise ValueError("Направильная дата")

    return date_start, date_finish


async def get_monthly_report(user_id:int, year: int, month: int, session: AsyncSession):

    await get_user_by_id(user_id, session)
    start_date, end_date = date_statement(year=year, month=month)

    total = await expense_by_categories(user_id = user_id, start_date=start_date, end_date=end_date, session=session)

    income, expense, balance = await calculate_monthly_totals(user_id = user_id, start_date=start_date, end_date=end_date, session= session)

    return {
        "year" : year,
        "month" : month,
        "total_income" : income,
        "total_expense": expense,
        "balance": balance,
        "expenses_by_category": total
    }






