# Five-minute demo and question preparation

## Demo

**0:00–0:40 — Decision.** “Our sponsor is the CTO of a fictional French IT services company. The question is how to introduce coding assistants. Our recommendation is a supported pilot with verification and training. The survey helps design that pilot; it does not demonstrate ROI.”

**0:40–1:40 — Dashboard.** Keep France and primary-job coders selected. Point to cohort N and the different answered counts under the three cards. Explain conditional trust. Read the actual on-screen values rather than memorising rounded figures.

**1:40–3:10 — One live exploration.** Open Trust & verification. Select checks before using generated answers. Compare “Inspect tests/security implications” across professional experience bands. Explain how missing answers, multiple selections and small groups affect interpretation. Open Comparison settings and increase the minimum group size to show its effect. Download the aggregate CSV from Full tables and CSV downloads.

**3:10–4:00 — Sponsor relevance.** Enable IT services only. Explain why the smaller N makes this a narrower, more uncertain descriptive view. Reset filters. Briefly identify the other axes and the decision each supports.

**4:00–5:00 — Reproducibility and limits.** Show Methodology, then the architecture diagram. Explain cache versus session state. State voluntary sampling, no causal productivity claim and 2026-only scope. Close with the internal pilot measures: completion time, review effort, defects and developer feedback.

## Likely jury questions

**Why not say “French developers”?** We observe volunteer respondents living in France who identify coding as a primary part of their job, not all French developers.

**Why do the cards use different N?** Question routing and non-response differ. Each percentage uses the people who answered that exact field.

**Why can percentages exceed 100%?** Several options can be selected by the same person. We divide each option's distinct respondent count by the number answering the field.

**Why exclude blank answers?** A blank can mean skipped, not applicable through routing, or no matrix selection. It is not evidence of a negative answer.

**Can you recommend a product from the tool ranking?** It provides familiarity signals for a shortlist. Actual selection needs internal task evaluation, quality assessment and company constraints.

**Does AI improve productivity?** These data do not establish that. Reported usefulness is different from measured improvement; a controlled internal evaluation would be needed.

**What is cached?** The loaded selected-column DataFrame and schema. Filters and page choices are widget session state; aggregates are recomputed.

**Why no 2025?** It is optional. We prioritised a defensible 2026 app; year comparisons require a question-and-answer harmonisation that we have not performed.

**Where would you change an axis?** `src/catalog.py` defines fields and sponsor questions; `src/ui.py` renders them; `src/analysis.py` performs calculations.

**What can you change live?** Add a relevant field to an axis in `src/catalog.py`, explain how it enters `FIELDS`, restart/clear cache and show its source wording. Or change the subgroup threshold without editing code.

**Where are the five members?** This is a solo submission, explicitly documented. Explain the agreed arrangement with the trainer if one exists; do not imply approval you have not received.
