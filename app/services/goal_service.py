from sqlalchemy.ext.asyncio import AsyncSession

from app.models import FinanceGoal, Goal
from app.schemas import GoalCreate
from app.services.user_service import get_user_by_id


async def create_goal(data: GoalCreate, session: AsyncSession):

    await get_user_by_id(user_id=data.user_id, session=session)

    new_goal = Goal(
        title = data.title,
        goal_type = data.goal_type,
        description = data.description,

        user_id = data.user_id,

        status = "active",
        target_date = data.target_date,
    )

    session.add(new_goal)
    await session.flush()

    goal_id = new_goal.id


    if data.goal_type == "financial":

        new_goal_finance = FinanceGoal(
            goal_id = goal_id,
            target_amount = data.target_amount,
            saved_amount = data.saved_amount
        )

        session.add(new_goal_finance)


    await session.commit()
    await session.refresh(new_goal, attribute_names=["finance_goal"])

    return new_goal