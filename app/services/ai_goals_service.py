import httpx
import json

from pydantic import ValidationError
from sqlalchemy.ext.asyncio import AsyncSession

from ollama import AsyncClient, ResponseError

from app.exceptions import GoalNotFoundError, OllamaConnectionError, OllamaModelNotFoundError, OllamaGenericAPIError, \
    OllamaResponseError, GoalAlreadyConfirmed
from app.repositories.ai_goals_repository import add_confirm_subtask
from app.repositories.goal_repository import get_goal, get_goal_for_update
from app.schemas import AiResponseGoal, ConfirmSubTasks


async def get_subtasks_by_ai(goal_id: int, session: AsyncSession):
    goal = await get_goal(goal_id = goal_id, session= session)

    if goal is None:
        raise GoalNotFoundError(goal_id=goal_id)

    user_content = f"Название цели: {goal.title}. Описание: {goal.description}"

    client = AsyncClient(host="http://localhost:11434", timeout=60.0)
    try:
        response = await client.chat(
            model="hf.co/bartowski/p-e-w_Qwen3-4B-Instruct-2507-heretic-GGUF:Q4_K_M",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Предлагай от 3 до 6 небольших конкретных действий. "
                        "Отвечай на русском языке. "
                        "Каждая подзадача должна иметь проверяемый результат. "
                        "Не предлагай изучение технологий, которые не нужны непосредственно для достижения цели. "
                    ),
                },
                {
                    "role": "user",
                    "content": user_content,
                },
            ],
            think=False,
            options={"num_predict": 2048},
            format=AiResponseGoal.model_json_schema()
        )

        response_data = json.loads(response.message.content)
        response_data["goal_id"] = goal_id

        return AiResponseGoal.model_validate(response_data)


    except (httpx.TimeoutException, ConnectionError) as exc:
        raise OllamaConnectionError


    except ResponseError as exc:
        if exc.status_code == 404:
            raise OllamaModelNotFoundError from exc
        else:
            raise OllamaGenericAPIError(f"Ошибка Ollama API") from exc

    except ValidationError:
        raise OllamaResponseError


async def save_marked_subtasks(subtasks: ConfirmSubTasks, goal_id: int, session: AsyncSession):

    async with session.begin():

        goal = await get_goal_for_update(goal_id=goal_id, session=session)

        if goal is None:
            raise GoalNotFoundError(goal_id=goal_id)

        if goal.ai_plan_confirmed:
            raise GoalAlreadyConfirmed(goal_id=goal_id)

        for subtask in subtasks.subtasks:
            await add_confirm_subtask(subtask, goal_id=goal_id, session=session)

        goal.ai_plan_confirmed = True

        return subtasks
