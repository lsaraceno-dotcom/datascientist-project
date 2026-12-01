# Reading the Streamlit code

Open [app.py](../app.py) first. It is the file Streamlit executes. The best way to get familiar with the code is to follow one input, such as the IT services checkbox, and one output, such as the 60.0% adoption card.

## 1. `app.py` opens the app and connects the pieces

```python
@st.cache_data(show_spinner="Loading the 2026 survey. First download may take a few minutes.")
def cached_data():
    return load_data()
```

The line starting with `@` is a decorator. It tells Streamlit to cache the two pandas tables returned by `load_data()`. The next call can reuse them. When you change a widget, Streamlit runs the script again from the top, so caching saves it from parsing the CSVs on each click. If loading fails, the `except` block displays the error and `st.stop()` exits that run.

```python
services = st.checkbox("IT services industry only", key="services")
```

`services` is a Boolean. Streamlit gives it `True` when checked and `False` when unchecked. The widget key identifies the value in session state. The reset button deletes the sidebar filter keys and calls `st.rerun()` so the widgets return to their defaults.

```python
cohort = population(raw, geography, professional, services, roles, experience, organizations)
```

Here `raw` is the loaded responses and `cohort` is a filtered DataFrame. Think of a DataFrame as a table with named columns. Each row here is one respondent. The code below this call uses the selected page to choose between `dashboard()`, `methods_page()` and `axis_page()`. When the cohort is empty, the app shows a message before calling any of these.

## 2. `src/data.py` prepares the two tables

```python
schema = pd.read_csv(ensure_file("survey_results_schema.csv")).fillna("")
frame = pd.read_csv(ensure_file("survey_results_public.csv"), usecols=FIELDS, dtype="string")
```

- `ensure_file()` returns a local path. It checks for a usable copy under `data/`, downloads to a temporary file if needed, and moves the file into place when the download finishes.
- `pd.read_csv()` turns the file into a DataFrame. `usecols=FIELDS` reads the response columns the app needs. The schema is a separate table with question wording and details about how each field was stored.
- `load_data()` checks `ResponseId` for blanks and duplicates. Next, `pd.to_numeric()` parses `WorkExp`, and `pd.cut()` puts those numbers into experience ranges. The new `Experience` column gives the sidebar and comparison chart values such as “3–5 years”.

The local CSVs and the Streamlit cache serve different purposes. The files are reused across app launches. The cache keeps the loaded tables ready across widget changes.

## 3. `src/analysis.py` filters rows and calculates percentages

### `population()` builds a filter

```python
mask = pd.Series(True, index=frame.index)
if geography != "All countries":
    mask &= frame.Country.eq(geography).fillna(False)
if professional:
    mask &= frame.CodeMain.eq(PRO_CODER).fillna(False)
if services:
    mask &= frame.Industry.eq(IT_SERVICES).fillna(False)
```

A Boolean mask is one `True` or `False` per row. It starts with every row included. `.eq()` compares each value with the requested answer. `&=` keeps rows where both the previous mask and the new condition are true. For example, checking IT services adds an industry condition to any country and coding conditions already applied. For a multiselect such as role, `.isin(selected)` checks whether a row matches any of the chosen roles. At the end, `frame.loc[mask].copy()` returns the rows still marked true.

### `share()` calculates one percentage

```python
def share(frame, field, choices, multi=False):
    valid = frame.loc[answered(frame[field]), field]
    count = int(valid.map(lambda v: bool(selections(v) & set(choices))).sum()) if multi else int(valid.isin(choices).sum())
    return count, len(valid), (100 * count / len(valid) if len(valid) else None)
```

Read this in three steps:

1. `frame[field]` selects one column. `answered()` marks its nonblank entries. `valid` keeps those answers, so `len(valid)` is the denominator.
2. With one answer per person, `.isin(choices)` marks the matching rows. With multiple answers, `selections(v)` splits the stored string on semicolons and makes a set. The `&` finds options that appear in both sets. `bool(...)` is true if there is at least one match. Summing those booleans counts each matching respondent once.
3. The function returns three values in order: number who matched, number who answered, and percentage. When nobody answered, it returns `None` for the percentage. The dashboard displays “No data” in that case.

For the coding-assistant card, `field` is `"AISelect"`, `choices` contains the exact coding-assistant answer, and `multi` is true. In the default view, the return values are `(306, 510, 60.0)`. The 628 displayed in the sidebar comes from `len(cohort)`, before `answered()` removes blanks.

### `distribution()` and `compare()` build tables

`distribution()` calculates the share for every answer to a field. In the multi-answer case, `.explode()` gives each selected option its own row for counting. `.value_counts()` counts the occurrences of each option. The denominator comes from **before** `.explode()`, when there is still one row per respondent. This is why the percentages can add up to more than 100%.

`compare()` answers a different question: how common is **one selected answer** in each group? It uses `frame.groupby(group, ...)` to split the cohort by a column such as `Experience` and calls `share()` on each subset. Each group has its own denominator. The function adds a group to the results only when its answer count reaches the selected minimum.

## 4. `src/catalog.py` and `src/ui.py` turn those tables into pages

`AXES` in [catalog.py](../src/catalog.py) is a dictionary with one entry per analysis page. Each entry has a heading, a short description and a `fields` dictionary. The keys in `fields` are actual CSV column names and the values are the labels displayed in the dropdown.

```python
FIELDS = list(dict.fromkeys(FILTER_COLUMNS + [f for axis in AXES.values() for f in axis["fields"]]))
```

The list comprehension collects the field names from all five pages. Adding `FILTER_COLUMNS` also includes columns like `Country` and `ResponseId` that the app needs for filtering or validation. `dict.fromkeys()` removes duplicate names while keeping their order. `load_data()` uses the result.

In [ui.py](../src/ui.py), `dashboard()` defines which choices count for each card. `metric()` calls `share()` and sends the percentage and counts to Streamlit. The five analysis pages reuse `axis_page()`, with a different `AXES` entry passed in each time.

```python
row, multi = metadata(schema, field)
table, n = distribution(frame, field, multi)
```

The dropdown selects a field. `metadata()` looks it up in the schema to get the original wording and check whether it stores selections separated by semicolons. `distribution()` returns an answer table plus the number who answered. `bars()` uses Plotly to draw a horizontal chart from the first entries of that table. The chart limit is applied inside `bars()`, so the downloadable table still has the remaining entries. The export adds the year, population and field name before converting the table to CSV.

## Check that you can follow it yourself

Start the app and switch on IT services only. Find the checkbox in `app.py`, the `if services:` block in `population()`, and the point where `dashboard()` receives the smaller cohort. Then switch to **Trust & verification**, pick **Checks before using AI-generated answers**, and follow the field from the dropdown through `metadata()`, `distribution()` and `bars()`.

For a small code change, try changing `CHART_LIMIT` in `src/ui.py` from 12 to 8. Open **Tools & procurement** and pick the question about assistants used in the past year. You should see fewer bars and the same full table. Restore 12 after practising.

The [analysis tests](../tests/test_analysis.py) use small tables to check the counts. One test gives the same respondent “A;A;B” and checks that A counts once for that person. The [app tests](../tests/test_app.py) use Streamlit's test runner to click through the pages and check the filters and reset. The [exploration notebook](../notebooks/01_shared_exploration.ipynb) imports the same calculations, so you can also see their outputs without opening the app.
