"""Climate deal screening memo builder.

Deterministic, standard library only. Synthetic demo data only.
"""

WEIGHTS = {"market": 0.25, "impact": 0.20, "traction": 0.20, "team": 0.15,
           "defensibility": 0.10, "capital_efficiency": 0.10}


def screening_score(deal):
    """Return a weighted score out of 100 from criteria scored 0 to 10."""
    total = 0.0
    for field, weight in WEIGHTS.items():
        value = float(deal[field])
        if value < 0 or value > 10:
            raise ValueError("Criterion out of range: " + field)
        total += value * weight
    return round(total * 10, 2)


def recommendation(deal):
    """Return advance, validate or park from score and evidence count."""
    score = screening_score(deal)
    if score >= 75 and int(deal["evidence_count"]) >= 3:
        return "advance"
    if score >= 55:
        return "validate"
    return "park"


def memo_sections(deal):
    """Build short memo sections for partner discussion."""
    return {
        "thesis": deal["name"] + " serves " + deal["segment"] + " with climate impact focus.",
        "score": screening_score(deal),
        "recommendation": recommendation(deal),
        "risks": list(deal.get("risks", [])),
        "next_steps": list(deal.get("next_steps", [])),
    }


def rank_deals(deals):
    """Rank deals by screening score, highest first."""
    return sorted(deals, key=screening_score, reverse=True)


def demo_deals():
    return [
        {"name": "RetrofitAI", "segment": "building retrofit", "market": 9, "impact": 9, "traction": 7,
         "team": 8, "defensibility": 6, "capital_efficiency": 7, "evidence_count": 5,
         "risks": ["sales cycle length"], "next_steps": ["customer calls", "unit economics review"]},
        {"name": "GridFlex", "segment": "grid flexibility", "market": 8, "impact": 8, "traction": 5,
         "team": 7, "defensibility": 5, "capital_efficiency": 5, "evidence_count": 2,
         "risks": ["regulation timing"], "next_steps": ["pilot evidence check"]},
        {"name": "OffsetLite", "segment": "carbon offsets", "market": 5, "impact": 4, "traction": 3,
         "team": 5, "defensibility": 2, "capital_efficiency": 6, "evidence_count": 1,
         "risks": ["credibility of offsets"], "next_steps": ["park and revisit later"]},
    ]


def main():
    print("Climate deal screening memos")
    for deal in rank_deals(demo_deals()):
        memo = memo_sections(deal)
        print(deal["name"], "score", memo["score"], "recommendation", memo["recommendation"],
              "risks", memo["risks"])


if __name__ == "__main__":
    main()
