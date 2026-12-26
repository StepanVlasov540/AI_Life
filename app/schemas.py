from datetime import datetime, date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class CategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str

class UserCreate(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str


class TransactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    amount: Decimal
    type: str
    description: str | None = None
    created_at: datetime
    transaction_date: datetime
    user: UserResponse
    category: CategoryResponse


class TransactionCreateResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    amount: Decimal
    type: str
    description: str | None = None
    created_at: datetime
    transaction_date: datetime
    user_id : int
    category_id : int


class TransactionCreate(BaseModel):

    amount: Decimal = Field(gt=0)
    type: Literal["income", "expense"]
    description: str | None = None
    category_id: int = Field(gt=0)
    user_id: int = Field(gt=0)
    transaction_date: datetime


class TransactionUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    amount: Decimal | None = Field(default=None, gt=0)
    type: Literal["income", "expense"] | None = None
    description: str | None = None
    transaction_date: datetime | None = None
    user_id: int | None = Field(default=None, gt=0)
    category_id: int | None = Field(default=None, gt=0)

    @model_validator(mode="before")
    @classmethod
    def validate_required_fields_not_null(cls, data):
        if not isinstance(data, dict):
            return data

        fields_not_nullable = {
            "amount",
            "type",
            "transaction_date",
            "user_id",
            "category_id",
        }

        for field in fields_not_nullable:
            if field in data and data[field] is None:
                raise ValueError(f"{field} cannot be null")

        return data


class MonthlyReportResponse(BaseModel):
    year: int = Field(gt=2000, lt=2100)
    month: int = Field(ge=1, le=12)
    total_income: Decimal
    total_expense: Decimal
    balance: Decimal
    expenses_by_category: dict[str, Decimal]


class FinanceGoalResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    target_amount: Decimal = Field(gt=0)
    saved_amount: Decimal = Field(default=Decimal("0.00"), ge=0)


class GoalCreate(BaseModel):
    user_id: int = Field(gt=0)
    title: str
    goal_type: Literal["financial", "task"]
    description: str | None = None
    target_date: date | None = None
    target_amount: Decimal | None = Field(default=None ,gt=0)
    saved_amount: Decimal | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def check_saved_amount(self):
        if self.saved_amount is not None and self.target_amount is not None:
            if self.saved_amount > self.target_amount:
                raise ValueError("saved amount greate then target")
        return self

    @model_validator(mode="after")
    def check_goal_type(self):
        if self.goal_type == "financial":
            if self.target_amount is None:
                raise ValueError("Target amount is None")

        elif self.goal_type == "task":
            if self.saved_amount is not None or self.target_amount is not None:
                raise ValueError("Task can't have amounts")

        return self


class GoalCreateResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    title: str
    goal_type: Literal["financial", "task"]

    finance_goal: FinanceGoalResponse | None = None

    description: str | None = None
    target_date: date | None
    created_at: datetime
    status: str | None

class SubTaskGoal(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(description="Заголовок подзадачи", min_length=1)
    description: str = Field(description="Описание подзадачи", min_length=1)

class AiResponseGoal(BaseModel):
    goal_id: int | None = None
    subtasks: list[SubTaskGoal] = Field(min_length=3, max_length=6 ,description="Список подзадач. Должно быть строго от 3 до 6 элементов", )

    @model_validator(mode="after")
    def check_result_equals(self):
        seen = set()

        for task in self.subtasks:

            full_task = task.title.casefold(),task.description.casefold()

            if full_task in seen:
                raise ValueError("subtask already in task")

            seen.add(full_task)

        return self

class ConfirmSubTasks(BaseModel):
    subtasks: list[SubTaskGoal] = Field(min_length=1, max_length=6)

    @model_validator(mode="after")
    def check_result_equals(self):
        seen = set()

        for task in self.subtasks:

            full_task = task.title.casefold(),task.description.casefold()

            if full_task in seen:
                raise ValueError("subtask already in task")

            seen.add(full_task)

        return self

class ResponseConfirmSubtasks(BaseModel):
    subtasks: list[SubTaskGoal] = Field(min_length=1, max_length=6)

class ResponseSubtaskById(BaseModel):
    model_config = ConfigDict(from_attributes=True)


    id: int
    goal_id: int

    title: str
    description: str

class KnowledgeDocumentCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    user_id: int
    title: str = Field(min_length=1)
    content: str = Field(min_length=1)

class KnowledgeDocumentResponse(BaseModel):
    document_id: int
    user_id: int
    title: str
    status: Literal["pending", "processing", "ready", "failed"]
    task_id: str

class KnowledgeChunksQuestionCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    user_id: int
    question: str = Field(min_length=1)
    top_k: int = Field(ge=1)

class SourceChunkGenerate(BaseModel):
    chunk_id: int
    document_id: int
    document_title: str
    content: str
    similarity: float

class KnowledgeAiAnswer(BaseModel):
    answer: str

class KnowledgeMessageToAi(BaseModel):
    question: str
    sources: list[SourceChunkGenerate]

class KnowledgeChunksQuestionResponse(BaseModel):
    answer: str
    sources: list[SourceChunkGenerate]
