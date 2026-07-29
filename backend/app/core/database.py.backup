from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings


engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    """모든 SQLAlchemy 모델의 기본 클래스."""


def get_db() -> Generator[Session, None, None]:
    """FastAPI API에서 사용할 DB 세션을 제공한다."""

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()