from datetime import datetime, date

from pgvector.sqlalchemy import VECTOR
from sqlalchemy import Date, false, UniqueConstraint, Text, String

from decimal import Decimal
from sqlalchemy import Numeric, ForeignKey, CheckConstraint, DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass


class Category(Base):
    __tablename__ = "categories"

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(unique=True)

    transactions: Mapped[list["Transaction"]] = relationship(back_populates="category")


class Transaction(Base):
    __tablename__ = "transactions"

    __table_args__ = (
         CheckConstraint("amount > 0", name = "check_amount_positive"),
         CheckConstraint("type IN ('income', 'expense')", name =  "transactions_type_check")
     )

    id: Mapped[int] = mapped_column(primary_key=True)
    amount: Mapped[Decimal] = mapped_column(Numeric(precision=12, scale=2), nullable=False, )
    type: Mapped[str] = mapped_column(nullable=False,)
    description: Mapped[str | None] = mapped_column(nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    transaction_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    category: Mapped["Category"] = relationship(back_populates="transactions")
    user: Mapped["User"] = relationship(back_populates="transactions")


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(nullable=False, unique=True)
    password_hash: Mapped[str] = mapped_column(nullable=False)

    transactions: Mapped[list["Transaction"]] = relationship(
        back_populates="user"
    )
    goals: Mapped[list["Goal"]] = relationship(back_populates="user")
    knowledge_documents : Mapped[list["KnowledgeDocument"]] = relationship(back_populates="user")

class Goal(Base):
    __tablename__ = "goals"

    __table_args__ = (
        CheckConstraint("goal_type IN ('financial', 'task')", name = "goal_type_check"),
        CheckConstraint("status IN ('active', 'completed', 'cancelled')", name = "status_goal_check")
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(nullable=False)
    goal_type: Mapped[str] = mapped_column(nullable=False)
    description: Mapped[str | None] = mapped_column(nullable=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    target_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    status: Mapped[str] = mapped_column(nullable=False)

    ai_plan_confirmed: Mapped[bool] = mapped_column(nullable=False, server_default=false())

    user: Mapped["User"] = relationship(back_populates="goals")
    finance_goal: Mapped["FinanceGoal | None"] = relationship(back_populates = "goal")
    tasks: Mapped[list["TaskGoal"]] = relationship(back_populates= "goal")



class FinanceGoal(Base):
    __tablename__ = "finance_goals"

    __table_args__ = (
        CheckConstraint("target_amount > 0", name = "check_taget_amount_positive"),
        CheckConstraint("saved_amount >= 0", name = "check_saved_amount_positive")
    )

    goal_id: Mapped[int] = mapped_column(ForeignKey("goals.id"), primary_key= True)
    target_amount: Mapped[Decimal] = mapped_column(Numeric(precision=12, scale=2), nullable=False)
    saved_amount: Mapped[Decimal] = mapped_column(Numeric(precision=12, scale=2), nullable=False, default= Decimal("0.00"))

    goal: Mapped["Goal"] = relationship(back_populates="finance_goal")

class TaskGoal(Base):
    __tablename__ = "task_goals"

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(nullable=False)
    description: Mapped[str | None] = mapped_column(nullable=True)
    is_completed: Mapped[bool] = mapped_column(default=False)
    position: Mapped[int | None] = mapped_column(nullable=True)

    goal_id: Mapped[int] = mapped_column(
        ForeignKey("goals.id"),
        nullable=False
    )

    goal: Mapped["Goal"]  = relationship(back_populates="tasks")


class KnowledgeChunk(Base):
    __tablename__ = "knowledge_chunks"

    id: Mapped[int] = mapped_column(primary_key=True)

    content: Mapped[str] = mapped_column(nullable=False)
    embedding: Mapped[list[float]] = mapped_column(VECTOR(768),nullable=False)
    document_id: Mapped[int] = mapped_column(ForeignKey("knowledge_documents.id"))
    position: Mapped[int] = mapped_column(nullable=False)

    document: Mapped["KnowledgeDocument"] = relationship(back_populates="chunks")

class KnowledgeDocument(Base):
    __tablename__ = "knowledge_documents"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "content_hash",
            name="uq_knowledge_document_user_hash"
        ),

        CheckConstraint("status IN  ('pending', 'processing', 'ready', 'failed')", name="statu_type_check")
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    title: Mapped[str] = mapped_column(nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    content_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    status: Mapped[str] = mapped_column(nullable=False, server_default="ready")
    error_message: Mapped[str | None] = mapped_column()

    user: Mapped["User"] = relationship(back_populates="knowledge_documents")
    chunks: Mapped[list["KnowledgeChunk"]] = relationship(back_populates="document")

