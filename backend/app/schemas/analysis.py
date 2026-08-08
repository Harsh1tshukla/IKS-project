from pydantic import BaseModel, Field
from datetime import datetime
from typing import Any


class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=5, max_length=2000, description="Sanskrit verse text")
    script: str | None = Field(None, description="Script type: devanagari, iast, itrans. Auto-detected if not provided.")

    class Config:
        json_schema_extra = {
            "example": {
                "text": "कश्चित्कान्ताविरहगुरुणा स्वाधिकारात्प्रमत्तः",
                "script": "devanagari"
            }
        }


class SyllableDetail(BaseModel):
    text: str
    weight: str
    reason: str
    vowel: str
    pada_index: int
    syllable_index: int
    is_last_in_pada: bool
    has_anusvara: bool
    has_visarga: bool
    coda_cluster_size: int


class PadaDetail(BaseModel):
    index: int
    iast_text: str
    syllables: list[SyllableDetail]
    pattern: str
    syllable_count: int


class MatchDetail(BaseModel):
    meter_id: int | None
    meter_name: str
    meter_name_devanagari: str
    confidence: float
    pattern_input: str
    pattern_meter: str
    mismatched_positions: list[int]
    syllable_count_input: int
    syllable_count_meter: int
    is_exact: bool
    explanation: str


class AnalyzeResponse(BaseModel):
    success: bool
    error: str | None
    input_text: str
    script_type: str
    iast_text: str
    padas: list[PadaDetail]
    full_pattern: str
    total_syllables: int
    syllables_per_pada: int
    top_match: MatchDetail | None
    alternate_matches: list[MatchDetail]
    analysis_id: int | None = None  # Set when saved to DB


class HistoryItemResponse(BaseModel):
    id: int
    input_text: str
    script_type: str
    matched_meter_name: str | None
    confidence: float | None
    is_favorite: bool
    title: str | None
    created_at: datetime

    class Config:
        from_attributes = True


class SaveResultRequest(BaseModel):
    analysis_id: int
    name: str = Field(..., min_length=1, max_length=300)
    notes: str | None = None


class UpdateAnalysisRequest(BaseModel):
    title: str | None = None
    notes: str | None = None
    is_favorite: bool | None = None
