"""
Sanskrit Prosody Normalizer
Strips punctuation, normalizes Unicode, removes daṇḍas, standardizes whitespace.
"""

import re
import unicodedata


# Characters to strip (daṇḍas, decorative punctuation, etc.)
_STRIP_PATTERN = re.compile(
    r"[।॥|\\/*\-_=+<>@#$%^&(){}\[\]\"';:!?,.~`]"
)

# Multiple whitespace → single space
_WHITESPACE_PATTERN = re.compile(r"[ \t]+")

# Lines that are completely empty
_EMPTY_LINE_PATTERN = re.compile(r"\n{2,}")


def normalize_text(text: str) -> str:
    """
    Normalize input Sanskrit text:
    1. Unicode NFC normalization
    2. Strip leading/trailing whitespace
    3. Remove punctuation (daṇḍas, periods, etc.)
    4. Collapse multiple spaces
    5. Preserve line breaks (each line = one pāda candidate)
    """
    # NFC normalize
    text = unicodedata.normalize("NFC", text)

    # Strip punctuation
    text = _STRIP_PATTERN.sub(" ", text)

    # Collapse horizontal whitespace
    text = _WHITESPACE_PATTERN.sub(" ", text)

    # Remove leading/trailing space per line
    lines = [line.strip() for line in text.splitlines()]

    # Remove empty lines
    lines = [line for line in lines if line]

    return "\n".join(lines)


def split_into_padas(text: str) -> list[str]:
    """
    Split normalized text into pādas.
    A pāda is a quarter-verse. If the text has explicit line breaks, use them.
    Otherwise treat the whole text as one unit.
    """
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines if lines else [text.strip()]


def remove_avagraha(text: str) -> str:
    """Remove avagraha (ऽ or ') — elided vowel marker."""
    return text.replace("ऽ", "").replace("'", "")


def normalize_anusvara(text: str) -> str:
    """Normalize chandrabindu to anusvara in IAST."""
    # ṁ (U+1E41) is sometimes used instead of ṃ (U+1E43)
    return text.replace("\u1E41", "ṃ")


def full_normalize(text: str) -> str:
    """Run the complete normalization pipeline."""
    text = normalize_text(text)
    text = remove_avagraha(text)
    text = normalize_anusvara(text)
    return text
