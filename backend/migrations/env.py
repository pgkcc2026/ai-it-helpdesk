from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine, pool

from app.core.config import settings
from app.core.database import Base

# SQLAlchemy 모델 등록
import app.models  # noqa: F401


config = context.config

database_url = str(settings.database_url)

# alembic.ini 값 대신 .env의 DATABASE_URL 사용
config.set_main_option("sqlalchemy.url", database_url)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    print("[Alembic] 오프라인 마이그레이션 시작")

    context.configure(
        url=database_url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    print("[Alembic] DB 연결 준비")
    print(f"[Alembic] 인식한 테이블: {list(target_metadata.tables.keys())}")

    connectable = create_engine(
        database_url,
        poolclass=pool.NullPool,
        connect_args={"connect_timeout": 5},
    )

    print("[Alembic] DB 연결 시도")

    with connectable.connect() as connection:
        print("[Alembic] DB 연결 성공")

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        print("[Alembic] 스키마 비교 시작")

        with context.begin_transaction():
            context.run_migrations()

    print("[Alembic] 스키마 비교 완료")


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()