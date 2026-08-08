from sqlalchemy import Column, Integer, String, Text, JSON, Float, Boolean
from sqlalchemy.orm import relationship
from app.database import Base


class Chandas(Base):
    __tablename__ = "chandas"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), unique=True, index=True, nullable=False)
    name_devanagari = Column(String(200), nullable=True)
    name_iast = Column(String(200), nullable=True)

    # Pattern stored as a string of L (laghu) and G (guru), X for anceps
    # For multi-pada meters, store one pada's pattern; total_syllables = syllables_per_pada
    pattern = Column(String(200), nullable=False)
    syllables_per_pada = Column(Integer, nullable=False)
    total_syllables = Column(Integer, nullable=False)   # syllables_per_pada × num_padas
    num_padas = Column(Integer, default=4, nullable=False)

    # Gaṇa formula (e.g., "ma-bha-na-ta-ta-ga-ga")
    gana_formula = Column(String(200), nullable=True)

    # Classification
    category = Column(String(100), nullable=False)  # sama-vrtta, ardha-sama, vishama, matra
    family = Column(String(100), nullable=True)     # trishtubh, jagati, etc.
    difficulty = Column(String(20), default="intermediate")  # beginner, intermediate, advanced

    # Educational
    description = Column(Text, nullable=False)
    origin = Column(Text, nullable=True)
    classical_usage = Column(Text, nullable=True)
    rules = Column(Text, nullable=True)
    yati_positions = Column(JSON, nullable=True)    # list of syllable positions where yati occurs

    # Examples (list of dicts with fields: text, transliteration, source, translation)
    examples = Column(JSON, default=list)

    # Related meters (list of meter names)
    related_meters = Column(JSON, default=list)

    reference = Column(String(500), nullable=True)
    popularity_rank = Column(Integer, default=999)
    is_active = Column(Boolean, default=True)

    # Relationships
    favorites = relationship("Favorite", back_populates="chandas")

    def __repr__(self):
        return f"<Chandas {self.name} ({self.syllables_per_pada} syllables/pada)>"
