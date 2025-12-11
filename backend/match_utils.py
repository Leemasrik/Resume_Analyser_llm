import re
from difflib import SequenceMatcher

SYNONYMS = {
    "reactjs": "react",
    "node js": "node",
    "amazon web services": "aws",
    "cloud computing": "cloud",
    "aws": "cloud" # Example mapping for user context
}

def normalize(text):
    text = re.sub(r'[^a-z0-9 ]', ' ', text.lower()).strip()
    return SYNONYMS.get(text, text)

def fuzzy_ratio(a, b):
    return int(SequenceMatcher(None, a, b).ratio() * 100)

def compute_skill_match(resume_skills, jd_skills):
    resume_norm = [normalize(s) for s in resume_skills]
    jd_norm = [normalize(s) for s in jd_skills]

    matched = []
    missing = []
    scores = []

    for j in jd_norm:
        best = 0
        best_skill = None
        for r in resume_norm:
            score = fuzzy_ratio(j, r)
            if score > best:
                best = score
                best_skill = r
        scores.append(best)

        if best >= 65:
            matched.append((j, best_skill, best))

        else:
            missing.append((j, best))


    percent = int(sum(scores) / (len(scores) if scores else 1))

    return {
        "match_percentage": percent,
        "matched": matched,
        "missing": missing
    }
