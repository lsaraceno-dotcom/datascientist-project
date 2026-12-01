# Initial findings for the demo

Computed from the downloaded 2026 files; checksums are recorded in `DATA_SNAPSHOT.json`. Population for every result below: **respondents living in France who create code as a primary part of their job**, cohort **N=628**. These are voluntary survey respondents, not all French developers.

| Finding | Selected n | Answered N | Share | Missing/skipped N |
| --- | ---: | ---: | ---: | ---: |
| Currently select coding assistants or coding agents at work | 306 | 510 | 60.0% | 118 |
| Conditional trust (three categories defined in methodology) | 307 | 388 | 79.1% | 240 |
| Learned AI at work, alone or with personal learning | 347 | 628 | 55.3% | 0 |
| Select generating code in a familiar area among current AI-supported tasks | 227 | 303 | 74.9% | 325 |
| Select writing or improving tests among current AI-supported tasks | 203 | 303 | 67.0% | 325 |
| Run generated answers locally before using them | 273 | 355 | 76.9% | 273 |
| Inspect tests/security implications before using generated answers | 190 | 355 | 53.5% | 273 |

For workflow task results, answered N means respondents selecting at least one task in `AIWorkCurrentlyUse`; it is not every respondent shown the parent matrix. The tool-use and verification fields allow multiple selections. These findings use different answer bases and must not be subtracted as if they were paired measurements.

## What this suggests for the sponsor

Coding-assistant use is already reported by a substantial share of the respondents answering that question. Conditional trust and verification practices make a supported, reviewed pilot a reasonable management recommendation. Familiar implementation tasks and tests are candidates to evaluate internally.

## What this does not establish

It does not establish the percentage of the sponsor's staff who use AI, which tool performs best, how many hours AI saves, whether training causes adoption, or whether the rollout will pay for itself. The sponsor needs internal baseline and pilot measurements for those decisions.

The optional French IT-services population contains **90 respondents** before question-specific missingness. Use it as a narrower exploratory view and always inspect its answered N.
