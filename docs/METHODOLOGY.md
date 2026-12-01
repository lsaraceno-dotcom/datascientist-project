# Analytical contract

## Sponsor and decision

HexaDev Services is a fictional French IT services company considering coding-assistant access for its developers. The sponsor is its CTO and engineering enablement team. The app informs the design of a pilot, not a procurement verdict or a promise of financial return.

## Population

Default: `Country == 'France'` and `CodeMain == 'I create code as a primary part of my job'`. Country is residence, not citizenship. The definition does not additionally require employment status and is labelled primary-job coders accordingly. The optional IT-services switch adds the exact `Industry == 'IT services, consulting, systems integration, or managed services'` filter. Role, organization size and experience filters intersect. Empty multiselects mean no restriction.

The downloaded snapshot contains 30,903 responses, including 794 France residents, 628 French primary-job coders and 90 of those in the IT-services category. These are source-audit counts, not fixed app constants.

## Denominators

Each metric and distribution uses respondents in the selected cohort with a non-null, non-empty value in the displayed field. The UI shows cohort N, answered N and missing/skipped N. A numerator is a count of distinct respondents selecting that answer. Original respondent IDs must be unique.

Single-answer categories retain 'Not sure' and 'Not applicable'. Multi-answer strings are split on semicolons and converted to sets within each row. A respondent counts once for each selected option and once in the denominator. The sum of option percentages can exceed 100%.

`AIWorkCurrentlyUse`, `AIWorkExpectMore` and tool-selection columns come from larger matrix questions. A non-empty column means at least one option in that particular matrix category. A blank may mean routing, no selections or non-response. We do not infer 'No' and do not claim these percentages describe all people who saw the parent matrix. Rankings in different matrix columns may have different answer bases; they are not paired changes or conversion rates.

Subgroup comparisons repeat the same calculation within each group. Missing group labels are shown as Unknown. A user-configurable minimum applies to answered N. Differences are descriptive, unweighted and not causal. Chart option limits affect display only; downloads include all eligible rows.

## Dashboard definitions

| Indicator | Numerator | Denominator |
| --- | --- | --- |
| Use coding assistants | `AISelect` explicitly includes `AI coding assistants or coding agents` | Non-empty `AISelect` |
| Report conditional trust | `AITrust` is easily verifiable output, low-risk tasks only, or many tasks except important work decisions | Non-empty `AITrust` |
| Learned AI at work | `LearnAI` is at work, or both on my own and at work | Non-empty `LearnAI` |

The three percentages have different bases. Conditional trust is an explicitly defined analytical grouping, not a source category. Learning AI at work does not mean formal employer-funded training.

## Data quality and interpretation

The source contains some encoding artifacts and contradictory multi-selections (both non-use and use). Preserve source labels and count explicit options rather than silently correcting responses. The dashboard reports contradictory AISelect responses for the active cohort. Source files are reused locally; record a checksum when reproducing findings with `scripts/explore.py`.

`WorkExp` is total professional experience, not coding experience. Numeric values are banded at 2, 5, 10 and 20 years. Missing or unparseable answers enter Unknown.

The online survey is voluntary. Coverage, self-selection, routing and non-response prevent treating a percentage as the share of all developers or of the sponsor's staff. Self-reported usefulness is not a measured productivity gain. Tool popularity is not tool quality. Training activity is not a competence test. The pilot recommendation is managerial judgement informed by the survey.

## Year policy

Only 2026 is loaded. There are no 2025 comparisons. A future comparison must document exact question text, routing, populations, response categories, mappings and excluded non-comparable concepts before plotting any trend. Similar column names are insufficient evidence of comparability.

## Sources

Use the [official archive](https://github.com/StackExchange/Survey/tree/main/packages/archive/2026), its schema, the [2026 questionnaire](https://github.com/StackExchange/Survey/tree/releases/2026/questions) and [official result views](https://survey.stackoverflow.co/2026). Local analysis can differ from official headline charts because populations and chart eligibility rules differ.
