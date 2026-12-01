# Demo notes

**First minute.** Introduce HexaDev and the rollout decision. Put the dashboard on screen and point out that the coding-assistant figure is 306 out of 510. The starting group has 628 people, but fewer answered that question.

**Second minute.** Open Tools & procurement and compare “Used in the past year” with “Wanted in the next 6 months.” Point to the answer count above each chart. Each side ranks its own answers, so use the lists to shortlist tools for an internal trial. A difference in shares cannot show how many people switched tools.

**Third minute.** Open Trust & verification and pick “Checks before using AI-generated answers.” Compare “Inspect tests/security implications” by professional experience. Show where to see each group's answer count and open the full table.

**Fourth minute.** Switch on IT services only. The starting group drops from 628 to 90 before blanks are excluded. Reset the filters and briefly show where the other analyses are.

**Last minute.** Show Methodology and trace a figure back to its CSV field. Close with the pilot idea and what to measure on actual projects: completion time, review effort and defects.

## Points to have ready

- The survey was voluntary. The numbers describe people who answered, including the distinction between all 628 selected respondents and the denominator for each question.
- A respondent can select multiple checks. Read each answer as a share of the question's respondents.
- The tool rankings show which products respondents used or want to try. Measuring usefulness for HexaDev needs a pilot on its own tasks.
- For the bonus, open **Learning & enablement** and turn on **Compare AI learning with 2025**. The figures use all respondents living in France who answered the question. Explain why the two surveys can compare any AI learning but use different categories for learning at work.
- The cache holds the loaded data and schema. Session state holds the filter choices. Changing a filter recalculates the percentages.
- For a live code change, open `src/catalog.py` and show how a survey field is added to an analysis page. Once the field is loaded, the page displays the wording from the schema.
