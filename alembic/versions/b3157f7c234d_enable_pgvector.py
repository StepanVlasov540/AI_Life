"""enable pgvector

Revision ID: b3157f7c234d
Revises: 93e184f9664c
Create Date: 2026-12-14 22:20:32.264705

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b3157f7c234d'
down_revision: Union[str, Sequence[str], None] = '93e184f9664c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DROP EXTENSION IF EXISTS vector")
