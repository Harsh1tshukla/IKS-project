from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import Annotated

from app.core.dependencies import get_current_active_user, get_optional_user
from app.database import get_db
from app.schemas.analysis import (
    AnalyzeRequest, AnalyzeResponse, HistoryItemResponse,
    UpdateAnalysisRequest,
)
from app.services.analysis_service import analysis_service
from app.models.user import User
from app.schemas.auth import MessageResponse

router = APIRouter(prefix="/analysis", tags=["Analysis"])


@router.post("/analyze", response_model=AnalyzeResponse)
def analyze(
    request: AnalyzeRequest,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User | None, Depends(get_optional_user)] = None,
):
    """Run prosody analysis on a Sanskrit verse. Auth optional (saves to history if logged in)."""
    result = analysis_service.analyze(db, request, user=current_user)
    return result


@router.get("/history")
def get_history(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)],
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    search: str = Query(""),
    favorites_only: bool = Query(False),
):
    items, total = analysis_service.get_history(
        db, current_user, skip=skip, limit=limit,
        search=search, favorites_only=favorites_only
    )
    return {
        "items": [
            {
                "id": item.id,
                "input_text": item.input_text[:100],
                "script_type": item.script_type,
                "matched_meter_name": item.matched_meter_name,
                "confidence": item.confidence,
                "is_favorite": item.is_favorite,
                "title": item.title,
                "created_at": item.created_at.isoformat(),
            }
            for item in items
        ],
        "total": total,
        "skip": skip,
        "limit": limit,
    }


@router.get("/history/{analysis_id}")
def get_analysis_detail(
    analysis_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    item = analysis_service.get_analysis(db, analysis_id, current_user)
    return {
        "id": item.id,
        "input_text": item.input_text,
        "script_type": item.script_type,
        "result": item.result,
        "matched_meter_name": item.matched_meter_name,
        "confidence": item.confidence,
        "is_favorite": item.is_favorite,
        "title": item.title,
        "notes": item.notes,
        "created_at": item.created_at.isoformat(),
    }


@router.patch("/history/{analysis_id}")
def update_analysis(
    analysis_id: int,
    data: UpdateAnalysisRequest,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    item = analysis_service.update_analysis(db, analysis_id, current_user, data)
    return {"message": "Updated", "id": item.id, "is_favorite": item.is_favorite}


@router.delete("/history/{analysis_id}", response_model=MessageResponse)
def delete_analysis(
    analysis_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    analysis_service.delete_analysis(db, analysis_id, current_user)
    return MessageResponse(message="Analysis deleted")


@router.get("/stats")
def get_stats(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    return analysis_service.get_stats(db, current_user)
