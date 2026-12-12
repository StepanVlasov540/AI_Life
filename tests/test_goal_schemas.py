import pytest
from pydantic import ValidationError
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.schemas import ConfirmSubTasks


def test_confirm_subtasks_success_with_two_different_tasks():

    valid_data = {
            "subtasks": [
                {
                    "title": "Купить продукты",
                    "description": "Молоко, хлеб, сыр"
                },
                {
                    "title": "Приготовить ужин",
                    "description": "Сделать пасту карбонара"
                }
            ]
        }

    result = ConfirmSubTasks.model_validate(valid_data)

    assert len(result.subtasks) == 2
    assert result.subtasks[0].title == "Купить продукты"
    assert result.subtasks[1].title == "Приготовить ужин"


def test_confirm_subtasks_fails_with_duplicate_tasks():

    invalid_data = {
        "subtasks": [
            {
                "title": "КУПИТЬ ПРОДУКТЫ",
                "description": "Молоко и хлеб"
            },
            {
                "title": "купить продукты",
                "description": "Молоко и хлеб"
            }
        ]
    }

    with pytest.raises(ValidationError):
        ConfirmSubTasks.model_validate(invalid_data)


def test_confirm_subtasks_length_limits():
    with pytest.raises(ValidationError):
        ConfirmSubTasks.model_validate({"subtasks" : []})

    too_many_tasks = {
        "subtasks": [{"title": f"Задача {i}", "description": "Описание"} for i in range(7)]
    }

    with pytest.raises(ValidationError):
        ConfirmSubTasks.model_validate(too_many_tasks)