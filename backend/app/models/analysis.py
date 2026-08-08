from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Text, JSON, Float, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.database import Base


class AnalysisHistory(Base):
    __tablename__ = "analysis_history"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=True)

    # Input
    input_text = Column(Text, nullable=False)
    script_type = Column(String(20), nullable=False)  # devanagari, iast, itrans

    # Result (full JSON from engine)
    result = Column(JSON, nullable=False)

    # Quick-access fields
    matched_meter_id = Column(Integer, ForeignKey("chandas.id"), nullable=True)
    matched_meter_name = Column(String(200), nullable=True)
    confidence = Column(Float, nullable=True)

    is_favorite = Column(Boolean, default=False)
    title = Column(String(300), nullable=True)
    notes = Column(Text, nullable=True)

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    user = relationship("User", back_populates="analyses")
    saved_results = relationship("SavedResult", back_populates="analysis", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Analysis {self.id} — {self.matched_meter_name} ({self.confidence:.0%})>"


class SavedResult(Base):
    __tablename__ = "saved_results"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    analysis_id = Column(Integer, ForeignKey("analysis_history.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(300), nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    user = relationship("User", back_populates="saved_results")
    analysis = relationship("AnalysisHistory", back_populates="saved_results")


class Favorite(Base):
    __tablename__ = "favorites"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    chandas_id = Column(Integer, ForeignKey("chandas.id", ondelete="CASCADE"), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    user = relationship("User", back_populates="favorites")
    chandas = relationship("Chandas", back_populates="favorites")


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    action = Column(String(100), nullable=False)
    entity = Column(String(100), nullable=True)
    entity_id = Column(Integer, nullable=True)
    detail = Column(JSON, nullable=True)
    ip_address = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    user = relationship("User", back_populates="audit_logs")
