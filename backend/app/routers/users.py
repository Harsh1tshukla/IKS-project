from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Annotated

from app.core.dependencies import get_current_active_user
from app.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate
from app.schemas.auth import MessageResponse

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me/profile", response_model=UserResponse)
def get_profile(current_user: Annotated[User, Depends(get_current_active_user)]):
    return current_user


@router.patch("/me/profile", response_model=UserResponse)
def update_profile(
    data: UserUpdate,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    if data.full_name is not None:
        current_user.full_name = data.full_name
    if data.bio is not None:
        current_user.bio = data.bio
    if data.avatar_url is not None:
        current_user.avatar_url = data.avatar_url
    db.commit()
    db.refresh(current_user)
    return current_user


@router.delete("/me", response_model=MessageResponse)
def delete_account(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    current_user.is_active = False
    db.commit()
    return MessageResponse(message="Account deactivated. Contact support to reactivate.")
