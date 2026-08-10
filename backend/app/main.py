from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.api.v1.auth import router as auth_router
from app.core.config import settings
from app.core.database import SessionLocal


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="생성형 AI 기반 사내 IT 문의 및 티켓 관리 API",
)

# 인증 API 등록
app.include_router(auth_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "AI IT Helpdesk API",
    }


@app.get("/api/health")
def health_check() -> dict[str, str]:
    """FastAPI 서버 실행 여부를 확인한다."""

    return {
        "status": "ok",
        "application": settings.app_name,
        "environment": settings.app_env,
    }


@app.get("/api/health/database")
def database_health_check() -> dict[str, str]:
    """PostgreSQL 접속 여부를 확인한다."""

    try:
        with SessionLocal() as db:
            db.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "database": "connected",
        }

    except SQLAlchemyError as error:
        raise HTTPException(
            status_code=503,
            detail="데이터베이스에 연결할 수 없습니다.",
        ) from error