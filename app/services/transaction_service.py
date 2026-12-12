from sqlalchemy.ext.asyncio import AsyncSession

from app.exceptions import TransactionNotFoundError, UpdatedDataNotFoundError
from app.models import Transaction
from app.repositories.transaction_repository import add_transaction, get_transaction, delete_transaction
from app.schemas import TransactionCreate, TransactionUpdate
from app.services.user_service import get_user_by_id
from app.services.category_service import get_category_by_id


async def create_transaction(
    data: TransactionCreate,
    session: AsyncSession
) -> Transaction:

    await get_user_by_id(data.user_id, session)
    await get_category_by_id(data.category_id, session)

    new_transaction = Transaction(
        amount=data.amount,
        type=data.type,
        description=data.description,
        category_id=data.category_id,
        user_id=data.user_id,
        transaction_date=data.transaction_date
    )

    add_transaction(new_transaction, session)

    await session.commit()

    await session.refresh(new_transaction, attribute_names=["user", "category"])

    return new_transaction


async def get_transaction_by_id(transaction_id: int, session: AsyncSession):

    transaction = await get_transaction(transaction_id= transaction_id, session= session)

    if not transaction:
        raise TransactionNotFoundError(transaction_id= transaction_id)

    return transaction


async def patch_transaction_by_id(transaction_id: int, data: TransactionUpdate, session: AsyncSession):

    transaction = await get_transaction_by_id(transaction_id, session)
    update_data = data.model_dump(exclude_unset=True)

    if not update_data:
        raise UpdatedDataNotFoundError()

    if "user_id" in update_data:
        await get_user_by_id(user_id=update_data["user_id"], session=session)

    if "category_id" in update_data:
        await get_category_by_id(category_id=update_data["category_id"], session=session)

    for field, value in update_data.items():
        setattr(transaction, field, value)

    await session.commit()
    await session.refresh(transaction, attribute_names=["user", "category"])

    return transaction


async def delete_transaction_by_id(transaction_id: int, session: AsyncSession):

    transaction = await get_transaction_by_id(transaction_id=transaction_id, session=session)

    await delete_transaction(transaction, session)
    await session.commit()

    return None
