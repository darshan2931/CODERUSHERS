"""initial schema - users and learner_profiles

Revision ID: 001_initial
Revises:
Create Date: 2026-07-25
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "001_initial"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("email", sa.String(255), unique=True, index=True, nullable=False),
        sa.Column("username", sa.String(100), unique=True, index=True, nullable=False),
        sa.Column("hashed_password", sa.Text(), nullable=False),
        sa.Column("full_name", sa.String(255), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    op.create_table(
        "learner_profiles",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id"), unique=True, nullable=False),
        sa.Column("experience_level", sa.String(20), server_default="beginner"),
        sa.Column("target_role_id", sa.String(36), nullable=True),
        sa.Column("skills_json", sa.Text(), server_default="[]"),
        sa.Column("certifications_json", sa.Text(), server_default="[]"),
        sa.Column("job_titles_json", sa.Text(), server_default="[]"),
        sa.Column("domain_scores_json", sa.Text(), server_default="{}"),
        sa.Column("path_json", sa.Text(), server_default="{}"),
        sa.Column("total_hours", sa.Float(), server_default="0"),
        sa.Column("cv_filename", sa.String(255), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table("learner_profiles")
    op.drop_table("users")
