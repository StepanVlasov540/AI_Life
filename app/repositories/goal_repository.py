from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Goal, TaskGoal


async def get_goal(goal_id: int, session: AsyncSession):
    result = await session.execute(
        select(Goal).where(Goal.id == goal_id)
    )

    return result.scalar_one_or_none()


async def get_all_subtasks(session: AsyncSession):
    result = await session.execute(
        select(TaskGoal)
    )

    return result.scalars().all()


async def get_subtask_by_id(subtask_id: int, session: AsyncSession):
    result = await session.execute(
        select(TaskGoal).where(TaskGoal.id == subtask_id)
    )

    return result.scalar_one_or_none()

async def get_goal_for_update(
    goal_id: int,
    session: AsyncSession
):
    result = await session.execute(
        select(Goal)
        .where(Goal.id == goal_id)
        .with_for_update()
    )

    return result.scalar_one_or_none()

