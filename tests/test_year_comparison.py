import pandas as pd
import pytest

from src.year_comparison import compare_learning_in_france


def test_learning_comparison_maps_each_year_and_excludes_blanks():
    earlier = pd.DataFrame({
        "Country": ["France", "France", "France", "Germany"],
        "LearnCodeAI": [
            "Yes, I learned how to use AI-enabled tools required for my job or to benefit my career",
            "No, I didn't spend time learning in the past year",
            None,
            "Yes, I learned how to use AI-enabled tools for my personal curiosity and/or hobbies",
        ],
    })
    latest = pd.DataFrame({
        "Country": ["France"] * 4,
        "LearnAI": ["Yes, on my own", "Yes, both on my own and at work", "Yes, at work", ""],
    })
    result = compare_learning_in_france(earlier, latest).set_index("Year")
    assert result.loc["2025", ["Selected n", "Answered N", "Cohort N", "Missing N", "Percent"]].tolist() == [1, 2, 3, 1, 50.0]
    assert result.loc["2026", ["Selected n", "Answered N", "Cohort N", "Missing N", "Percent"]].tolist() == [3, 3, 4, 1, 100.0]


def test_unknown_answer_requires_an_explicit_mapping():
    earlier = pd.DataFrame({"Country": ["France"], "LearnCodeAI": ["New answer"]})
    latest = pd.DataFrame({"Country": ["France"], "LearnAI": ["No"]})
    with pytest.raises(ValueError, match="2025 contains unmapped answers"):
        compare_learning_in_france(earlier, latest)
