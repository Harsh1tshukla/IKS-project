from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.analysis import AnalysisHistory, SavedResult, Favorite, AuditLog
from app.models.chandas import Chandas
from app.models.user import User
from app.schemas.analysis import AnalyzeRequest, UpdateAnalysisRequest
from app.engine.pipeline import AnalysisPipeline


class AnalysisService:

    def _get_meter_candidates(self, db: Session) -> list[dict]:
        meters = db.query(
            Chandas.id,
            Chandas.name,
            Chandas.name_devanagari,
            Chandas.pattern,
            Chandas.syllables_per_pada,
        ).filter(Chandas.is_active == True).all()

        return [
            {
                "id": m.id,
                "name": m.name,
                "name_devanagari": m.name_devanagari or "",
                "pattern": m.pattern,
                "syllables_per_pada": m.syllables_per_pada,
            }
            for m in meters
        ]

    def analyze(
        self,
        db: Session,
        request: AnalyzeRequest,
        user: User | None = None,
    ) -> dict:
        # Load meter candidates from DB
        candidates = self._get_meter_candidates(db)
        if not candidates:
            raise HTTPException(status_code=503, detail="Chandas database is empty. Please run seed_data.py.")

        # Run analysis pipeline
        pipeline = AnalysisPipeline(meter_candidates=candidates)
        result = pipeline.analyze(request.text, request.script)

        # Save to history if user is authenticated
        analysis_id = None
        if user:
            meter_id = None
            meter_name = None
            confidence = None

            if result.get("top_match"):
                top = result["top_match"]
                meter_id = top.get("meter_id")
                meter_name = top.get("meter_name")
                confidence = top.get("confidence")

            history = AnalysisHistory(
                user_id=user.id,
                input_text=request.text,
                script_type=result.get("script_type", "unknown"),
                result=result,
                matched_meter_id=meter_id,
                matched_meter_name=meter_name,
                confidence=confidence,
            )
            db.add(history)
            db.commit()
            db.refresh(history)
            analysis_id = history.id

            # Audit
            db.add(AuditLog(user_id=user.id, action="analyze", entity="analysis", entity_id=analysis_id))
            db.commit()

        result["analysis_id"] = analysis_id
        return result

    def get_history(
        self,
        db: Session,
        user: User,
        skip: int = 0,
        limit: int = 20,
        search: str = "",
        favorites_only: bool = False,
    ) -> tuple[list[AnalysisHistory], int]:
        query = db.query(AnalysisHistory).filter(AnalysisHistory.user_id == user.id)

        if search:
            query = query.filter(
                (AnalysisHistory.input_text.ilike(f"%{search}%")) |
                (AnalysisHistory.matched_meter_name.ilike(f"%{search}%")) |
                (AnalysisHistory.title.ilike(f"%{search}%"))
            )
        if favorites_only:
            query = query.filter(AnalysisHistory.is_favorite == True)

        total = query.count()
        items = query.order_by(AnalysisHistory.created_at.desc()).offset(skip).limit(limit).all()
        return items, total

    def get_analysis(self, db: Session, analysis_id: int, user: User) -> AnalysisHistory:
        item = db.query(AnalysisHistory).filter(
            AnalysisHistory.id == analysis_id,
            AnalysisHistory.user_id == user.id,
        ).first()
        if not item:
            raise HTTPException(status_code=404, detail="Analysis not found")
        return item

    def update_analysis(
        self, db: Session, analysis_id: int, user: User, data: UpdateAnalysisRequest
    ) -> AnalysisHistory:
        item = self.get_analysis(db, analysis_id, user)
        if data.title is not None:
            item.title = data.title
        if data.notes is not None:
            item.notes = data.notes
        if data.is_favorite is not None:
            item.is_favorite = data.is_favorite
        db.commit()
        db.refresh(item)
        return item

    def delete_analysis(self, db: Session, analysis_id: int, user: User) -> None:
        item = self.get_analysis(db, analysis_id, user)
        db.delete(item)
        db.commit()

    def get_stats(self, db: Session, user: User) -> dict:
        total = db.query(AnalysisHistory).filter(AnalysisHistory.user_id == user.id).count()
        favorites = db.query(AnalysisHistory).filter(
            AnalysisHistory.user_id == user.id,
            AnalysisHistory.is_favorite == True
        ).count()
        saved = db.query(SavedResult).filter(SavedResult.user_id == user.id).count()
        fav_meters = db.query(Favorite).filter(Favorite.user_id == user.id).count()

        # Top meters used
        from sqlalchemy import func
        top_meters = (
            db.query(
                AnalysisHistory.matched_meter_name,
                func.count(AnalysisHistory.id).label("count")
            )
            .filter(
                AnalysisHistory.user_id == user.id,
                AnalysisHistory.matched_meter_name != None
            )
            .group_by(AnalysisHistory.matched_meter_name)
            .order_by(func.count(AnalysisHistory.id).desc())
            .limit(5)
            .all()
        )

        return {
            "total_analyses": total,
            "favorite_analyses": favorites,
            "saved_results": saved,
            "favorite_meters": fav_meters,
            "top_meters": [{"name": m.matched_meter_name, "count": m.count} for m in top_meters],
        }


analysis_service = AnalysisService()
