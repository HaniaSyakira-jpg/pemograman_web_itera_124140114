
"""add deskripsi to matkul

Revision ID: e214521d53db
Revises: 0b8cbe0a15ec
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "e214521d53db"
down_revision: Union[str, Sequence[str], None] = "0b8cbe0a15ec"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "matkul",
        sa.Column("deskripsi", sa.String(), nullable=True)
    )


def downgrade() -> None:
    op.drop_column("matkul", "deskripsi")
