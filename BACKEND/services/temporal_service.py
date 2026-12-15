import re
from datetime import datetime

CURRENT_YEAR = datetime.now().year


# =====================================================
# YEAR EXTRACTION
# =====================================================
def extract_years(text: str):
    if not text:
        return []
    return list(set(map(int, re.findall(r"(18\d{2}|19\d{2}|20\d{2})", text))))


def extract_year_range(text: str):
    ranges = []
    patterns = [
        r"(18\d{2}|19\d{2}|20\d{2})\s*[-–]\s*(18\d{2}|19\d{2}|20\d{2})",
        r"(18\d{2}|19\d{2}|20\d{2})\s+to\s+(18\d{2}|19\d{2}|20\d{2})",
        r"between\s+(18\d{2}|19\d{2}|20\d{2})\s+and\s+(18\d{2}|19\d{2}|20\d{2})",
    ]

    for p in patterns:
        for a, b in re.findall(p, text.lower()):
            ranges.append((int(a), int(b)))

    return ranges


# =====================================================
# RELATIVE TIME EXPRESSIONS
# =====================================================
def extract_relative_time(text: str):
    text = text.lower()

    if any(w in text for w in ["recent", "latest", "currently", "now", "today"]):
        return "recent"

    if any(w in text for w in ["last year", "previous year"]):
        return CURRENT_YEAR - 1

    if "last decade" in text:
        return (CURRENT_YEAR - 10, CURRENT_YEAR)

    if "past" in text or "earlier" in text or "old" in text:
        return "past"

    if "since" in text:
        years = extract_years(text)
        if years:
            return (years[0], CURRENT_YEAR)

    return None


# =====================================================
# EXTRACT YEARS FROM EVIDENCE OBJECT
# =====================================================
def extract_evidence_years(evidence_item):
    years = set()

    # Text fields
    for field in ["text", "title", "url"]:
        years.update(extract_years(evidence_item.get(field, "")))

    # Metadata year (if injected from GDELT / wiki later)
    meta_year = evidence_item.get("year")
    if isinstance(meta_year, int):
        years.add(meta_year)

    # Published date fallback
    published = evidence_item.get("published")
    if published:
        match = re.search(r"(18\d{2}|19\d{2}|20\d{2})", str(published))
        if match:
            years.add(int(match.group(1)))

    return list(years)


# =====================================================
# MAIN TEMPORAL REASONING ENGINE
# =====================================================
def temporal_reasoning(query: str, evidence: list):
    query_years = extract_years(query)
    query_ranges = extract_year_range(query)
    relative_time = extract_relative_time(query)

    evidence_years = []
    for e in evidence:
        evidence_years.extend(extract_evidence_years(e))

    evidence_years = sorted(set(evidence_years))

    # --------------------------------------------------
    # CASE 1: No temporal constraint at all
    # --------------------------------------------------
    if not query_years and not query_ranges and not relative_time:
        return {
            "query_year": None,
            "evidence_years": evidence_years,
            "match": True,
            "penalty": 0.0,
            "explanation": "No explicit or implicit temporal constraint in query."
        }

    # --------------------------------------------------
    # CASE 2: Relative expressions
    # --------------------------------------------------
    if relative_time == "recent":
        if evidence_years and max(evidence_years) >= CURRENT_YEAR - 1:
            return {
                "query_year": "recent",
                "evidence_years": evidence_years,
                "match": True,
                "penalty": 0.0,
                "explanation": "Evidence is recent enough."
            }

        return {
            "query_year": "recent",
            "evidence_years": evidence_years,
            "match": False,
            "penalty": 0.35,
            "explanation": "Query expects recent information, but evidence appears old."
        }

    if isinstance(relative_time, tuple):
        start, end = relative_time
        if any(start <= y <= end for y in evidence_years):
            return {
                "query_year": f"{start}-{end}",
                "evidence_years": evidence_years,
                "match": True,
                "penalty": 0.0,
                "explanation": "Evidence falls within relative time range."
            }

        return {
            "query_year": f"{start}-{end}",
            "evidence_years": evidence_years,
            "match": False,
            "penalty": 0.25,
            "explanation": "Evidence outside relative time range."
        }

    # --------------------------------------------------
    # CASE 3: Explicit year range
    # --------------------------------------------------
    for start, end in query_ranges:
        if any(start <= y <= end for y in evidence_years):
            return {
                "query_year": f"{start}-{end}",
                "evidence_years": evidence_years,
                "match": True,
                "penalty": 0.0,
                "explanation": "Evidence matches requested year range."
            }

        return {
            "query_year": f"{start}-{end}",
            "evidence_years": evidence_years,
            "match": False,
            "penalty": 0.25,
            "explanation": "Evidence does not fall inside specified year range."
        }

    # --------------------------------------------------
    # CASE 4: Exact or fuzzy year match
    # --------------------------------------------------
    mismatched = []

    for qy in query_years:
        if not evidence_years:
            mismatched.append(qy)
            continue

        # ±1 year tolerance
        if not any(abs(qy - ey) <= 1 for ey in evidence_years):
            mismatched.append(qy)

    if mismatched:
        return {
            "query_year": query_years,
            "evidence_years": evidence_years,
            "match": False,
            "penalty": 0.30,
            "explanation": (
                "Query year does not align with available evidence years. "
                "APIs often return recent or undated sources."
            )
        }

    # --------------------------------------------------
    # CASE 5: Soft match (historical but indirect)
    # --------------------------------------------------
    return {
        "query_year": query_years,
        "evidence_years": evidence_years,
        "match": True,
        "penalty": 0.05,
        "explanation": "Temporal alignment is acceptable with indirect or historical references."
    }
