import pandas as pd
import pytest
from src.analysis import distribution, share, compare, population, contradictory_ai_count
from src.catalog import PRO_CODER, IT_SERVICES

def test_multiselect_counts_people_not_selections_and_excludes_missing():
    frame = pd.DataFrame({"q": ["A;A;B", "A", None, "", "B"]})
    table, n = distribution(frame, "q", multi=True)
    assert n == 3
    assert table.set_index("Answer").loc["A", "Respondents"] == 2
    assert table.Percent.sum() == pytest.approx(400 / 3)
    assert table["Missing N"].eq(2).all()
    assert share(frame, "q", ["A", "B"], True) == (3, 3, 100)

def test_group_comparison_uses_each_groups_answered_base():
    frame = pd.DataFrame({"q": ["Yes", None, "Yes", "No", "No"], "g": ["A", "A", "B", "B", "B"]})
    result = compare(frame, "q", "Yes", "g", minimum=2)
    assert result.Group.tolist() == ["B"]
    assert result.Percent.iloc[0] == pytest.approx(100 / 3)

def test_empty_answers_do_not_produce_zero_percent_claim():
    frame = pd.DataFrame({"q": pd.Series([None, ""], dtype="string")})
    assert share(frame, "q", ["Yes"]) == (0, 0, None)
    assert distribution(frame, "q")[0].empty

def test_population_filters_intersect_and_keep_unknown_separate():
    frame = pd.DataFrame({"Country": ["France", "France", "Germany"],
                          "CodeMain": [PRO_CODER, "Occasional", PRO_CODER],
                          "Industry": [IT_SERVICES] * 3, "Role": ["Developer"] * 3,
                          "Experience": ["Unknown", "3–5 years", "Unknown"], "OrgSize": ["Small"] * 3})
    assert len(population(frame, services=True, experience=["Unknown"])) == 1
    assert len(population(frame, geography="All countries", professional=False)) == 3
    assert population(frame, roles=["Not present"]).empty

def test_conflicting_non_use_answers_are_detected():
    frame = pd.DataFrame({"AISelect": ["I don't use AI tools;AI coding assistants or coding agents", None, "AI coding assistants or coding agents"]})
    assert contradictory_ai_count(frame) == 1
