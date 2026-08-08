from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Annotated
from datetime import datetime, timezone, timedelta

from app.core.dependencies import get_current_admin
from app.database import get_db
from app.models.user import User
from app.models.chandas import Chandas
from app.models.analysis import AnalysisHistory, AuditLog
from app.schemas.chandas import ChandasCreate, ChandasUpdate
from app.schemas.user import AdminUserUpdate
from app.schemas.auth import MessageResponse

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/dashboard")
def admin_dashboard(
    db: Annotated[Session, Depends(get_db)],
    admin: Annotated[User, Depends(get_current_admin)],
):
    total_users = db.query(User).count()
    active_users = db.query(User).filter(User.is_active == True).count()
    total_analyses = db.query(AnalysisHistory).count()
    total_chandas = db.query(Chandas).count()

    # Analyses per day (last 7 days)
    seven_days_ago = datetime.now(timezone.utc) - timedelta(days=7)
    recent_analyses = (
        db.query(
            func.date(AnalysisHistory.created_at).label("date"),
            func.count(AnalysisHistory.id).label("count"),
        )
        .filter(AnalysisHistory.created_at >= seven_days_ago)
        .group_by(func.date(AnalysisHistory.created_at))
        .all()
    )

    # Top meters
    top_meters = (
        db.query(
            AnalysisHistory.matched_meter_name,
            func.count(AnalysisHistory.id).label("count"),
        )
        .filter(AnalysisHistory.matched_meter_name != None)
        .group_by(AnalysisHistory.matched_meter_name)
        .order_by(func.count(AnalysisHistory.id).desc())
        .limit(5)
        .all()
    )

    return {
        "total_users": total_users,
        "active_users": active_users,
        "total_analyses": total_analyses,
        "total_chandas": total_chandas,
        "analyses_per_day": [
            {"date": str(r.date), "count": r.count} for r in recent_analyses
        ],
        "top_meters": [
            {"name": r.matched_meter_name, "count": r.count} for r in top_meters
        ],
    }


@router.get("/users")
def list_users(
    db: Annotated[Session, Depends(get_db)],
    admin: Annotated[User, Depends(get_current_admin)],
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    search: str = Query(""),
):
    query = db.query(User)
    if search:
        query = query.filter(
            (User.email.ilike(f"%{search}%")) | (User.username.ilike(f"%{search}%"))
        )
    total = query.count()
    users = query.order_by(User.created_at.desc()).offset(skip).limit(limit).all()
    return {
        "items": [
            {
                "id": u.id, "email": u.email, "username": u.username,
                "role": u.role, "is_active": u.is_active, "is_verified": u.is_verified,
                "created_at": u.created_at.isoformat(),
                "last_login": u.last_login.isoformat() if u.last_login else None,
            }
            for u in users
        ],
        "total": total,
    }


@router.patch("/users/{user_id}")
def update_user(
    user_id: int,
    data: AdminUserUpdate,
    db: Annotated[Session, Depends(get_db)],
    admin: Annotated[User, Depends(get_current_admin)],
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if data.role is not None:
        user.role = data.role
    if data.is_active is not None:
        user.is_active = data.is_active
    if data.is_verified is not None:
        user.is_verified = data.is_verified
    db.commit()
    return {"message": "User updated", "id": user_id}


@router.delete("/users/{user_id}", response_model=MessageResponse)
def delete_user(
    user_id: int,
    db: Annotated[Session, Depends(get_db)],
    admin: Annotated[User, Depends(get_current_admin)],
):
    if user_id == admin.id:
        raise HTTPException(status_code=400, detail="Cannot delete your own account")
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return MessageResponse(message="User deleted")


@router.post("/chandas", status_code=201)
def create_chandas(
    data: ChandasCreate,
    db: Annotated[Session, Depends(get_db)],
    admin: Annotated[User, Depends(get_current_admin)],
):
    chandas = Chandas(**data.model_dump())
    db.add(chandas)
    db.commit()
    db.refresh(chandas)
    return {"message": "Meter created", "id": chandas.id}


@router.patch("/chandas/{chandas_id}")
def update_chandas(
    chandas_id: int,
    data: ChandasUpdate,
    db: Annotated[Session, Depends(get_db)],
    admin: Annotated[User, Depends(get_current_admin)],
):
    meter = db.query(Chandas).filter(Chandas.id == chandas_id).first()
    if not meter:
        raise HTTPException(status_code=404, detail="Meter not found")
    for k, v in data.model_dump(exclude_none=True).items():
        setattr(meter, k, v)
    db.commit()
    return {"message": "Meter updated", "id": chandas_id}


@router.delete("/chandas/{chandas_id}", response_model=MessageResponse)
def delete_chandas(
    chandas_id: int,
    db: Annotated[Session, Depends(get_db)],
    admin: Annotated[User, Depends(get_current_admin)],
):
    meter = db.query(Chandas).filter(Chandas.id == chandas_id).first()
    if not meter:
        raise HTTPException(status_code=404, detail="Meter not found")
    db.delete(meter)
    db.commit()
    return MessageResponse(message="Meter deleted")


@router.get("/logs")
def get_audit_logs(
    db: Annotated[Session, Depends(get_db)],
    admin: Annotated[User, Depends(get_current_admin)],
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
):
    total = db.query(AuditLog).count()
    logs = (
        db.query(AuditLog)
        .order_by(AuditLog.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
    return {
        "items": [
            {
                "id": l.id, "user_id": l.user_id, "action": l.action,
                "entity": l.entity, "entity_id": l.entity_id,
                "ip_address": l.ip_address,
                "created_at": l.created_at.isoformat(),
            }
            for l in logs
        ],
        "total": total,
    }
