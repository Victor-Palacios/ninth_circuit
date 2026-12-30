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

# v2: v1 plus signals that the opinion arises from immigration proceedings at
# all (BIA/IJ, removal, motions to reopen, immigration statutes/regulations,
# alien registration numbers). v1 missed 156 of 6,263 asylum-classified
# opinions, mostly motions to reopen on "changed country conditions" and short
# orders; anything that looks like an immigration case now goes to the model.
V2_PATTERN = re.compile(
    V1_PATTERN.pattern +
    r"|board of immigration|immigration judge|immigration|(?-i:\bBIA\b|\bIJ\b|\bINS\b|\bDHS\b)"
    r"|homeland security|removal proceeding|order of removal|removal order|removable"
    r"|motion to reopen|deport|credible fear|reasonable fear|country conditions"
    r"|social group|nexus|well-founded fear|fear of (?:harm|return|persecution)"
    r"|1252|1229a|1229b|1003\.2|1208\.|1101\(a\)\(42\)"
    r"|agency nos?\.?\s*:?\s*a\s?-?\d{3}|\bA\s?-?\d{3}-\d{3}-\d{3}\b",
    re.IGNORECASE,
)


# Versions the classifier can run with (KEYWORD_PREFILTER env var). v2 is the
# one in production: on 2026-12-02 it matched 6,262 of 6,263 asylum-classified
# opinions (the one miss was a mislabeled non-asylum case) and would skip 78.7%
# of non-asylum opinions. v1 missed 156 asylum cases, so it is not safe to use.
PREFILTERS = {"v2": V2_PATTERN}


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
