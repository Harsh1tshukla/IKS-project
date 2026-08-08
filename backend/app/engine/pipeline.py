"""
Main Analysis Pipeline

Orchestrates the complete Sanskrit prosody analysis:
Input verse → Normalize → Detect script → Transliterate to IAST
→ Split pādas → Syllabify → Classify Laghu/Guru
→ Generate pattern → Match database → Rank → Explain

Returns a structured AnalysisResult dict suitable for API response and DB storage.
"""

from dataclasses import dataclass, field, asdict
from typing import Any

from app.engine.normalizer import full_normalize, split_into_padas
from app.engine.syllabifier import syllabify_padas, Akshara
from app.engine.classifier import classify_all_padas, ClassifiedAkshara, get_pattern
from app.engine.matcher import PatternMatcher, MatchResult
from app.utils.transliteration import to_iast, detect_script


@dataclass
class SyllableInfo:
    text: str
    weight: str          # "G" or "L"
    reason: str
    vowel: str
    pada_index: int
    syllable_index: int
    is_last_in_pada: bool


@dataclass
class PadaResult:
    index: int
    iast_text: str
    syllables: list[SyllableInfo]
    pattern: str
    syllable_count: int


@dataclass
class AnalysisResult:
    # Input
    input_text: str
    script_type: str
    iast_text: str

    # Processing
    padas: list[PadaResult]
    full_pattern: str               # "GGLGLL|GGLGLL|GGLGLL|GGLGLL"
    total_syllables: int
    syllables_per_pada: int

    # Matches
    top_match: dict[str, Any] | None
    alternate_matches: list[dict[str, Any]]

    # Metadata
    success: bool
    error: str | None = None


def _serialize_match(match: MatchResult) -> dict[str, Any]:
    return {
        "meter_id": match.meter_id,
        "meter_name": match.meter_name,
        "meter_name_devanagari": match.meter_name_devanagari,
        "confidence": match.confidence,
        "pattern_input": match.pattern_input,
        "pattern_meter": match.pattern_meter,
        "mismatched_positions": match.mismatched_positions,
        "syllable_count_input": match.syllable_count_input,
        "syllable_count_meter": match.syllable_count_meter,
        "is_exact": match.is_exact,
        "explanation": match.explanation,
    }


def _serialize_syllable(cs: ClassifiedAkshara) -> dict[str, Any]:
    return {
        "text": cs.akshara.text,
        "weight": cs.weight,
        "reason": cs.reason,
        "vowel": cs.akshara.vowel,
        "pada_index": cs.akshara.pada_index,
        "syllable_index": cs.akshara.syllable_index,
        "is_last_in_pada": cs.is_last_in_pada,
        "has_anusvara": cs.akshara.has_anusvara,
        "has_visarga": cs.akshara.has_visarga,
        "coda_cluster_size": cs.akshara.coda_cluster_size,
    }


class AnalysisPipeline:
    """Full Sanskrit prosody analysis pipeline."""

    def __init__(self, meter_candidates: list[dict]):
        """
        meter_candidates: list of dicts from Chandas DB with keys:
          id, name, name_devanagari, pattern, syllables_per_pada
        """
        self.meter_candidates = meter_candidates
        self.matcher = PatternMatcher()

    def analyze(self, input_text: str, script: str | None = None) -> dict[str, Any]:
        """
        Run the complete analysis pipeline.
        Returns a dict suitable for JSON serialization.
        """
        try:
            return self._run(input_text, script)
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "input_text": input_text,
                "script_type": script or "unknown",
                "iast_text": "",
                "padas": [],
                "full_pattern": "",
                "total_syllables": 0,
                "syllables_per_pada": 0,
                "top_match": None,
                "alternate_matches": [],
            }

    def _run(self, input_text: str, script: str | None) -> dict[str, Any]:
        # Step 1: Detect script
        detected_script = script or detect_script(input_text)

        # Step 2: Normalize
        normalized = full_normalize(input_text)

        # Step 3: Transliterate to IAST
        iast_text, detected_script = to_iast(normalized, detected_script)

        # Step 4: Split into pādas
        padas_text = split_into_padas(iast_text)
        if not padas_text:
            raise ValueError("No text found after normalization.")

        # Step 5: Syllabify each pāda
        syllabified = syllabify_padas(padas_text)

        # Step 6: Classify Laghu/Guru
        all_classified, full_pattern = classify_all_padas(syllabified)

        # Step 7: Build per-pāda results
        pada_patterns = []
        padas_result = []
        total_syllables = 0

        for pi, (pada_txt, classified_list) in enumerate(zip(padas_text, all_classified)):
            pat = get_pattern(classified_list)
            pada_patterns.append(pat)
            total_syllables += len(classified_list)

            syllables_info = [_serialize_syllable(cs) for cs in classified_list]

            padas_result.append({
                "index": pi,
                "iast_text": pada_txt,
                "syllables": syllables_info,
                "pattern": pat,
                "syllable_count": len(classified_list),
            })

        syllables_per_pada = len(pada_patterns[0]) if pada_patterns else 0

        # Step 8: Match against database
        matches = self.matcher.match(pada_patterns, self.meter_candidates, top_n=5)

        top_match = _serialize_match(matches[0]) if matches else None
        alternate_matches = [_serialize_match(m) for m in matches[1:]] if len(matches) > 1 else []

        return {
            "success": True,
            "error": None,
            "input_text": input_text,
            "script_type": detected_script,
            "iast_text": iast_text,
            "padas": padas_result,
            "full_pattern": full_pattern,
            "total_syllables": total_syllables,
            "syllables_per_pada": syllables_per_pada,
            "top_match": top_match,
            "alternate_matches": alternate_matches,
        }
