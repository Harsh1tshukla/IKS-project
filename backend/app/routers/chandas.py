from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from typing import Annotated

from app.core.dependencies import get_current_active_user, get_optional_user
from app.database import get_db
from app.models.chandas import Chandas
from app.models.analysis import Favorite
from app.models.user import User
from app.schemas.chandas import ChandasResponse, ChandasListItem, CompareResponse
from app.schemas.auth import MessageResponse

router = APIRouter(prefix="/chandas", tags=["Chandas"])


def _is_favorited(db: Session, user: User | None, chandas_id: int) -> bool:
    if not user:
        return False
    return db.query(Favorite).filter(
        Favorite.user_id == user.id,
        Favorite.chandas_id == chandas_id,
    ).first() is not None


@router.get("", response_model=dict)
def list_chandas(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User | None, Depends(get_optional_user)] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    search: str = Query(""),
    category: str = Query(""),
    difficulty: str = Query(""),
    syllables: int | None = Query(None),
    sort_by: str = Query("popularity_rank"),
):
    query = db.query(Chandas).filter(Chandas.is_active == True)

    if search:
        query = query.filter(
            (Chandas.name.ilike(f"%{search}%")) |
            (Chandas.name_devanagari.ilike(f"%{search}%")) |
            (Chandas.description.ilike(f"%{search}%")) |
            (Chandas.gana_formula.ilike(f"%{search}%"))
        )
    if category:
        query = query.filter(Chandas.category == category)
    if difficulty:
        query = query.filter(Chandas.difficulty == difficulty)
    if syllables:
        query = query.filter(Chandas.syllables_per_pada == syllables)

    total = query.count()

    if sort_by == "name":
        query = query.order_by(Chandas.name)
    elif sort_by == "syllables":
        query = query.order_by(Chandas.syllables_per_pada)
    else:
        query = query.order_by(Chandas.popularity_rank)

    items = query.offset(skip).limit(limit).all()

    return {
        "items": [
            {
                "id": c.id,
                "name": c.name,
                "name_devanagari": c.name_devanagari,
                "name_iast": c.name_iast,
                "pattern": c.pattern,
                "syllables_per_pada": c.syllables_per_pada,
                "num_padas": c.num_padas,
                "category": c.category,
                "difficulty": c.difficulty,
                "gana_formula": c.gana_formula,
                "description": c.description[:200],
                "popularity_rank": c.popularity_rank,
                "is_favorited": _is_favorited(db, current_user, c.id),
            }
            for c in items
        ],
        "total": total,
        "skip": skip,
        "limit": limit,
    }


@router.get("/categories")
def get_categories(db: Annotated[Session, Depends(get_db)]):
    from sqlalchemy import func
    cats = db.query(Chandas.category, func.count(Chandas.id)).group_by(Chandas.category).all()
    return [{"category": c, "count": n} for c, n in cats]


@router.get("/compare")
def compare_chandas(
    a: int = Query(..., description="First meter ID"),
    b: int = Query(..., description="Second meter ID"),
    db: Session = Depends(get_db),
    current_user: User | None = Depends(get_optional_user),
):
    meter_a = db.query(Chandas).filter(Chandas.id == a).first()
    meter_b = db.query(Chandas).filter(Chandas.id == b).first()

    if not meter_a or not meter_b:
        raise HTTPException(status_code=404, detail="One or both meters not found")

    def meter_to_dict(m: Chandas) -> dict:
        return {
            "id": m.id, "name": m.name, "name_devanagari": m.name_devanagari,
            "pattern": m.pattern, "syllables_per_pada": m.syllables_per_pada,
            "num_padas": m.num_padas, "gana_formula": m.gana_formula,
            "category": m.category, "family": m.family, "difficulty": m.difficulty,
            "description": m.description, "origin": m.origin,
            "classical_usage": m.classical_usage, "rules": m.rules,
            "yati_positions": m.yati_positions, "examples": m.examples,
            "related_meters": m.related_meters, "reference": m.reference,
            "is_favorited": _is_favorited(db, current_user, m.id),
        }

    # Build differences
    differences = []
    if meter_a.syllables_per_pada != meter_b.syllables_per_pada:
        differences.append({
            "field": "Syllables per pāda",
            "a": meter_a.syllables_per_pada,
            "b": meter_b.syllables_per_pada,
        })
    if meter_a.category != meter_b.category:
        differences.append({"field": "Category", "a": meter_a.category, "b": meter_b.category})
    if meter_a.family != meter_b.family:
        differences.append({"field": "Family", "a": meter_a.family, "b": meter_b.family})
    if meter_a.num_padas != meter_b.num_padas:
        differences.append({"field": "Number of pādas", "a": meter_a.num_padas, "b": meter_b.num_padas})
    if meter_a.pattern != meter_b.pattern:
        differences.append({"field": "Pattern", "a": meter_a.pattern, "b": meter_b.pattern})

    # Common features
    common = []
    if meter_a.category == meter_b.category:
        common.append(f"Both are {meter_a.category} meters")
    if meter_a.family == meter_b.family:
        common.append(f"Both belong to the {meter_a.family} family")
    if meter_a.num_padas == meter_b.num_padas:
        common.append(f"Both have {meter_a.num_padas} pādas")
    if meter_a.difficulty == meter_b.difficulty:
        common.append(f"Both have {meter_a.difficulty} difficulty")

    return {
        "meter_a": meter_to_dict(meter_a),
        "meter_b": meter_to_dict(meter_b),
        "differences": differences,
        "common_features": common,
    }


@router.get("/{chandas_id}")
def get_chandas(
    chandas_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User | None, Depends(get_optional_user)] = None,
):
    meter = db.query(Chandas).filter(Chandas.id == chandas_id).first()
    if not meter:
        raise HTTPException(status_code=404, detail="Meter not found")
    data = {c.name: getattr(meter, c.name) for c in meter.__table__.columns}
    data["is_favorited"] = _is_favorited(db, current_user, chandas_id)
    return data


@router.post("/{chandas_id}/favorite", response_model=MessageResponse)
def toggle_favorite(
    chandas_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    meter = db.query(Chandas).filter(Chandas.id == chandas_id).first()
    if not meter:
        raise HTTPException(status_code=404, detail="Meter not found")

    existing = db.query(Favorite).filter(
        Favorite.user_id == current_user.id,
        Favorite.chandas_id == chandas_id,
    ).first()

    if existing:
        db.delete(existing)
        db.commit()
        return MessageResponse(message="Removed from favorites")
    else:
        db.add(Favorite(user_id=current_user.id, chandas_id=chandas_id))
        db.commit()
        return MessageResponse(message="Added to favorites")
