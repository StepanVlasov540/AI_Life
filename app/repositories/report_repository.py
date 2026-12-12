from datetime import datetime


from sqlalchemy import select, func, case
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Transaction, Category


async def calculate_monthly_totals(user_id: int, start_date: datetime, end_date: datetime, session: AsyncSession):

    stmt = select(
        func.coalesce(
            func.sum(
                case(
                    (Transaction.type == "income", Transaction.amount),
                    else_=0
                )
            ),
            0
        ).label("total_income"),

        func.coalesce(
            func.sum(
                case(
                    (Transaction.type == "expense", Transaction.amount),
                    else_=0
                )
            ), 0
        ).label("total_expense"),

    ).where(
        Transaction.user_id == user_id,
        Transaction.transaction_date >= start_date,
        Transaction.transaction_date < end_date,
    )

    result = await session.execute(stmt)

    total_income, total_expense = result.one()
    balance = total_income - total_expense

    return total_income, total_expense, balance

async def expense_by_categories(user_id:int, start_date: datetime, end_date: datetime, session: AsyncSession):

    stmt = select(
            Category.name,
            func.sum(Transaction.amount).label("paid_total")
    ).select_from(Transaction
    ).join(
        Transaction.category
    ).where(
        Transaction.type == "expense",
        Transaction.user_id == user_id,
        Transaction.transaction_date >= start_date,
        Transaction.transaction_date < end_date
    ).group_by(Category.id, Category.name)

    result = await session.execute(stmt)

    rows = result.all()

    totals = {}

    for category_name, amount in rows:
        totals[category_name] = amount

    return totals