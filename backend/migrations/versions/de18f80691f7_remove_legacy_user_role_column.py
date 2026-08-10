"""remove legacy user role column

Revision ID: de18f80691f7
Revises: 14af59139f84
Create Date: 2026-08-04
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "de18f80691f7"
down_revision: Union[str, Sequence[str], None] = "14af59139f84"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _get_department_fk_name() -> str | None:
    """users.department_id에 연결된 현재 외래키 이름을 찾는다."""

    bind = op.get_bind()
    inspector = sa.inspect(bind)

    for foreign_key in inspector.get_foreign_keys("users"):
        if foreign_key.get("constrained_columns") == ["department_id"]:
            return foreign_key.get("name")

    return None


def upgrade() -> None:
    """기존 단일 role 컬럼을 제거하고 부서 FK를 정리한다."""

    bind = op.get_bind()
    inspector = sa.inspect(bind)

    columns = {
        column["name"]
        for column in inspector.get_columns("users")
    }

    indexes = {
        index["name"]
        for index in inspector.get_indexes("users")
    }

    # 기존 users.role 컬럼 제거
    if "role" in columns:
        op.drop_column("users", "role")

    # department_id 조회 성능을 위한 인덱스 생성
    if "ix_users_department_id" not in indexes:
        op.create_index(
            "ix_users_department_id",
            "users",
            ["department_id"],
            unique=False,
        )

    # 기존 department_id 외래키 제거
    current_fk_name = _get_department_fk_name()

    if current_fk_name is not None:
        op.drop_constraint(
            current_fk_name,
            "users",
            type_="foreignkey",
        )

    # 부서 삭제 시 사용자의 department_id를 NULL로 변경
    op.create_foreign_key(
        "fk_users_department_id_departments",
        "users",
        "departments",
        ["department_id"],
        ["id"],
        ondelete="SET NULL",
    )


def downgrade() -> None:
    """변경 전 구조로 되돌린다."""

    current_fk_name = _get_department_fk_name()

    if current_fk_name is not None:
        op.drop_constraint(
            current_fk_name,
            "users",
            type_="foreignkey",
        )

    # 기존 방식의 외래키 복원
    op.create_foreign_key(
        "users_department_id_fkey",
        "users",
        "departments",
        ["department_id"],
        ["id"],
    )

    bind = op.get_bind()
    inspector = sa.inspect(bind)

    indexes = {
        index["name"]
        for index in inspector.get_indexes("users")
    }

    if "ix_users_department_id" in indexes:
        op.drop_index(
            "ix_users_department_id",
            table_name="users",
        )

    columns = {
        column["name"]
        for column in inspector.get_columns("users")
    }

    if "role" not in columns:
        op.add_column(
            "users",
            sa.Column(
                "role",
                sa.String(length=30),
                nullable=False,
                server_default="user",
            ),
        )

        # 임시 기본값은 기존 데이터 복구용이므로 제거
        op.alter_column(
            "users",
            "role",
            server_default=None,
        )