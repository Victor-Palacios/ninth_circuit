"""Free keyword pre-filter for asylum classification.

Idea: an opinion that never mentions any asylum-related term can be marked
"not asylum-related" without spending an LLM call. Anything that matches goes
to the model as before. This is only safe if the filter has 100% recall on
opinions the model classified as asylum-related; experiments/keyword_prefilter_eval.py
measures that.

Variants are kept side by side so the evaluation can compare them.
"""

import re

# v1: the plain keyword list, matched against raw PDF text.
V1_PATTERN = re.compile(
    r"asylum|withholding|torture|persecut|refugee|1158|1231\s*\(b\)\s*\(3\)"
    r"|(?-i:\bCAT\b)",
    re.IGNORECASE,
)


def normalize(text: str) -> str:
    """Undo PDF line-break artifacts so words split across lines still match.

    Joins hyphenated line breaks ("persecu-\\ntion" -> "persecution") and
    collapses all whitespace to single spaces.
    """
    text = re.sub(r"(\w)[-\u00ad]\s*\n\s*(\w)", r"\1\2", text)
    return re.sub(r"\s+", " ", text)


def matched_keywords(text: str, pattern: re.Pattern = V1_PATTERN) -> set[str]:
    return {m.group(0).lower() for m in pattern.finditer(text)}


def has_asylum_keywords(text: str, pattern: re.Pattern = V1_PATTERN,
                        normalize_text: bool = True) -> bool:
    if normalize_text:
        text = normalize(text)
    return pattern.search(text) is not None
