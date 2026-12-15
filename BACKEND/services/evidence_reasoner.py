KNOWN_ROLES = {
    "narendra modi": "politician",
    "ms dhoni": "cricketer",
    "virat kohli": "cricketer",
    "droupadi murmu": "president",
}

ROLE_KEYWORDS = {
    "cricketer": ["cricketer", "batsman", "bowler", "ipl", "team india"],
    "politician": ["prime minister", "pm", "president", "government", "bjp"]
}

def role_based_fact_check(claim, evidence):
    claim = claim.lower()

    for person, role in KNOWN_ROLES.items():
        if person in claim:
            for role_name, words in ROLE_KEYWORDS.items():
                if any(w in claim for w in words):
                    if role_name != role:
                        return {
                            "evidence_verdict": "FALSE",
                            "confidence": 0.95,
                            "explanation": f"{person.title()} is a {role}, not a {role_name}.",
                            "evidence_grounded_summary": f"{person.title()} is known as a {role}. Claims calling them a {role_name} are false."
                        }
    return None
