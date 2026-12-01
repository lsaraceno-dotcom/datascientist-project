"""Answer mapping for the two editions of the AI learning question."""

import pandas as pd

from src.analysis import answered

LEARNING_FIELDS = {
    2025: ("LearnCodeAI", {
        "Yes, I learned how to use AI-enabled tools required for my job or to benefit my career": True,
        "Yes, I learned how to use AI-enabled tools for my personal curiosity and/or hobbies": True,
        "No, I learned something that was not related to AI or AI enablement as required for my job or to benefit my career": False,
        "No, I learned something that was not related to AI or AI enablement for my personal curiosity and/or hobbies": False,
        "No, I didn't spend time learning in the past year": False,
    }),
    2026: ("LearnAI", {
        "Yes, both on my own and at work": True,
        "Yes, on my own": True,
        "Yes, at work": True,
        "No": False,
    }),
}


def compare_learning_in_france(earlier, latest):
    rows = []
    for year, frame in [(2025, earlier), (2026, latest)]:
        field, choices = LEARNING_FIELDS[year]
        france = frame.loc[frame.Country.eq("France").fillna(False), field]
        valid = france.loc[answered(france)]
        unknown = set(valid.unique()) - choices.keys()
        if unknown:
            raise ValueError(f"{year} contains unmapped answers to the AI learning question.")
        count = int(valid.map(choices).sum())
        n = len(valid)
        rows.append({
            "Year": str(year),
            "Selected n": count,
            "Answered N": n,
            "Cohort N": len(france),
            "Missing N": len(france) - n,
            "Percent": 100 * count / n if n else None,
        })
    return pd.DataFrame(rows)
