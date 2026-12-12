from fastapi import Depends, APIRouter
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from starlette import status

from app.database import get_db
from app.models import Transaction
from app.schemas import TransactionResponse, TransactionCreateResponse, \
    TransactionCreate, TransactionUpdate
from app.services.transaction_service import create_transaction, get_transaction_by_id, patch_transaction_by_id, \
    delete_transaction_by_id

transaction = APIRouter(prefix="/transactions")

@transaction.post(path="", response_model=TransactionCreateResponse)
async def create_transaction_endpoint(data: TransactionCreate, session: AsyncSession = Depends(get_db)):
    return await create_transaction(data=data, session=session)

@transaction.get(path="", response_model=list[TransactionResponse])
async def get_transactions(session: AsyncSession = Depends(get_db)):
    result = await session.execute(select(Transaction).options(
        selectinload(Transaction.user),
        selectinload(Transaction.category)
    ))

    return result.scalars().all()

@transaction.get(path="/{transaction_id}", response_model=TransactionResponse)
async def get_transaction_by_id_endpoint(transaction_id: int, session: AsyncSession = Depends(get_db)):
    return await get_transaction_by_id(transaction_id, session)

@transaction.patch(path="/{transaction_id}", response_model=TransactionResponse)
async def patch_transaction(transaction_id: int, data: TransactionUpdate,session: AsyncSession = Depends(get_db)):
    return await patch_transaction_by_id(transaction_id, data, session)

@transaction.delete(path="/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_transaction(transaction_id: int, session: AsyncSession = Depends(get_db)):
    return await delete_transaction_by_id(transaction_id, session)

