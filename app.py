"""Streamlit entry point for `uv run --locked streamlit run app.py`."""
from pathlib import Path

import streamlit as st
from src.catalog import AXES
from src.data import load_data
from src.analysis import population
from src.ui import dashboard, axis_page, methods_page

st.set_page_config(page_title="AI Rollout | HexaDev Services", page_icon="📊", layout="wide")
st.html(Path(__file__).parent / "src" / "dashboard.css")

@st.cache_data(show_spinner="Loading the 2026 survey. First download may take a few minutes.")
def cached_data():
    return load_data()

@st.cache_data(show_spinner=False)
def cached_2025_learning():
    from src.data import load_2025_learning

    return load_2025_learning()

try:
    raw, schema = cached_data()
except Exception as error:
    st.error("The official survey could not be loaded. Check your connection and retry. A complete copy in data/ can be used offline.")
    st.exception(error)
    st.stop()

with st.sidebar:
    st.markdown("**HEXADEV SERVICES**")
    st.header("AI rollout")
    page = st.radio("Pages", ["Executive dashboard", *AXES, "Methodology"],
                    format_func=lambda name: name.split(" · ", 1)[-1], key="page")
    st.divider()
    st.subheader("Define your population")
    countries = ["France", "All countries"] + sorted(set(raw.Country.dropna()) - {"France"})
    geography = st.selectbox("Country of residence", countries, key="geography")
    professional = st.checkbox("Coding is a primary part of the job", value=True, key="professional")
    services = st.checkbox("IT services industry only", key="services")
    with st.expander("Role, experience and company size"):
        roles = st.multiselect("Role (empty = all)", sorted(raw.Role.dropna().unique()), key="roles")
        experience = st.multiselect("Professional work experience", ["0–2 years", "3–5 years", "6–10 years", "11–20 years", "21+ years", "Unknown"], key="experience")
        organizations = st.multiselect("Organization size", sorted(raw.OrgSize.dropna().unique()), key="organizations")
    if st.button("Reset filters", key="reset_filters"):
        for name in ["geography", "professional", "services", "roles", "experience", "organizations"]:
            del st.session_state[name]
        st.rerun()

cohort = population(raw, geography, professional, services, roles, experience, organizations)
parts = [geography, "primary-job coders" if professional else "all respondent profiles",
         "IT services industry" if services else "all industries"]
for name, selected in [("roles", roles), ("work experience", experience), ("organization size", organizations)]:
    if selected:
        parts.append(name + ": " + ", ".join(selected))
label = " · ".join(parts)
with st.sidebar:
    st.metric("Selected respondents · 2026", f"{len(cohort):,}")
    st.caption(label)
    st.caption("Voluntary online survey. Results describe respondents, not all developers.")

if cohort.empty:
    st.title("No respondents match these filters")
    st.info("Broaden the population using the sidebar, or reset the filters.")
elif page == "Executive dashboard":
    dashboard(cohort, schema, label)
elif page == "Methodology":
    methods_page(cohort, schema, label)
else:
    axis = AXES[page]
    learning = (raw, cached_2025_learning) if "LearnAI" in axis["fields"] else None
    axis_page(cohort, schema, label, axis, page, learning_sources=learning)

st.divider()
st.caption("Stack Overflow Developer Survey 2026 · Volunteer respondents · Descriptive, unweighted analysis · Fictional sponsor")
