"""
Sanskrit Transliteration Module
Supports: Devanagari → IAST, ITRANS → IAST
All input is normalized to IAST for the prosody engine.
"""

import unicodedata
import re

# ─────────────────────────────────────────────────────────────────────────────
# Devanagari → IAST mapping tables
# ─────────────────────────────────────────────────────────────────────────────

# Independent vowels (Unicode codepoint → IAST)
DEVA_VOWELS: dict[str, str] = {
    "\u0905": "a",   # अ
    "\u0906": "ā",   # आ
    "\u0907": "i",   # इ
    "\u0908": "ī",   # ई
    "\u0909": "u",   # उ
    "\u090A": "ū",   # ऊ
    "\u090B": "ṛ",   # ऋ
    "\u0960": "ṝ",   # ॠ
    "\u090C": "ḷ",   # ऌ
    "\u0961": "ḹ",   # ॡ
    "\u090F": "e",   # ए
    "\u0910": "ai",  # ऐ
    "\u0913": "o",   # ओ
    "\u0914": "au",  # औ
}

# Vowel signs (mātrā) — come after a consonant
DEVA_MATRAS: dict[str, str] = {
    "\u093E": "ā",   # ा
    "\u093F": "i",   # ि
    "\u0940": "ī",   # ी
    "\u0941": "u",   # ु
    "\u0942": "ū",   # ू
    "\u0943": "ṛ",   # ृ
    "\u0944": "ṝ",   # ॄ
    "\u0962": "ḷ",   # ॢ
    "\u0963": "ḹ",   # ॣ
    "\u0947": "e",   # े
    "\u0948": "ai",  # ै
    "\u094B": "o",   # ो
    "\u094C": "au",  # ौ
    "\u094D": "",    # ् virama — removes inherent 'a', handled specially
}

# Consonants
DEVA_CONSONANTS: dict[str, str] = {
    "\u0915": "k",   # क
    "\u0916": "kh",  # ख
    "\u0917": "g",   # ग
    "\u0918": "gh",  # घ
    "\u0919": "ṅ",   # ङ
    "\u091A": "c",   # च
    "\u091B": "ch",  # छ
    "\u091C": "j",   # ज
    "\u091D": "jh",  # झ
    "\u091E": "ñ",   # ञ
    "\u091F": "ṭ",   # ट
    "\u0920": "ṭh",  # ठ
    "\u0921": "ḍ",   # ड
    "\u0922": "ḍh",  # ढ
    "\u0923": "ṇ",   # ण
    "\u0924": "t",   # त
    "\u0925": "th",  # थ
    "\u0926": "d",   # द
    "\u0927": "dh",  # ध
    "\u0928": "n",   # न
    "\u092A": "p",   # प
    "\u092B": "ph",  # फ
    "\u092C": "b",   # ब
    "\u092D": "bh",  # भ
    "\u092E": "m",   # म
    "\u092F": "y",   # य
    "\u0930": "r",   # र
    "\u0932": "l",   # ल
    "\u0935": "v",   # व
    "\u0936": "ś",   # श
    "\u0937": "ṣ",   # ष
    "\u0938": "s",   # स
    "\u0939": "h",   # ह
    "\u0933": "ḷ",   # ळ
}

# Special characters
DEVA_SPECIAL: dict[str, str] = {
    "\u0902": "ṃ",   # ं anusvara
    "\u0903": "ḥ",   # ः visarga
    "\u0901": "ṃ",   # ँ chandrabindu (approximate)
    "\u093D": "'",   # ऽ avagraha
    "\u0964": " | ", # । daṇḍa
    "\u0965": " || ", # ॥ double daṇḍa
}

VIRAMA = "\u094D"


def devanagari_to_iast(text: str) -> str:
    """Convert Devanagari Unicode text to IAST transliteration."""
    result = []
    i = 0
    text = unicodedata.normalize("NFC", text)

    while i < len(text):
        char = text[i]

        # Handle consonants
        if char in DEVA_CONSONANTS:
            cons = DEVA_CONSONANTS[char]
            # Look ahead for virama or vowel sign
            if i + 1 < len(text):
                next_char = text[i + 1]
                if next_char == VIRAMA:
                    # Consonant with virama: no inherent vowel
                    result.append(cons)
                    i += 2
                    continue
                elif next_char in DEVA_MATRAS:
                    matra = DEVA_MATRAS[next_char]
                    result.append(cons + matra)
                    i += 2
                    continue
                else:
                    # Inherent 'a' vowel
                    result.append(cons + "a")
                    i += 1
                    continue
            else:
                result.append(cons + "a")
                i += 1
                continue

        # Handle independent vowels
        elif char in DEVA_VOWELS:
            result.append(DEVA_VOWELS[char])
            i += 1
            continue

        # Handle special characters
        elif char in DEVA_SPECIAL:
            result.append(DEVA_SPECIAL[char])
            i += 1
            continue

        # Pass through whitespace, punctuation, digits
        elif char in (" ", "\n", "\t", "\r"):
            result.append(char)
            i += 1
            continue
        else:
            result.append(char)
            i += 1
            continue

    return "".join(result)


