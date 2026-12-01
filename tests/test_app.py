"""Integration checks against the actual locally downloaded official data."""
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest
from src.catalog import AXES

pytestmark = pytest.mark.skipif(not Path("data/survey_results_public.csv").exists(), reason="Download survey data first")

def test_all_pages_and_question_choices_render():
    app = AppTest.from_file(Path(__file__).resolve().parents[1] / "app.py", default_timeout=60).run()
    assert not app.exception
    assert app.metric[0].value != "No data"
    for page, config in AXES.items():
        app.radio(key="page").set_value(page).run()
        assert not app.exception
        for field in config["fields"]:
            app.selectbox(key=page+"_field").set_value(field).run()
            assert not app.exception, (page, field)
        app.selectbox(key=page+"_group").set_value("Role").run()
        assert not app.exception
    app.radio(key="page").set_value("Methodology").run()
    assert not app.exception

def test_filters_empty_population_and_reset():
    app = AppTest.from_file(Path(__file__).resolve().parents[1] / "app.py", default_timeout=60).run()
    app.checkbox(key="services").check().run()
    assert not app.exception
    assert any(m.value == "90" for m in app.metric)
    app.multiselect(key="roles").set_value(["Student"]).run()
    assert not app.exception
    assert app.title[0].value == "No respondents match these filters"
    app.button(key="reset_filters").click().run()
    assert not app.exception
    assert any(m.value == "628" for m in app.metric)

def test_tool_charts_use_separate_answer_counts_and_follow_population():
    app = AppTest.from_file(Path(__file__).resolve().parents[1] / "app.py", default_timeout=60).run()
    tools_page = next(page for page in AXES if "Tools & procurement" in page)
    app.radio(key="page").set_value(tools_page).run()
    for services, expected_counts in [(False, (334, 201)), (True, (54, 32))]:
        app.checkbox(key="services").set_value(services).run()
        assert not app.exception
        assert len(app.get("plotly_chart")) >= 2
        captions = [caption.value for caption in app.caption if "answered N=" in caption.value]
        assert len(captions) == 2
        for caption, expected in zip(captions, expected_counts):
            assert f"answered N={expected} ·" in caption
