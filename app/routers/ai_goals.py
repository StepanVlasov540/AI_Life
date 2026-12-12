from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import ConfirmSubTasks, ResponseConfirmSubtasks
from app.services.ai_goals_service import get_subtasks_by_ai, save_marked_subtasks

ai_goal = APIRouter(prefix="/ai_goals")

@ai_goal.get(path="/goals/{goal_id}")
async def get_ai_answer(goal_id : int, session: AsyncSession = Depends(get_db)):
    return await get_subtasks_by_ai(goal_id = goal_id, session= session)

@ai_goal.post(path="/goals/{goal_id}/tasks/confirm", response_model=ResponseConfirmSubtasks)
async def post_goals_subtasks(goal_id : int, confirm_subtasks: ConfirmSubTasks ,session: AsyncSession = Depends(get_db)):
    return await save_marked_subtasks(subtasks= confirm_subtasks , goal_id = goal_id, session= session)