# ─────────────────────────────────────────────────────────────────────────────
# ITRANS → IAST mapping
# ─────────────────────────────────────────────────────────────────────────────

# Ordered from longest to shortest for greedy matching
ITRANS_MAP: list[tuple[str, str]] = [
    # Vowels (multi-char first)
    ("aa", "ā"), ("ii", "ī"), ("uu", "ū"), ("ai", "ai"), ("au", "au"),
    ("RRi", "ṛ"), ("RRI", "ṝ"), ("LLi", "ḷ"), ("LLI", "ḹ"),
    ("A", "ā"), ("I", "ī"), ("U", "ū"),
    ("a", "a"), ("i", "i"), ("u", "u"),
    ("e", "e"), ("o", "o"),
    # Anusvara / Visarga
    (".m", "ṃ"), ("M", "ṃ"), (".h", "ḥ"), ("H", "ḥ"),
    # Consonants — digraphs first
    ("kh", "kh"), ("gh", "gh"), ("ch", "ch"), ("jh", "jh"),
    ("Th", "ṭh"), ("Dh", "ḍh"), ("th", "th"), ("dh", "dh"),
    ("ph", "ph"), ("bh", "bh"),
    # Retroflex
    ("T", "ṭ"), ("D", "ḍ"), ("N", "ṇ"), ("sh", "ś"), ("Sh", "ṣ"), ("S", "ṣ"),
    # Nasals
    ("~n", "ñ"), ("N^", "ṅ"),
    # Regular consonants
    ("k", "k"), ("g", "g"), ("c", "c"), ("j", "j"),
    ("t", "t"), ("d", "d"), ("n", "n"),
    ("p", "p"), ("b", "b"), ("m", "m"),
    ("y", "y"), ("r", "r"), ("l", "l"), ("v", "v"), ("w", "v"),
    ("h", "h"), ("s", "s"),
    # Avagraha
    ("'", "'"),
]


def itrans_to_iast(text: str) -> str:
    """Convert ITRANS-encoded Sanskrit text to IAST."""
    result = []
    i = 0
    text = text.strip()
    while i < len(text):
        matched = False
        for itrans, iast in ITRANS_MAP:
            if text[i:].startswith(itrans):
                result.append(iast)
                i += len(itrans)
                matched = True
                break
        if not matched:
            result.append(text[i])
            i += 1
    return "".join(result)


# ─────────────────────────────────────────────────────────────────────────────
# Script detection
# ─────────────────────────────────────────────────────────────────────────────

DEVANAGARI_RANGE = range(0x0900, 0x097F + 1)

IAST_DIACRITICS = set("āīūṛṝḷḹṃḥśṣṭḍṇñṅ")

ITRANS_MARKERS = {"aa", "ii", "uu", "Th", "Dh", "sh", "Sh", "RRi", ".m", ".h"}


def detect_script(text: str) -> str:
    """Detect the script of input text: 'devanagari', 'iast', or 'itrans'."""
    # Check for Devanagari Unicode characters
    deva_count = sum(1 for ch in text if ord(ch) in DEVANAGARI_RANGE)
    if deva_count > 2:
        return "devanagari"

    # Check for IAST diacritics
    iast_count = sum(1 for ch in text if ch in IAST_DIACRITICS)
    if iast_count > 0:
        return "iast"

    # Check for ITRANS markers
    for marker in ITRANS_MARKERS:
        if marker in text:
            return "itrans"

    # Default to IAST for plain ASCII Sanskrit-like text
    return "iast"


def to_iast(text: str, script: str | None = None) -> tuple[str, str]:
    """
    Convert any input to IAST.
    Returns (iast_text, detected_script).
    """
    if not script:
        script = detect_script(text)

    if script == "devanagari":
        return devanagari_to_iast(text), script
    elif script == "itrans":
        return itrans_to_iast(text), script
    else:
        # Already IAST — normalize Unicode
        return unicodedata.normalize("NFC", text), script
