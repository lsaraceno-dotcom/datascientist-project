"""Streamlit presentation only. Calculations live in analysis.py."""
import html
import textwrap
import pandas as pd
import plotly.express as px
import streamlit as st
from src.analysis import distribution, compare, share, contradictory_ai_count
from src.catalog import AXES, YEAR, CODING_AI
from src.year_comparison import compare_learning_in_france

CHART_LIMIT = 12
TOOL_USAGE_TITLES = {
    "AICodeAgentHaveWorkedWith": "Used in the past year",
    "AICodeAgentWantToUseNext6Months": "Wanted in the next 6 months",
}
GROUP_LABELS = {
    "Experience": "Professional experience",
    "Role": "Role",
    "OrgSize": "Organization size",
    "Employment": "Employment status",
    "Country": "Country of residence",
}

def metadata(schema, field):
    row = schema.loc[schema.column.eq(field)].iloc[0]
    return row, "semicolon-separated" in row.transformation

def population_note(label, total, answered_n):
    st.caption(f"{YEAR} · {label} · cohort N={total:,} · answered N={answered_n:,} · missing/skipped N={total-answered_n:,}")
    if 0 < answered_n < 30:
        st.warning("Fewer than 30 answers: treat this view as exploratory. The threshold is a display caution, not a statistical guarantee.")

