# AI Rollout — a decision lab for French IT services

An English-language Streamlit analytics app for the fictional sponsor **HexaDev Services**. It helps a CTO decide how to pilot AI coding assistants: whom to involve, which tools and tasks to evaluate, and what verification and learning support to provide.

**Start with [the architecture](docs/ARCHITECTURE.md)**, then [the analytical methodology](docs/METHODOLOGY.md) and [the five-minute demo](docs/DEFENCE.md).

## Run from a fresh clone

Python 3.11–3.13 recommended; developed with Python 3.13. Internet is required for installation and the first data download (about 123 MB). Data is downloaded automatically from the official Git LFS media endpoint and never committed.

```powershell
git clone https://github.com/lsaraceno-dotcom/datascientist-project.git
cd datascientist-project
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

On macOS/Linux replace `.\.venv\Scripts\python.exe` with `.venv/bin/python`. Open the local URL printed by Streamlit (normally http://localhost:8501). Once files exist in `data/`, subsequent launches work without downloading them again.

## What is included

| View | Sponsor decision |
| --- | --- |
| Executive dashboard | Start a supported pilot with verification and training |
| 1. Adoption | Which groups should enter the pilot? |
| 2. Tools & procurement | Which tools and adoption criteria merit evaluation? |
| 3. Tasks & perceived value | Which development tasks should the pilot test? |
| 4. Trust & verification | What checks should accompany assistant access? |
| 5. Learning & enablement | What training and context support should be provided? |

Every deep dive offers selectable survey questions, shared cohort filters, answer distributions, subgroup comparisons, source wording and downloadable aggregate tables. The sidebar preserves filter choices in session state. Methodology shows coverage by question.

## Validate and explore

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m src.data
.\.venv\Scripts\python.exe -m pytest -q
```

Open `notebooks/01_shared_exploration.ipynb` in a notebook editor using this environment, or run `python scripts/explore.py` for an aggregate summary. Notebook outputs deliberately contain no respondent-level data.

## Scope and limitations

2026 only; 2025 is optional in the assignment and is intentionally omitted. Volunteer online survey respondents are not a representative sample of all developers. Denominators vary by question and are shown. Perceived usefulness is not measured productivity or ROI. The sponsor is fictional; the survey is not an internal workforce study.

This is a **solo implementation by Lorenzo**, with AI coding assistance. The original brief specifies five members; this repository does not claim five contributors. See [the delivery plan](docs/DELIVERY.md) for scope, ownership and the remaining grading-context issue.

## Sources

- [Official 2026 results](https://survey.stackoverflow.co/2026)
- [Public CSV and schema archive](https://github.com/StackExchange/Survey/tree/main/packages/archive/2026)
- [2026 questionnaire](https://github.com/StackExchange/Survey/tree/releases/2026/questions)
- [Archive data licence and attribution](https://github.com/StackExchange/Survey/blob/main/packages/archive/README.md#licence)

Deployment is optional. This is a Python Streamlit app; it can be deployed on a Python-capable host such as Streamlit Community Cloud using `app.py` and `requirements.txt`. No external deployment is included in this repository's local setup.
