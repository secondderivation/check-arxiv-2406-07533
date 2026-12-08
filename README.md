# Interpreting DESI 2024 BAO: Late-time dynamical dark energy or a local effect?

[2406.07533v2](https://arxiv.org/abs/2406.07533v2) · Review 0.1.0-rc2

**Reproduced in scope.** All 16 differences in fit quality and information criterion in Tables I and II reproduce from the reported minima and parameter counts.

**Limit:** These differences compare models within each sample. They do not establish the cause of the low-redshift supernova effect.

## Checked scope

- All 16 displayed Δχ² and ΔAIC differences in Tables I and II, the text values 12.9 and 8.9, and the printed counts (12 BAO points, 1,635 + 194 = 1,829 SNe, 1,838 degrees of freedom under the stated bookkeeping) reproduce in two independent implementations, and the critic confirmed the cells visually on PDF p. 4. The scope is arithmetic on the printed minima: the fits, intervals, best-fit parameters and the causal reading that the low-z SNe drive the preference were not examined.

Not checked: These differences compare models within each sample. They do not establish the cause of the low-redshift supernova effect.

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| C1: Table I — Eight Table I cells. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c4_tables.json](reference/c1_c4_tables.json) |
| C2: Table II — Eight Table II cells; references differ across columns. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c4_tables.json](reference/c1_c4_tables.json) |
| C3: Results, model comparisons — Pairwise signed comparisons. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c4_tables.json](reference/c1_c4_tables.json) |
| C4: Data counts and degrees of freedom — Printed counts and degrees of freedom under stated bookkeeping. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c4_tables.json](reference/c1_c4_tables.json) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude performed the initial check. Codex carried out a separate review with the first-pass results withheld. Recorded model, token and time coverage is supplied in PROVENANCE.json.

Tools: Anthropic Claude (first pass; exact model and reasoning unrecorded); OpenAI Codex (independent calculation: gpt-6.2-astra, high reasoning); Python. Human involvement: The project owner selected the scientific scope and route.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.14. Install the pinned dependencies with python3 -m pip install -r requirements.txt in a virtual environment. Replays c1 c4 tables. Other saved results and documentary checks are supplied as supporting evidence.
