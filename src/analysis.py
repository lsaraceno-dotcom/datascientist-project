"""Pure pandas analysis; respondent denominators are explicit."""
import pandas as pd
from src.catalog import PRO_CODER, IT_SERVICES

def answered(series):
    return series.notna() & series.fillna("").str.strip().ne("")

def selections(value):
    if pd.isna(value):
        return set()
    return {item.strip() for item in str(value).split(";") if item.strip()}

def population(frame, geography="France", professional=True, services=False,
               roles=(), experience=(), organizations=()):
    mask = pd.Series(True, index=frame.index)
    if geography != "All countries":
        mask &= frame.Country.eq(geography).fillna(False)
    if professional:
        mask &= frame.CodeMain.eq(PRO_CODER).fillna(False)
    if services:
        mask &= frame.Industry.eq(IT_SERVICES).fillna(False)
    for column, selected in [("Role", roles), ("Experience", experience), ("OrgSize", organizations)]:
        if selected:
            mask &= frame[column].isin(selected)
    return frame.loc[mask].copy()

def distribution(frame, field, multi=False):
    valid = frame.loc[answered(frame[field]), field]
    n = len(valid)
    if multi:
        counts = valid.map(lambda v: sorted(selections(v))).explode().dropna().value_counts()
    else:
        counts = valid.value_counts()
    result = counts.rename_axis("Answer").reset_index(name="Respondents")
    result["Percent"] = result.Respondents / n * 100 if n else 0.0
    result["Answered N"] = n
    result["Cohort N"] = len(frame)
    result["Missing N"] = len(frame) - n
    return result, n

def share(frame, field, choices, multi=False):
    valid = frame.loc[answered(frame[field]), field]
    count = int(valid.map(lambda v: bool(selections(v) & set(choices))).sum()) if multi else int(valid.isin(choices).sum())
    return count, len(valid), (100 * count / len(valid) if len(valid) else None)

def compare(frame, field, choice, group, multi=False, minimum=10):
    rows = []
    for label, subset in frame.groupby(group, dropna=False, observed=True):
        count, n, percent = share(subset, field, [choice], multi)
        if n >= minimum:
            rows.append({"Group": "Unknown" if pd.isna(label) else str(label), "Percent": percent,
                         "Selected n": count, "Answered N": n, "Cohort N": len(subset),
                         "Missing N": len(subset)-n})
    return pd.DataFrame(rows, columns=["Group", "Percent", "Selected n", "Answered N", "Cohort N", "Missing N"])

def contradictory_ai_count(frame):
    def conflict(value):
        options = selections(value)
        return len(options) > 1 and any("use AI tools" in x and x.startswith("I don") for x in options)
    return int(frame.AISelect.map(conflict).sum())
