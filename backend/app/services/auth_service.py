from datetime import datetime, timezone
from sqlalchemy.orm import Session

from app.core.security import (
    verify_password, get_password_hash,
    create_access_token, create_refresh_token, decode_token,
    create_email_verification_token, verify_email_token,
    create_password_reset_token, verify_password_reset_token,
)
from app.models.user import User
from app.schemas.user import UserCreate
from app.schemas.auth import LoginRequest, TokenResponse
from app.utils.email import send_verification_email, send_password_reset_email
from app.models.analysis import AuditLog
from fastapi import HTTPException, status


class AuthService:

    def register(self, db: Session, data: UserCreate, ip: str = "") -> User:
        # Check duplicate email
        if db.query(User).filter(User.email == data.email).first():
            raise HTTPException(status_code=400, detail="Email already registered")
        if db.query(User).filter(User.username == data.username).first():
            raise HTTPException(status_code=400, detail="Username already taken")

        # First user gets admin role
        is_first_user = db.query(User).count() == 0

        user = User(
            email=data.email,
            username=data.username,
            full_name=data.full_name,
            hashed_password=get_password_hash(data.password),
            role="admin" if is_first_user else "user",
            is_verified=is_first_user,  # First user auto-verified
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        # Send verification email (console-based)
        if not is_first_user:
            token = create_email_verification_token(user.email)
            send_verification_email(user.email, user.username, token)

        self._log(db, user.id, "register", ip=ip)
        return user

    def login(self, db: Session, data: LoginRequest, ip: str = "") -> TokenResponse:
        user = db.query(User).filter(User.email == data.email).first()
        if not user or not verify_password(data.password, user.hashed_password):
            raise HTTPException(status_code=401, detail="Invalid email or password")
        if not user.is_active:
            raise HTTPException(status_code=403, detail="Account is deactivated")

        user.last_login = datetime.now(timezone.utc)
        db.commit()

        access_token = create_access_token({"sub": str(user.id)})
        refresh_token = create_refresh_token({"sub": str(user.id)})

        self._log(db, user.id, "login", ip=ip)
        return TokenResponse(access_token=access_token, refresh_token=refresh_token)

    def refresh_tokens(self, db: Session, refresh_token: str) -> TokenResponse:
        payload = decode_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Invalid refresh token")

        user_id = payload.get("sub")
        user = db.query(User).filter(User.id == int(user_id)).first()
        if not user or not user.is_active:
            raise HTTPException(status_code=401, detail="User not found or inactive")

        access_token = create_access_token({"sub": str(user.id)})
        new_refresh = create_refresh_token({"sub": str(user.id)})
        return TokenResponse(access_token=access_token, refresh_token=new_refresh)

    def verify_email(self, db: Session, token: str) -> User:
        email = verify_email_token(token)
        if not email:
            raise HTTPException(status_code=400, detail="Invalid or expired verification token")

        user = db.query(User).filter(User.email == email).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        if user.is_verified:
            return user

        user.is_verified = True
        db.commit()
        db.refresh(user)
        return user

    def forgot_password(self, db: Session, email: str, ip: str = "") -> None:
        user = db.query(User).filter(User.email == email).first()
        if user:  # Don't reveal if email exists
            token = create_password_reset_token(email)
            send_password_reset_email(email, user.username, token)
            self._log(db, user.id, "forgot_password", ip=ip)

    def reset_password(self, db: Session, token: str, new_password: str) -> None:
        email = verify_password_reset_token(token)
        if not email:
            raise HTTPException(status_code=400, detail="Invalid or expired reset token")

        user = db.query(User).filter(User.email == email).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        user.hashed_password = get_password_hash(new_password)
        db.commit()
        self._log(db, user.id, "reset_password")

    def _log(self, db: Session, user_id: int, action: str, ip: str = "") -> None:
        log = AuditLog(user_id=user_id, action=action, ip_address=ip or None)
        db.add(log)
        db.commit()


auth_service = AuthService()
