"""
Laghu/Guru Classifier

Classifies each Akshara as Laghu (L) or Guru (G) according to
classical Sanskrit prosody rules:

GURU if any of:
  1. Long vowel (ā ī ū e ai o au ṝ ḹ)
  2. Anusvara (ṃ) follows the vowel
  3. Visarga (ḥ) follows the vowel
  4. Short vowel + cluster of 2+ consonants (positional heaviness)
  5. Short vowel + single consonant at line-end (traditional convention)

LAGHU otherwise (short vowel, no cluster, no anusvara/visarga).

The last syllable of a pāda is traditionally anceps (free weight),
but we mark it with the actual pattern since it defaults to Guru
in most meters' line-ending position.
"""

from dataclasses import dataclass
from app.engine.syllabifier import Akshara, SHORT_VOWELS, LONG_VOWELS


@dataclass
class ClassifiedAkshara:
    akshara: Akshara
    weight: str          # "G" = Guru, "L" = Laghu
    reason: str          # human-readable explanation
    is_last_in_pada: bool = False

    def __repr__(self):
        return f"ClassifiedAkshara('{self.akshara.text}' → {self.weight}: {self.reason})"


def classify_akshara(
    akshara: Akshara,
    is_last: bool = False,
) -> ClassifiedAkshara:
    """
    Apply classical Sanskrit prosody rules to determine Guru or Laghu.
    """
    vowel = akshara.vowel

    # Rule 1: Long vowel → Guru
    if vowel in LONG_VOWELS:
        return ClassifiedAkshara(
            akshara=akshara,
            weight="G",
            reason=f"Long vowel '{vowel}' (dīrgha svara)",
            is_last_in_pada=is_last,
        )

    # Rule 2: Anusvara → Guru
    if akshara.has_anusvara:
        return ClassifiedAkshara(
            akshara=akshara,
            weight="G",
            reason=f"Short vowel + anusvara (ṃ) — positional Guru",
            is_last_in_pada=is_last,
        )

    # Rule 3: Visarga → Guru
    if akshara.has_visarga:
        return ClassifiedAkshara(
            akshara=akshara,
            weight="G",
            reason=f"Short vowel + visarga (ḥ) — positional Guru",
            is_last_in_pada=is_last,
        )

    # Rule 4: Short vowel + consonant cluster (2+ consonants) → Guru
    if akshara.coda_cluster_size >= 2:
        return ClassifiedAkshara(
            akshara=akshara,
            weight="G",
            reason=(
                f"Short vowel '{vowel}' followed by conjunct cluster "
                f"({akshara.coda_cluster_size} consonants) — positional Guru (saṃyogapūrva)"
            ),
            is_last_in_pada=is_last,
        )

    # Rule 5: Last syllable of pāda — traditionally anceps, practical default Guru
    # We still mark it as the actual value; the matcher handles anceps
    # (Some grammarians treat it as Guru in all cases)
    if is_last and akshara.coda_cluster_size == 1:
        return ClassifiedAkshara(
            akshara=akshara,
            weight="G",
            reason=f"Short vowel + single coda consonant at line-end — Guru by position",
            is_last_in_pada=is_last,
        )

    # Laghu: short vowel, no anusvara/visarga, at most 1 following consonant
    return ClassifiedAkshara(
        akshara=akshara,
        weight="L",
        reason=f"Short vowel '{vowel}' with no following cluster — Laghu (hrasva)",
        is_last_in_pada=is_last,
    )


def classify_pada(aksharas: list[Akshara]) -> list[ClassifiedAkshara]:
    """Classify all aksharas in a pāda."""
    classified = []
    for i, akshara in enumerate(aksharas):
        is_last = i == len(aksharas) - 1
        classified.append(classify_akshara(akshara, is_last=is_last))
    return classified


def get_pattern(classified: list[ClassifiedAkshara]) -> str:
    """Return the pattern string (sequence of L and G) for a classified pāda."""
    return "".join(c.weight for c in classified)


def classify_all_padas(
    syllabified_padas: list[list[Akshara]],
) -> tuple[list[list[ClassifiedAkshara]], str]:
    """
    Classify all pādas and return:
    - list of ClassifiedAkshara lists per pāda
    - full pattern string (all pādas concatenated, with | separators)
    """
    all_classified = []
    pattern_parts = []

    for aksharas in syllabified_padas:
        classified = classify_pada(aksharas)
        all_classified.append(classified)
        pattern_parts.append(get_pattern(classified))

    full_pattern = "|".join(pattern_parts)
    return all_classified, full_pattern
