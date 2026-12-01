# How the app is put together

```mermaid
flowchart LR
  A[Official responses and schema] --> B[Download and load data]
  B --> C[Streamlit data cache]
  C --> D[Filter respondents]
  E[Sidebar selections] --> D
  D --> F[Count answers by question or group]
  F --> G[Charts and tables]
  F --> H[Aggregate CSVs]
```

| Where to look | What it does |
| --- | --- |
| `src/data.py` | `ensure_file()` downloads the responses and schema to `data/`. `load_data()` reads the columns the app uses, checks that respondent IDs are unique and groups years of work experience into bands. |
| `src/catalog.py` | `AXES` lists the questions available on each page. `FIELDS` lists the columns to load. |
| `app.py` | `cached_data()` loads the data and schema. The entry point also handles navigation and reads the sidebar filters. |
| `src/analysis.py` | `population()` applies the filters. `distribution()` and `share()` count answers. `compare()` repeats the calculation for each group. This module runs independently of Streamlit. |
| `src/ui.py` | `dashboard()` builds the home page. `axis_page()` renders each analysis page, including its charts and CSV downloads. `methods_page()` shows question coverage. |

`st.cache_data` holds the loaded responses and schema. The app reuses them when a filter changes and recalculates the charts from the filtered rows. The CSVs are also saved locally, so restarting Streamlit usually skips the download.

`cached_2025_learning()` loads and caches the two columns needed for the optional comparison when its toggle is enabled. `src/year_comparison.py` maps each survey's answers to yes or no and returns one aggregate row per year. The view uses a fixed France population.

`st.session_state` holds widget choices. Sidebar filters persist while you switch pages. Controls specific to an analysis page can reset when you leave it.
