from uuid import uuid4

import pytest
import pytest_asyncio
from sqlalchemy import select, delete
from app.models import User, Goal, TaskGoal
from app.schemas import ConfirmSubTasks, SubTaskGoal
from app.exceptions import GoalAlreadyConfirmed
from app.services.ai_goals_service import save_marked_subtasks
from tests.conftest import TestSessionLocal

from datetime import date


@pytest.mark.asyncio
async def test_ai_plan_confirmation(test_goal_data):

    test_user_id, saved_goal_id  = test_goal_data

    async with TestSessionLocal() as session:
        saved_goal = await session.get(Goal, saved_goal_id)

        assert saved_goal is not None
        assert saved_goal.title == "Освоить python"
        assert saved_goal.user_id == test_user_id

    async with TestSessionLocal() as session:
        test_subtasks = ConfirmSubTasks(
            subtasks = [
                SubTaskGoal(
                    title = "нужно хотя бы сесть за него",
                    description = "и всё"
                ),
                SubTaskGoal(
                    title = "ну а если сел, то учи",
                    description = "ну и ваще четко будет"
                )
            ]
        )

        await save_marked_subtasks(subtasks=test_subtasks, goal_id=saved_goal_id, session=session)


    async with TestSessionLocal() as session:
        current_test_goal = await session.scalar(
            select(Goal).where(Goal.id == saved_goal_id)
        )

        assert current_test_goal is not None
        assert current_test_goal.ai_plan_confirmed is True


    async with TestSessionLocal() as session:
        with pytest.raises(GoalAlreadyConfirmed):
            await save_marked_subtasks(subtasks=test_subtasks, goal_id=saved_goal_id, session=session)

        result = await session.scalars(
            select(TaskGoal).where(TaskGoal.goal_id == saved_goal_id)
        )

        tasks = result.all()

        assert len(tasks) == 2

@pytest_asyncio.fixture
async def test_goal_data():
    async with TestSessionLocal() as session:
        test_username = uuid4().hex[:8]

        test_user = User(
            username=test_username,
            password_hash="xD"
        )

        session.add(test_user)
        await session.commit()

        test_user_id = test_user.id

    async with TestSessionLocal() as session:
        saved_user = await session.get(User, test_user_id)

        assert saved_user is not None
        assert saved_user.username == test_username

    async with TestSessionLocal() as session:
        test_goal = Goal(
            title="Освоить python",
            goal_type="task",
            user_id=test_user_id,
            target_date=date(2026, 12, 16),
            status="active",
            ai_plan_confirmed=False
        )

        session.add(test_goal)
        await session.commit()

        saved_goal_id = test_goal.id

    try:
        yield test_user_id, saved_goal_id
    finally:
        async with TestSessionLocal() as session:
            await session.execute(
                delete(TaskGoal).where(TaskGoal.goal_id == saved_goal_id)
            )
            await session.execute(
                delete(Goal).where(Goal.id == saved_goal_id)
            )
            await session.execute(
                delete(User).where(User.id == test_user_id)
            )

            await session.commit()
