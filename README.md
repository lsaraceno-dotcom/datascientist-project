# AI coding assistants in French IT services

A Streamlit app based on the 2026 Stack Overflow Developer Survey. The project asks how HexaDev Services, a fictional French IT services company, could introduce coding assistants. The dashboard proposes a pilot with time for training and review.

The five analysis pages cover adoption, tools and procurement, development tasks, trust and verification, and learning. The default view includes 628 respondents living in France who say writing code is a primary part of their job. The IT services filter narrows that to 90. Each chart gives the number who answered its question.

Solo project by Lorenzo, with AI coding assistance.

## Run locally

Tested with Python 3.13. On Windows, run:

```powershell
git clone https://github.com/lsaraceno-dotcom/datascientist-project.git
cd datascientist-project
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

On macOS or Linux, use `.venv/bin/python` in the last two commands. Streamlit prints the address to open, usually http://localhost:8501. The first run downloads about 123 MB. The files are reused from the local `data/` folder, which Git ignores.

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
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m src.data
.\.venv\Scripts\python.exe -m pytest -q
```

Data sources: [2026 results](https://survey.stackoverflow.co/2026), [public responses and schema](https://github.com/StackExchange/Survey/tree/main/packages/archive/2026), [questionnaire](https://github.com/StackExchange/Survey/tree/releases/2026/questions), and [data licence](https://github.com/StackExchange/Survey/blob/main/packages/archive/README.md#licence).