def bars(table, category="Answer", limit=CHART_LIMIT, key=None, label_width=48):
    plot = table.head(limit).copy()
    plot["Label"] = plot[category].map(
        lambda value: "<br>".join(html.escape(line) for line in textwrap.wrap(str(value), label_width))
    )
    hover = [c for c in ["Respondents", "Selected n", "Answered N", "Cohort N", "Missing N"] if c in plot]
    figure = px.bar(plot, x="Percent", y="Label", orientation="h", text="Percent",
                    hover_data=hover, color_discrete_sequence=["#007A70"])
    figure.update_traces(texttemplate="%{x:.1f}%", textposition="outside", cliponaxis=False)
    figure.update_layout(yaxis={"autorange": "reversed", "title": None, "automargin": True},
                         xaxis={"title": "Share of respondents who answered", "range": [0, 110],
                                "dtick": 25, "ticksuffix": "%"},
                         height=max(300, len(plot) * 55 + 90), margin={"l": 0, "r": 35, "t": 35, "b": 20},
                         font={"size": 14}, plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(figure, width="stretch", key=key)

def evidence_chart(frame, schema, field, title, label, top=10, key=None):
    _, multi = metadata(schema, field)
    table, n = distribution(frame, field, multi)
    st.subheader(title)
    population_note(label, len(frame), n)
    if not n:
        st.info("No answers for this question in the selected population.")
        return
    bars(table, limit=top, key=key, label_width=30)
    if multi:
        st.caption("Multiple selections allowed. Each option counts a respondent once; percentages can sum to more than 100%.")
    if len(table) > top:
        st.caption(f"Showing {top} of {len(table)} answer options.")

def tool_usage_charts(frame, schema, label):
    for column, (field, title) in zip(st.columns(2), TOOL_USAGE_TITLES.items()):
        with column:
            evidence_chart(frame, schema, field, title, label, top=6, key=f"tools_{field}")
    st.caption("Each chart ranks its own answers and uses its own answer count. A difference between shares cannot tell you how many people switched tools.")

def metric(frame, field, choices, title, label, multi=False):
    count, n, percent = share(frame, field, choices, multi)
    st.metric(title, "No data" if percent is None else f"{percent:.1f}%")
    st.caption(f"{count:,} of {n:,} respondents who answered")
    st.caption(f"{YEAR} · {label} · cohort N={len(frame):,} · missing/skipped N={len(frame)-n:,}")
    if 0 < n < 30:
        st.warning("Fewer than 30 answers. Treat this estimate as exploratory.")

def open_axis(page):
    st.session_state["page"] = page

def dashboard(frame, schema, label):
    with st.container(key="dashboard_hero"):
        st.caption("HEXADEV SERVICES  /  STACK OVERFLOW SURVEY 2026")
        st.title("A pilot for AI coding assistants")
        st.markdown("Start with familiar code changes and test writing. Give developers time to learn the tools and require human review before merging.")
        st.caption("A recommendation for the CTO of a fictional French IT services company.")

    st.header("The case for a pilot")
    st.caption(f"2026 · {label} · {len(frame):,} respondents in the selected population")
    cols = st.columns(3)
    with cols[0], st.container(key="kpi_adoption", border=True):
        metric(frame, "AISelect", [CODING_AI], "Use coding assistants", label, multi=True)
    with cols[1], st.container(key="kpi_trust", border=True):
        metric(frame, "AITrust", ["I trust it when I can easily verify the output", "I trust it for low-risk work tasks only", "I trust it for many tasks, but not important work decisions"], "Report conditional trust", label)
    with cols[2], st.container(key="kpi_learning", border=True):
        metric(frame, "LearnAI", ["Yes, at work", "Yes, both on my own and at work"], "Learned AI at work", label)
    with st.expander("What counts as conditional trust?"):
        st.write("The card combines respondents who trust AI for easily verified output, for low-risk work only, or for many tasks except important work decisions.")

    st.header("Where to start")
    left, right = st.columns(2)
    tools_page = next(page for page in AXES if "AICodeAgentHaveWorkedWith" in AXES[page]["fields"])
    trust_page = next(page for page in AXES if "AIWorkNext" in AXES[page]["fields"])
    with left, st.container(key="pilot_tasks", border=True):
        evidence_chart(frame, schema, "AIWorkCurrentlyUse", "Tasks people use AI for", label, 6)
        st.button("Compare coding assistants", key="dashboard_tools", on_click=open_axis, args=(tools_page,))
    with right, st.container(key="pilot_checks", border=True):
        evidence_chart(frame, schema, "AIWorkNext", "Checks people make before using AI output", label, 6)
        st.button("Explore trust and verification", key="dashboard_trust", on_click=open_axis, args=(trust_page,))
    st.subheader("What to measure in the pilot")
    st.write("Track completion time, review effort and defects on the same types of tasks before and during the trial. Ask developers which checks take extra time and where they need training.")
    conflicts = contradictory_ai_count(frame)
    if conflicts:
        st.caption(f"Data quality: {conflicts} cohort respondent(s) selected both non-use and an AI-use category. Original selections are retained; coding-assistant use counts explicit selections.")

def learning_comparison(latest, load_earlier):
    if not st.toggle("Compare AI learning with 2025", key="show_learning_comparison"):
        return
    with st.container(border=True):
        st.subheader("Who spent time learning AI in the past year?")
        st.caption("Population for both years: volunteer respondents living in France, across all roles and industries. This chart has a fixed population. The other charts use the sidebar filters.")
        try:
            with st.spinner("Loading the 2025 survey. The first download is about 141 MB."):
                comparison = compare_learning_in_france(load_earlier(), latest)
        except (OSError, ValueError):
            st.error("The 2025 comparison could not be loaded. Turn the comparison off and back on to retry. You can still explore the 2026 results below.")
            return
        for _, row in comparison.iterrows():
            st.caption(f"{row['Year']} · France · population N={row['Cohort N']:,} · answered N={row['Answered N']:,} · yes n={row['Selected n']:,} · missing N={row['Missing N']:,}")
        if comparison.Percent.notna().any():
            bars(comparison.dropna(subset=["Percent"]), category="Year", key="learning_by_year")
        else:
            st.info("There are no recorded answers for the comparison.")
        st.caption("Both years include personal and work-related learning. The 2025 career category is broader than learning at work, and the surveys sampled different volunteers.")

def axis_page(frame, schema, label, axis, key, *, learning_sources=None):
    st.title(axis["question"])
    st.write(axis["decision"])
    if learning_sources is not None:
        learning_comparison(*learning_sources)
    field = st.selectbox("Question to explore", list(axis["fields"]),
                         format_func=lambda f: axis["fields"][f], key=key+"_field")
    row, multi = metadata(schema, field)
    with st.expander("Question wording and denominator"):
        st.write(html.unescape(row.question))
        if row["sub"]:
            st.write("Sub-question: " + html.unescape(row["sub"]))
        st.code(field, language=None)
        st.write("Denominator: respondents in the selected cohort with a non-empty answer to this specific column. Missing/skipped answers are excluded, not treated as 'No'.")
        if multi and row["sub"]:
            st.write("The answer base includes respondents who selected at least one option in this part of the question.")
    table, n = distribution(frame, field, multi)
    show_tool_pair = field in TOOL_USAGE_TITLES
    if show_tool_pair:
        tool_usage_charts(frame, schema, label)
    else:
        population_note(label, len(frame), n)
    if not n:
        st.info("No answers remain for the selected question. Broaden the sidebar filters or choose another question.")
        return
    if not show_tool_pair:
        bars(table)
        if multi:
            st.caption("Respondents could select multiple options. Shares can add up to more than 100%.")
        if len(table) > CHART_LIMIT:
            st.caption(f"Showing the {CHART_LIMIT} most selected of {len(table)} answers. See the table below for all answers.")
    st.subheader("Compare groups")
    a, b = st.columns([2, 1])
    with a:
        choice = st.selectbox("Answer to compare", table.Answer.tolist(), key=key+"_answer")
    with b:
        group = st.selectbox("Group by", list(GROUP_LABELS), format_func=GROUP_LABELS.__getitem__, key=key+"_group")
    with st.expander("Comparison settings"):
        minimum = st.number_input("Minimum answers per group", min_value=1, max_value=1000, value=10,
                                  key=key+"_minimum", help="Groups with fewer answers are hidden from the comparison.")
    comparison = compare(frame, field, choice, group, multi, minimum)
    if comparison.empty:
        st.info("No groups meet the minimum answer count. Broaden the population or lower the threshold.")
    else:
        comparison = comparison.sort_values("Percent", ascending=False)
        st.caption(f"{YEAR} · {label} · {choice}")
        bars(comparison, category="Group")
        st.caption(f"Groups need at least {minimum} answers. Hover over a bar or open the table to see each group's count.")
        if len(comparison) > CHART_LIMIT:
            st.caption(f"Showing the {CHART_LIMIT} highest shares across {len(comparison)} eligible groups.")
        if comparison["Answered N"].lt(30).any():
            st.caption("Some groups have fewer than 30 answers. Differences are descriptive, not evidence of statistically reliable or causal effects.")
    with st.expander("Full tables and CSV downloads"):
        st.dataframe(table, hide_index=True, width="stretch")
        if not comparison.empty:
            st.dataframe(comparison, hide_index=True, width="stretch")
        for suffix, result in [("distribution", table), ("comparison", comparison)]:
            export = result.assign(Year=YEAR, Population=label, Question=field)
            if suffix == "comparison":
                export = export.assign(Selected_answer=choice, Grouped_by=group)
            st.download_button("Download " + suffix + " CSV", export.to_csv(index=False).encode("utf-8-sig"),
                               file_name=f"2026_{field}_{suffix}.csv", mime="text/csv", key=key+suffix)

def methods_page(frame, schema, label):
    st.title("Know exactly who each number describes")
    st.write(f"2026 · {label} · selected cohort N={len(frame):,}.")
    st.markdown("""
- **Source:** Stack Overflow Developer Survey 2026 public responses and question schema.
- **Default population:** respondents living in France who say creating code is a primary part of their job. This is not a nationality filter or a sample of the sponsor's staff.
- **Optional industry focus:** the exact 'IT services, consulting, systems integration, or managed services' answer. Other filters intersect with this selection.
- **Denominators:** each question uses its own non-empty answer base. Blank answers may reflect routing or non-response; they never become 'No'. 'Not sure' and 'Not applicable' remain explicit answers.
- **Multiple selections:** split on semicolons and count each option once per respondent. Percentages can sum above 100%. Matrix-derived columns describe respondents with a selection in that column.
- **Experience:** total professional work experience, not coding tenure. Non-numeric or missing values enter 'Unknown'.
- **Small groups:** warnings below 30 answers and a configurable comparison threshold. Neither removes selection bias nor establishes statistical significance.
- **Data quality:** source labels are preserved, including encoding artifacts and contradictory multi-selections. Explicit selections are counted; inconsistencies are not silently corrected.
- **Limits:** respondents volunteered for an online survey. These unweighted results describe respondents, never all developers. Associations do not prove causation, productivity gains or ROI.
- **Year comparison:** Learning & enablement includes an optional 2025–2026 comparison of any AI learning among respondents living in France. The other figures use 2026 data.
""")
    st.link_button("Official results", "https://survey.stackoverflow.co/2026")
    st.link_button("Survey archive and questionnaire", "https://github.com/StackExchange/Survey/tree/main/packages/archive/2026")
    coverage = pd.DataFrame({"Question": [c for c in frame.columns if c in schema.column.values]})
    coverage["Answered N"] = coverage.Question.map(lambda c: int(frame[c].notna().sum()))
    coverage["Cohort N"] = len(frame)
    coverage["Missing N"] = len(frame) - coverage["Answered N"]
    st.subheader("Question coverage in the selected cohort")
    st.dataframe(coverage, hide_index=True, width="stretch")
