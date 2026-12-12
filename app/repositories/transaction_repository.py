from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import Transaction


def add_transaction(
    transaction: Transaction,
    session: AsyncSession
) -> None:
    session.add(transaction)

async def get_transaction(
    transaction_id: int,
    session: AsyncSession
) -> Transaction | None :

    result = await session.execute(
        select(Transaction).where(Transaction.id == transaction_id).options(
            selectinload(Transaction.user),
            selectinload(Transaction.category)
        )
    )

    transaction = result.scalar_one_or_none()

    return transaction

async def delete_transaction(
        transaction: Transaction,
        session: AsyncSession
) -> None :

    await session.delete(transaction)