"""
Sanskrit Syllabifier (Akshara Segmentation)

Parses IAST text into a list of Akshara objects, each containing:
  - text: the IAST representation of the syllable
  - vowel: the nuclear vowel
  - onset: consonants before the vowel
  - coda_cluster_size: number of consonants after the vowel (before next vowel)
  - has_anusvara: bool
  - has_visarga: bool
  - position: (pada_index, syllable_index)

This module uses a greedy phoneme parser on IAST text.
"""

from dataclasses import dataclass, field
from typing import NamedTuple


# ─────────────────────────────────────────────────────────────────────────────
# Phoneme definitions (IAST)
# ─────────────────────────────────────────────────────────────────────────────

# Vowels ordered from longest match to shortest (critical for greedy parsing)
IAST_VOWELS: list[str] = [
    "ai", "au",                          # diphthongs (2 chars)
    "ā", "ī", "ū", "ṛ", "ṝ", "ḷ", "ḹ", # long/special (1 Unicode char)
    "e", "o",                            # mid vowels
    "a", "i", "u",                       # short (1 ASCII char)
]

SHORT_VOWELS = {"a", "i", "u", "ṛ", "ḷ"}
LONG_VOWELS  = {"ā", "ī", "ū", "ṝ", "ḹ", "e", "ai", "o", "au"}

# Consonants ordered from longest match to shortest
IAST_CONSONANTS: list[str] = [
    # Aspirates (digraphs) — MUST come before single consonants
    "kh", "gh", "ch", "jh", "ṭh", "ḍh", "th", "dh", "ph", "bh",
    # Retroflex
    "ṭ", "ḍ", "ṇ",
    # Sibilants / fricatives
    "ś", "ṣ",
    # Nasals
    "ṅ", "ñ",
    # Single consonants
    "k", "g", "c", "j",
    "t", "d", "n",
    "p", "b", "m",
    "y", "r", "l", "v",
    "s", "h",
]

ANUSVARA = "ṃ"
VISARGA  = "ḥ"
AVAGRAHA = "'"


def _parse_phonemes(iast_text: str) -> list[str]:
    """
    Parse an IAST string into a list of phonemes.
    Each phoneme is a vowel, consonant, anusvara, visarga, or space.
    """
    phonemes: list[str] = []
    i = 0
    text = iast_text.strip()

    while i < len(text):
        ch = text[i]

        if ch in (" ", "\n", "\t"):
            phonemes.append(" ")
            i += 1
            continue

        if ch == ANUSVARA:
            phonemes.append(ANUSVARA)
            i += 1
            continue

        if ch == VISARGA:
            phonemes.append(VISARGA)
            i += 1
            continue

        if ch == AVAGRAHA:
            i += 1
            continue

        # Try vowels (longest match first)
        matched = False
        for v in IAST_VOWELS:
            if text[i:i + len(v)] == v:
                phonemes.append(v)
                i += len(v)
                matched = True
                break

        if matched:
            continue

        # Try consonants (longest match first)
        for c in IAST_CONSONANTS:
            if text[i:i + len(c)] == c:
                phonemes.append(c)
                i += len(c)
                matched = True
                break

        if matched:
            continue

        # Unknown character — skip
        i += 1

    return phonemes


def _is_vowel(p: str) -> bool:
    return p in IAST_VOWELS


def _is_consonant(p: str) -> bool:
    return p in IAST_CONSONANTS


# ─────────────────────────────────────────────────────────────────────────────
# Akshara (syllable) dataclass
# ─────────────────────────────────────────────────────────────────────────────

@dataclass
class Akshara:
    text: str                    # raw IAST text of this syllable
    vowel: str                   # nuclear vowel
    onset: list[str]             # onset consonants
    coda_cluster_size: int       # number of consonants after vowel (positional)
    has_anusvara: bool = False
    has_visarga: bool = False
    pada_index: int = 0
    syllable_index: int = 0

    def is_long_vowel(self) -> bool:
        return self.vowel in LONG_VOWELS

    def __repr__(self):
        return (f"Akshara('{self.text}', vowel='{self.vowel}', "
                f"cluster={self.coda_cluster_size}, "
                f"anusv={self.has_anusvara}, visarg={self.has_visarga})")


