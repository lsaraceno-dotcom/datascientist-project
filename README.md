# AI coding assistants in French IT services

A Streamlit app based on the 2026 Stack Overflow Developer Survey. The project asks how HexaDev Services, a fictional French IT services company, could introduce coding assistants. The dashboard proposes a pilot with time for training and review.

The five analysis pages cover adoption, tools and procurement, development tasks, trust and verification, and learning. The default view includes 628 respondents living in France who say writing code is a primary part of their job. The IT services filter narrows that to 90. Each chart gives the number who answered its question.

Under **Learning & enablement**, turn on **Compare AI learning with 2025** to see how respondents living in France answered in both years. The app downloads the 2025 file when you first turn on the comparison, about 141 MB.

Solo project by Lorenzo Saraceno, with AI coding assistance (ChatGPT Codex).

## Run locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run these commands from a terminal:

```powershell
git clone https://github.com/lsaraceno-dotcom/datascientist-project.git
cd datascientist-project
uv run --locked streamlit run app.py
```

The same commands work on Windows, macOS and Linux. uv uses Python 3.13 as the project default and creates `.venv` from `uv.lock`. Streamlit prints the address to open, usually http://localhost:8501. The app downloads about 123 MB of survey data on first load and reuses the files from the local `data/` folder, which Git ignores.

## Project notes

| File | What's in it |
| --- | --- |
| [Architecture](docs/ARCHITECTURE.md) | How data gets from the CSV to the screen |
| [Methodology](docs/METHODOLOGY.md) | Filters, denominators and survey limitations |
| [Findings](docs/FINDINGS.md) | Dashboard numbers and what they suggest for the pilot |
| [Exploration notebook](notebooks/01_shared_exploration.ipynb) | How the main counts were checked |
| [Demo notes](docs/DEFENCE.md) | A five-minute walkthrough |

To run the checks from the project folder:

```powershell
uv run --locked python -m src.data
uv run --locked python -m pytest -q
```

For the notebook, select the project's `.venv` as the Python kernel. uv installs the kernel and test dependencies with the project's development group.

Data sources: [2026 results](https://survey.stackoverflow.co/2026), [public responses and schema](https://github.com/StackExchange/Survey/tree/main/packages/archive/2026), [questionnaire](https://github.com/StackExchange/Survey/tree/releases/2026/questions), and [data licence](https://github.com/StackExchange/Survey/blob/main/packages/archive/README.md#licence).
