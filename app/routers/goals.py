from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.goal_repository import get_goal, get_all_subtasks, get_subtask_by_id
from app.schemas import GoalCreate, GoalCreateResponse
from app.services.goal_service import create_goal

goal = APIRouter(prefix="/goals")


@goal.post(path="", response_model=GoalCreateResponse)
async def create_goal_router(data: GoalCreate, session: AsyncSession = Depends(get_db)):
    return await create_goal(data=data, session=session)

@goal.get(path="/text/{goal_id}")
async def get_text_goal(goal_id : int, session: AsyncSession = Depends(get_db)):
    return await get_goal(goal_id, session)

@goal.get(path="/subtask")
async def get_all_subtasks_router(session: AsyncSession = Depends(get_db)):
    return await get_all_subtasks(session)

@goal.get(path="/subtask/{subtask_id}")
async def get_subtask_by_id_router(subtask_id : int ,session: AsyncSession = Depends(get_db)):
    return await get_subtask_by_id(subtask_id=subtask_id, session=session)

