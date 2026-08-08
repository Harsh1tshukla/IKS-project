from pydantic import BaseModel, Field
from typing import Any


class ChandasBase(BaseModel):
    name: str
    name_devanagari: str | None
    name_iast: str | None
    pattern: str
    syllables_per_pada: int
    total_syllables: int
    num_padas: int
    gana_formula: str | None
    category: str
    family: str | None
    difficulty: str
    description: str
    origin: str | None
    classical_usage: str | None
    rules: str | None
    yati_positions: list[int] | None
    examples: list[dict[str, Any]]
    related_meters: list[str]
    reference: str | None
    popularity_rank: int


class ChandasCreate(ChandasBase):
    pass


class ChandasUpdate(BaseModel):
    name: str | None = None
    name_devanagari: str | None = None
    pattern: str | None = None
    syllables_per_pada: int | None = None
    gana_formula: str | None = None
    category: str | None = None
    difficulty: str | None = None
    description: str | None = None
    origin: str | None = None
    classical_usage: str | None = None
    rules: str | None = None
    yati_positions: list[int] | None = None
    examples: list[dict[str, Any]] | None = None
    related_meters: list[str] | None = None
    reference: str | None = None
    popularity_rank: int | None = None
    is_active: bool | None = None


class ChandasResponse(ChandasBase):
    id: int
    is_active: bool
    is_favorited: bool = False

    class Config:
        from_attributes = True


class ChandasListItem(BaseModel):
    id: int
    name: str
    name_devanagari: str | None
    pattern: str
    syllables_per_pada: int
    category: str
    difficulty: str
    popularity_rank: int
    description: str
    is_favorited: bool = False

    class Config:
        from_attributes = True


class CompareResponse(BaseModel):
    meter_a: ChandasResponse
    meter_b: ChandasResponse
    differences: list[dict[str, Any]]
    common_features: list[str]
