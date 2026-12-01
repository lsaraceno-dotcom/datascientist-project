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
    app.button[0].click().run()
    assert not app.exception
    assert any(m.value == "628" for m in app.metric)
