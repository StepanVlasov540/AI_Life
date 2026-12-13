"""Baseline existing schema

Revision ID: 5e1632529543
Revises:
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "5e1632529543"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    # 1. Пользователи
    op.create_table(
        "users",
        sa.Column(
            "id",
            sa.Integer(),
            sa.Identity(always=True),
            primary_key=True,
        ),
        sa.Column("username", sa.Text(), nullable=False),
        sa.Column("password_hash", sa.Text(), nullable=False),

        sa.UniqueConstraint(
            "username",
            name="users_username_key",
        ),
    )

    # 2. Категории
    op.create_table(
        "categories",
        sa.Column(
            "id",
            sa.Integer(),
            sa.Identity(always=True),
            primary_key=True,
        ),
        sa.Column("name", sa.Text(), nullable=False),

        sa.UniqueConstraint(
            "name",
            name="categories_name_unique",
        ),
    )

    # Исторический индекс, удаляемый поздней миграцией
    op.create_index(
        "categories_name_idx",
        "categories",
        ["name"],
        unique=True,
    )

    # 3. Транзакции
    op.create_table(
        "transactions",
        sa.Column(
            "id",
            sa.Integer(),
            sa.Identity(always=True),
            primary_key=True,
        ),
        sa.Column(
            "amount",
            sa.Numeric(12, 2),
            nullable=False,
        ),
        sa.Column("category_id", sa.Integer(), nullable=False),
        sa.Column("type", sa.Text(), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "transaction_date",
            sa.DateTime(timezone=True),
            nullable=False,
        ),

        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name="fk_transactions_user",
        ),

        sa.ForeignKeyConstraint(
            ["category_id"],
            ["categories.id"],
            name="fk_transactions_category",
        ),

        sa.CheckConstraint(
            "amount > 0",
            name="check_amount_positive",
        ),

        sa.CheckConstraint(
            "type IN ('income', 'expense')",
            name="transactions_type_check",
        ),
    )


def downgrade() -> None:

    op.drop_table("transactions")

    op.drop_index(
        "categories_name_idx",
        table_name="categories",
    )

    op.drop_table("categories")
    op.drop_table("users")