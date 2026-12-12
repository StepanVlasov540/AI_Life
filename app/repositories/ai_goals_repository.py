from sqlalchemy.ext.asyncio import AsyncSession

from app.models import TaskGoal
from app.schemas import SubTaskGoal


async def add_confirm_subtask(
    confirm_subtask: SubTaskGoal,
        goal_id: int,
    session: AsyncSession
) -> None:

    new_subtask = TaskGoal(
        title = confirm_subtask.title,
        description = confirm_subtask.description,
        goal_id = goal_id
    )

    session.add(new_subtask)

