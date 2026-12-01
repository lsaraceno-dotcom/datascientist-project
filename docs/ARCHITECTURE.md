# Architecture

## Features, files and functions

| Feature | Implementation |
| --- | --- |
| Official download; local disk reuse; CSV validation | `src/data.py`: `ensure_file`, `load_data` |
| Survey fields and five sponsor questions | `src/catalog.py`: `FIELDS`, `AXES` |
| Cached loading | `app.py`: `cached_data`, decorated with `st.cache_data` |
| Sidebar filters, navigation, session choices | `app.py`: explicitly keyed widgets in `st.session_state` |
| Population intersection | `src/analysis.py`: `population` |
| Single- and multi-answer counts and percentages | `src/analysis.py`: `distribution`, `share`, `selections` |
| Subgroup denominators and minimum sizes | `src/analysis.py`: `compare` |
| Executive message and evidence | `src/ui.py`: `dashboard`, `metric`, `evidence_chart` |
| Five configurable deep dives | `src/ui.py`: `axis_page`; per-axis questions in `src/catalog.py` |
| Chart rendering, captions, aggregate CSV export | `src/ui.py`: `bars`, `population_note`, `axis_page` |
| Coverage and source explanations | `src/ui.py`: `methods_page` |
| Shared exploratory work | `notebooks/01_shared_exploration.ipynb`, `scripts/explore.py` |
| Denominator and interaction checks | `tests/test_analysis.py`, `tests/test_app.py` |

## Data flow

```mermaid
flowchart TD
  A[Official 2026 response CSV and schema] --> B[Atomic download to ignored data folder]
  B --> C[Read selected columns and validate respondent IDs]
  C --> D[Derive professional work experience bands]
  D --> E[st.cache_data: raw selected data and schema]
  F[st.session_state: navigation and filter choices] --> G[Pure population filter]
  E --> G
  G --> H[Pure distributions, shares and comparisons]
  H --> I[Dashboard and five axes]
  H --> J[Aggregate CSV downloads]
  E --> K[Question wording and methodology]
```

## Cache and session boundaries

The original CSV files are persisted locally under `data/` and excluded by `.gitignore`. Downloads use temporary files and atomic replacement so interruption does not create an apparently complete dataset. `load_data` selects only the columns needed by the app, retains source strings and derives experience bands.

`cached_data()` stores the resulting DataFrame and schema in Streamlit's data cache. These are shared, read-only inputs from the UI's perspective. The cache is not keyed by filters: filter changes recompute cheap aggregate analysis from the cached frame. To replace the source, remove the local CSVs and clear Streamlit's cache/restart the app. No automatic source update is claimed.

Session state contains widget values only: page, geography, professional/industry switches, roles, experience and company sizes, plus each axis's question, chart limit, selected answer, grouping variable and minimum group count. It stores no respondent records and no credentials. Widget state for a page may be discarded by Streamlit when that page is no longer rendered; global filters remain rendered and persist across navigation.

`src/analysis.py`, `src/data.py` and `src/catalog.py` do not import Streamlit. The shared `axis_page` renderer prevents five copies of denominator and export logic. Each axis is distinct through its sponsor question, interpretation and available survey fields.

## Error and empty-state handling

Loading failures show an actionable error. Missing or duplicate respondent IDs fail validation. An empty cohort offers filter reset; an unanswered question shows no percentage. Subgroups below the selected minimum are omitted with an explanation. Fewer than 30 answers triggers a caution; uncertainty is not quantified through misleading representative-population intervals.
