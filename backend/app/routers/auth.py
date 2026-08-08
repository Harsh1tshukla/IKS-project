from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from typing import Annotated

from app.core.dependencies import get_current_user, get_current_active_user
from app.database import get_db
from app.schemas.auth import (
    LoginRequest, TokenResponse, RefreshRequest,
    ForgotPasswordRequest, ResetPasswordRequest,
    EmailVerifyRequest, MessageResponse,
)
from app.schemas.user import UserCreate, UserResponse, ChangePasswordRequest
from app.services.auth_service import auth_service
from app.core.security import get_password_hash, verify_password
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def signup(
    data: UserCreate,
    request: Request,
    db: Annotated[Session, Depends(get_db)],
):
    ip = request.client.host if request.client else ""
    user = auth_service.register(db, data, ip=ip)
    return user


@router.post("/login", response_model=TokenResponse)
def login(
    data: LoginRequest,
    request: Request,
    db: Annotated[Session, Depends(get_db)],
):
    ip = request.client.host if request.client else ""
    return auth_service.login(db, data, ip=ip)


@router.post("/refresh", response_model=TokenResponse)
def refresh_tokens(
    data: RefreshRequest,
    db: Annotated[Session, Depends(get_db)],
):
    return auth_service.refresh_tokens(db, data.refresh_token)


@router.post("/verify-email", response_model=MessageResponse)
def verify_email(
    data: EmailVerifyRequest,
    db: Annotated[Session, Depends(get_db)],
):
    auth_service.verify_email(db, data.token)
    return MessageResponse(message="Email verified successfully.")


@router.post("/forgot-password", response_model=MessageResponse)
def forgot_password(
    data: ForgotPasswordRequest,
    db: Annotated[Session, Depends(get_db)],
):
    auth_service.forgot_password(db, data.email)
    return MessageResponse(message="If that email exists, a reset link has been sent.")


@router.post("/reset-password", response_model=MessageResponse)
def reset_password(
    data: ResetPasswordRequest,
    db: Annotated[Session, Depends(get_db)],
):
    from app.schemas.user import UserCreate
    import re
    if len(data.new_password) < 8:
        raise HTTPException(status_code=400, detail="Password must be at least 8 characters")
    auth_service.reset_password(db, data.token, data.new_password)
    return MessageResponse(message="Password reset successfully.")


@router.get("/me", response_model=UserResponse)
def get_me(current_user: Annotated[User, Depends(get_current_active_user)]):
    return current_user


@router.post("/logout", response_model=MessageResponse)
def logout(current_user: Annotated[User, Depends(get_current_active_user)]):
    # JWT is stateless — client discards token. For token invalidation, use a blocklist.
    return MessageResponse(message="Logged out successfully.")


@router.post("/change-password", response_model=MessageResponse)
def change_password(
    data: ChangePasswordRequest,
    current_user: Annotated[User, Depends(get_current_active_user)],
    db: Annotated[Session, Depends(get_db)],
):
    if not verify_password(data.current_password, current_user.hashed_password):
        raise HTTPException(status_code=400, detail="Current password is incorrect")
    current_user.hashed_password = get_password_hash(data.new_password)
    db.commit()
    return MessageResponse(message="Password changed successfully.")
