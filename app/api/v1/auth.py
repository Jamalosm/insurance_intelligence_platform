from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from db.dependecies import get_db
from schemas.auth import LoginRequest, RegisterRequest

from services.auth_service import AuthService

from db.dependecies import get_db

router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register(
        request: RegisterRequest,
        db: Session = Depends(get_db)
):

    AuthService.register(
        db,
        request
    )

    return {
        "success": True,
        "message": "User registered"
    }

@router.post("/login")
def login(
        request: LoginRequest,
        db: Session = Depends(get_db)
):

    token = AuthService.login(
        db,
        request
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }