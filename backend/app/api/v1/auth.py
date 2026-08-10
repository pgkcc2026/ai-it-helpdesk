from fastapi import APIRouter, status
from pydantic import BaseModel, Field


router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"],
)


class RegisterRequest(BaseModel):
    email: str
    username: str = Field(min_length=3, max_length=100)
    password: str = Field(min_length=8, max_length=128)
    department_id: int


@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
)
def register_user(request: RegisterRequest) -> dict:
    """사용자 등록 API 연결 확인용."""

    return {
        "message": "사용자 등록 API 연결 성공",
        "email": request.email,
        "username": request.username,
        "department_id": request.department_id,
    }