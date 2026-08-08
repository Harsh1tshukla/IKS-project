"""
Pattern Matcher — matches a generated L/G pattern against the Chandas database.

Scoring:
  - Exact match at a fixed position (not anceps): +2 points
  - Match at an anceps position (X): +1 point always
  - Mismatch at fixed position: 0 points, recorded as error
  - Syllable count difference: heavy penalty

Confidence = score / max_possible_score × 100
"""

from dataclasses import dataclass, field


@dataclass
class MatchResult:
    meter_id: int
    meter_name: str
    meter_name_devanagari: str
    confidence: float           # 0–100
    pattern_input: str          # input pattern per pāda (e.g., "GGLGLL")
    pattern_meter: str          # meter's canonical pattern
    mismatched_positions: list[int]   # 0-indexed positions that don't match
    syllable_count_input: int
    syllable_count_meter: int
    is_exact: bool
    explanation: str

    def __repr__(self):
        return f"<MatchResult {self.meter_name} {self.confidence:.1f}%>"


def _levenshtein(s: str, t: str) -> int:
    """Classic Levenshtein edit distance."""
    m, n = len(s), len(t)
    dp = list(range(n + 1))
    for i in range(1, m + 1):
        prev = dp[0]
        dp[0] = i
        for j in range(1, n + 1):
            temp = dp[j]
            if s[i - 1] == t[j - 1] or t[j - 1] == "X":
                dp[j] = prev
            else:
                dp[j] = 1 + min(prev, dp[j], dp[j - 1])
            prev = temp
    return dp[n]


def _score_pattern(input_pat: str, meter_pat: str) -> tuple[float, list[int]]:
    """
    Score how well input_pat matches meter_pat.
    meter_pat may contain 'X' for anceps positions.
    Returns (normalized_score 0–1, list of mismatch positions).
    """
    mismatches: list[int] = []
    score = 0.0
    max_score = 0.0

    # Pad to same length if close
    diff = len(input_pat) - len(meter_pat)
    if abs(diff) > 3:
        # Too different in length — use edit distance only
        dist = _levenshtein(input_pat, meter_pat)
        max_len = max(len(input_pat), len(meter_pat))
        normalized = max(0.0, 1.0 - dist / max_len)
        return normalized, []

    # Align by padding the shorter one
    if diff > 0:
        meter_pat = meter_pat + "X" * diff
    elif diff < 0:
        input_pat = input_pat + "X" * (-diff)

    for i, (ip, mp) in enumerate(zip(input_pat, meter_pat)):
        if mp == "X":
            # Anceps — always match
            score += 1.0
            max_score += 1.0
        elif ip == mp:
            score += 2.0
            max_score += 2.0
        else:
            mismatches.append(i)
            max_score += 2.0

    if max_score == 0:
        return 0.0, []

    return score / max_score, mismatches


def _generate_explanation(
    meter_name: str,
    input_pattern: str,
    meter_pattern: str,
    mismatches: list[int],
    confidence: float,
    syllable_count: int,
) -> str:
    """Generate a natural-language explanation for why this meter was matched."""
    lines = []

    if confidence >= 0.95:
        lines.append(
            f"The verse matches **{meter_name}** with very high confidence ({confidence:.0%}). "
            f"The pattern is an exact or near-exact match."
        )
    elif confidence >= 0.80:
        lines.append(
            f"The verse closely matches **{meter_name}** ({confidence:.0%} confidence). "
            f"Most syllables conform to the canonical pattern."
        )
    else:
        lines.append(
            f"The verse partially matches **{meter_name}** ({confidence:.0%} confidence). "
            f"Some syllables deviate from the canonical pattern."
        )

    lines.append(
        f"The verse has **{syllable_count} syllables** per pāda, "
        f"which is consistent with this meter's {len(meter_pattern)}-syllable structure."
    )

    if not mismatches:
        lines.append("All syllable weights (Laghu/Guru) match the canonical pattern perfectly.")
    else:
        pos_str = ", ".join(str(p + 1) for p in mismatches[:5])
        lines.append(
            f"Syllable positions **{pos_str}** deviate from the canonical pattern. "
            f"This may indicate poetic license (chhandas-chhuta) or an alternate form."
        )

    return " ".join(lines)


class PatternMatcher:
    """
    Matches an input L/G pattern against a list of meter candidates.
    Meter candidates are dicts with keys: id, name, name_devanagari, pattern, syllables_per_pada.
    """

    def match(
        self,
        pada_patterns: list[str],
        meter_candidates: list[dict],
        top_n: int = 5,
    ) -> list[MatchResult]:
        """
        Match each pāda's pattern against the meter database and return ranked results.

        pada_patterns: list of pattern strings, one per pāda (e.g. ["GGLGLL", "GGLGLL"])
        meter_candidates: list of meter dicts from the database
        """
        results: list[MatchResult] = []

        # Use the first pāda pattern as primary (most reliable)
        # Average across all pādas for better accuracy
        input_syllables_per_pada = len(pada_patterns[0]) if pada_patterns else 0

        for meter in meter_candidates:
            meter_pattern = meter["pattern"]
            meter_syllables = meter["syllables_per_pada"]

            # Score each pāda against the meter pattern, then average
            pada_scores = []
            all_mismatches = []

            for pi, pada_pat in enumerate(pada_patterns):
                score, mismatches = _score_pattern(pada_pat, meter_pattern)
                pada_scores.append(score)
                # Offset mismatch positions by pāda
                all_mismatches.extend(m + pi * len(pada_pat) for m in mismatches)

            avg_score = sum(pada_scores) / len(pada_scores) if pada_scores else 0.0

            # Penalty for syllable count mismatch
            count_diff = abs(input_syllables_per_pada - meter_syllables)
            if count_diff > 0:
                # Each extra/missing syllable reduces confidence by 8%
                count_penalty = min(0.4, count_diff * 0.08)
                avg_score = max(0.0, avg_score - count_penalty)

            confidence = round(avg_score * 100, 1)

            is_exact = (
                avg_score >= 0.98
                and count_diff == 0
            )

            primary_pattern = pada_patterns[0] if pada_patterns else ""
            explanation = _generate_explanation(
                meter_name=meter["name"],
                input_pattern=primary_pattern,
                meter_pattern=meter_pattern,
                mismatches=all_mismatches[:10],
                confidence=avg_score,
                syllable_count=input_syllables_per_pada,
            )

            results.append(
                MatchResult(
                    meter_id=meter["id"],
                    meter_name=meter["name"],
                    meter_name_devanagari=meter.get("name_devanagari", ""),
                    confidence=confidence,
                    pattern_input=primary_pattern,
                    pattern_meter=meter_pattern,
                    mismatched_positions=all_mismatches[:20],
                    syllable_count_input=input_syllables_per_pada,
                    syllable_count_meter=meter_syllables,
                    is_exact=is_exact,
                    explanation=explanation,
                )
            )

        # Sort by confidence descending
        results.sort(key=lambda r: r.confidence, reverse=True)
        return results[:top_n]