def syllabify_iast(iast_text: str, pada_index: int = 0) -> list[Akshara]:
    """
    Split a single pāda (IAST string) into Akshara objects.

    Algorithm:
    1. Parse into phonemes
    2. Find each vowel — it forms the nucleus of a syllable
    3. Consonants before the vowel → onset
    4. After the vowel: anusvara/visarga if present, then count consonants
       before the next vowel → coda_cluster_size
    """
    phonemes = _parse_phonemes(iast_text)
    # Remove spaces for processing (they're just word boundaries in Sanskrit)
    phonemes = [p for p in phonemes if p != " "]

    aksharas: list[Akshara] = []

    # Find positions of all vowels
    vowel_positions = [i for i, p in enumerate(phonemes) if _is_vowel(p)]

    if not vowel_positions:
        return []

    pending_consonants: list[str] = []

    for idx, vpos in enumerate(vowel_positions):
        vowel = phonemes[vpos]

        # Collect onset: all consonants between previous vowel and this vowel
        onset = list(pending_consonants)

        # After the vowel: check for anusvara/visarga
        has_anusvara = False
        has_visarga = False
        pos = vpos + 1

        if pos < len(phonemes):
            if phonemes[pos] == ANUSVARA:
                has_anusvara = True
                pos += 1
            elif phonemes[pos] == VISARGA:
                has_visarga = True
                pos += 1

        # Count consonants between this vowel and the next vowel
        consonants_to_next: list[str] = []
        scan = pos
        while scan < len(phonemes) and _is_consonant(phonemes[scan]):
            consonants_to_next.append(phonemes[scan])
            scan += 1

        # For the next syllable's onset, we put all but the first consonant
        # (Sanskrit: first consonant closes the current syllable if cluster ≥ 2)
        # The current syllable's "coda cluster size" determines guru status
        coda_cluster_size = len(consonants_to_next)

        # If there's a next vowel, the consonants between are split:
        # they all contribute to position-based heaviness of THIS syllable
        # (because the first consonant technically closes this syllable)
        if idx + 1 < len(vowel_positions):
            next_vpos = vowel_positions[idx + 1]
            # All consonants strictly between current vowel (+anusv/visarg) and next vowel
            inter_consonants = [
                p for p in phonemes[pos:next_vpos]
                if _is_consonant(p)
            ]
            coda_cluster_size = len(inter_consonants)
            # The next syllable's onset: all consonants before next vowel
            # (traditional: all inter-consonants move to next syllable's onset)
            # But for laghu/guru, what matters is whether there's a cluster at all
            pending_consonants = inter_consonants
        else:
            # Last syllable
            pending_consonants = []
            # Any remaining consonants are coda
            remaining = [p for p in phonemes[pos:] if _is_consonant(p)]
            coda_cluster_size = len(remaining)

        # Build text representation
        syl_text = "".join(onset) + vowel
        if has_anusvara:
            syl_text += ANUSVARA
        if has_visarga:
            syl_text += VISARGA

        akshara = Akshara(
            text=syl_text,
            vowel=vowel,
            onset=onset,
            coda_cluster_size=coda_cluster_size,
            has_anusvara=has_anusvara,
            has_visarga=has_visarga,
            pada_index=pada_index,
            syllable_index=idx,
        )
        aksharas.append(akshara)

    return aksharas


def syllabify_padas(padas: list[str]) -> list[list[Akshara]]:
    """Syllabify a list of pādas, returning a list of Akshara lists."""
    return [syllabify_iast(pada, pada_index=i) for i, pada in enumerate(padas)]
