"""Create the database migration baseline.

Revision ID: 20260812_01
Revises:
Create Date: 2026-08-12
"""

# revision identifiers, used by Alembic.
revision = "20260812_01"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Establish Alembic versioning before application models are introduced."""


def downgrade() -> None:
    """The baseline does not create schema objects."""
