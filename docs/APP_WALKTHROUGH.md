# How to explain the app

The project asks how HexaDev Services, a fictional French IT services company, could introduce AI coding assistants. The recommendation is to pilot them on familiar development tasks, give developers time to learn the tools, and review the resulting code. The survey helps pick what to try. The company would measure completion time, review effort and defects during the pilot.

## Follow the 60.0% on the dashboard

1. **Load the survey.** `src/data.py` downloads two official 2026 CSVs to `data/`. The responses file has one row per respondent. The schema gives the wording of each question and explains how the columns are stored. `load_data()` reads the columns the app uses, checks that respondent IDs are unique and groups years of professional experience into bands.
2. **Choose the population.** When the app opens, the sidebar selects France and people who say writing code is a primary part of their job. `population()` in `src/analysis.py` applies both filters. That leaves **628** respondents. Turning on **IT services industry only** adds an industry condition and leaves **90**. Those are population counts before looking at any question.
3. **Find who answered.** The **Use coding assistants** card reads the `AISelect` column. Of the 628 people, **510** answered it and **118** left it blank or skipped it. The 510 is the denominator.
4. **Count the option.** People could select several tools. `selections()` splits each answer into a set of options, and `share()` counts the respondents whose set contains “AI coding assistants or coding agents.” That gives **306** people. Someone who also selected a chatbot still counts once for this card.
5. **Show the result.** `metric()` in `src/ui.py` displays **306 ÷ 510 = 60.0%** with the year, population and counts underneath. The trust card has a base of 388 and the learning card has a base of 628 because they use different questions.

A way to say it aloud: “In the 2026 survey, 306 of the 510 people who answered this question selected coding assistants or coding agents. Those respondents live in France and say coding is a primary part of their job. The survey was voluntary.”

## What each page helps decide

| Page | What to show or explain |
| --- | --- |
| Executive dashboard | The rollout recommendation and the three headline measures. “Conditional trust” combines three survey answers: trust when output is easy to verify, trust for low-risk tasks only, and trust for many tasks except important work decisions. |
| Adoption | See what types of AI respondents already use and compare one answer by role or experience. This can help choose whom to invite to the pilot. |
| Tools & procurement | See which assistants respondents have used or want to use. Use familiarity to inform a shortlist, then test the tools on company tasks. |
| Tasks & perceived value | See which parts of development respondents already use AI for. The denominator for current tasks counts people who selected at least one task in that field. |
| Trust & verification | See what respondents check before using generated output. Compare “Inspect tests/security implications” across experience groups. |
| Learning & enablement | See where people learned about AI and how they learned. Use those answers to think about workshops, examples and mentoring. |

## What happens when you click a filter

Streamlit reruns `app.py` when you change a widget. `st.session_state` keeps the selections for widgets that stay visible, including the sidebar filters. `st.cache_data` reuses the loaded responses and schema between reruns. The app applies the new filters and recalculates the charts and tables. The CSV files are also saved on disk, which lets a later launch reuse them.

The five analysis pages reuse `axis_page()` from `src/ui.py`. The available questions and their labels are in `AXES` in `src/catalog.py`. The UI asks `distribution()` to count answers and `compare()` to run the same calculation within each selected group. For example, when you group by experience, the denominator for each bar is the number who answered **in that experience group**.

**Comparison settings** starts at 10 answers per group. Raising it hides groups with fewer answers and leaves the remaining groups' percentages unchanged. The analysis charts show up to 12 entries. The tables and CSVs contain the full answer distribution and every group that meets the selected minimum.

## What to open during the defence

- **Notebook.** The first code cell loads the data and prints the counts. The next looks up question wording. The third prints one answer table for each analysis page. The last compares verification by experience. It calls the same analysis functions as the app, so you can trace the displayed results.
- **Code.** Open `src/analysis.py` and find `share()`. Point to the line that keeps answered rows, the line that counts matching answers, and the division by the number of answered rows.
- **Live change.** In `src/ui.py`, change `CHART_LIMIT` from `12` to `8`. Save, rerun, and open **Tasks & perceived value** on **Tasks currently supported by AI**. You should see fewer bars, with the same percentages and full table. Restore `12` after practising.

## Questions to practise

- **Why might a chart add up to more than 100%?** A person can select several answers. Each option uses the same denominator of people who answered the field.
- **Why are blank responses excluded?** A blank can mean the respondent skipped the question, did not see it or left that part empty. The app shows how many are missing and calculates the share from recorded answers.
- **Can we say coding assistants save time?** This survey gives self-reported usage and usefulness. To estimate time savings for HexaDev, measure comparable tasks before and during the pilot and check review effort and defects too.
- **Why is there only one comparison across years?** The AI learning question can be grouped into yes or no in both surveys. The bonus compares respondents living in France. The main charts use 2026 because questions about tool use and trust changed.

For the timed demo, see [Demo notes](DEFENCE.md). For exact field definitions, see [Survey methodology](METHODOLOGY.md).
