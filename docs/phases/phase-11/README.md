# Phase 11 — Cross-phase evidence synthesis

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="832" alt="Phase 11 concept illustration: Cross-phase evidence synthesis"></a>

*Concept illustration — Illustrates experimental comparison and evidence review. The stylized plots are not numerical project results.*

## Phase at a glance

Phase 11 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test whether the results of Phases 1 to 10 hold up when they are checked, recalculated and compared side by side. |
| **Pipeline relationship** | **Builds on:** The archived results of all earlier phases, from [Phase 1](../phase-01/README.md) to [Phase 10](../phase-10/README.md).<br>**Provides:** One documented decision per component and a list of open questions for [Phase 12](../phase-12/README.md). It adds no new part to the pipeline. |
| **Methodology** | Archived results were checked, recalculated and compared on matching data. No model was trained. |
| **Key findings** | All 901 archive checks passed. Four of ten main proposed changes were not adopted. The wrong starting position makes up **78%** of the average squared forecast error, so better positions matter most. |
| **Limitations** | Checking old data creates no new evidence. Independent labels and a complete run from raw image to final result are still missing. |

## Research notes

**Research question:** Reconcile evidence across Phases 1–10 and make defensible architecture decisions.

**What we tried:** Hash audit, matched ablations, failure evidence, exact squared trajectory decomposition and robustness diagnostics.

**Decision:** Research campaign closed at its evidence scope; no new promotion.

**Headline result:** 901 provenance entries / 872 unique selected paths, 10 controlled comparison registers, 18,002 method-window decomposition rows and 127 verified figures.

**What this does not prove:** No independent new cohort/model training, causal proof for all failure mechanisms or full pipeline reproducibility.

## Phase Study Guide

[Open the Phase Study Guide](Study_Guide.md): a detailed, step-by-step guide that starts from zero and walks you through how this phase works. It has all 50 slides on one page, plus a quick reference with practice questions.

<!-- Temporarily hidden from the phase overview; visual gallery retained.
## Visual demonstrations

[Open screenshots, figures and annotated videos](Visuals.md).

-->

## Research Documentation
- [Technical Research Report (PDF)](Technical_Report.pdf) — detailed documentation of the methodology, experimental configurations, quantitative results, and engineering decisions.
- [Historical project log](Project_Log.md)
- [Source code](Source_Code.md) — file-by-file purpose, interface and research roles.
- [PDF generation code](Report_Source.md) — scripts and editable files used to build the report.
- [Raw data (numerical data, plot inputs and results)](Data_and_Results.md) — saved experimental measurements and plot inputs; raw sensor recordings are not included.
- [Experiment comparison summary](../phase-11/evidence/selected_controlled_ablation_register.csv) — selected controlled comparisons from across the research phases; aggregate results, not separate raw trials.
- [Portable arithmetic replay](../../REPRODUCIBILITY.md)

- [Page navigator](Page_Index.csv) — exact physical PDF pages and textual headings.

**Public-edition disclosure:** original 142 page positions preserved; images withheld on 11 pages. Local filesystem path text redacted. The local full original remains the authoritative visual record.

- [Figure index](Figure_Index.csv) — figure identifiers, physical page numbers, and whether visual evidence was withheld in this public edition.

## Portable numerical replay

[Phase 11A sufficient-statistics replay](../../V2/phase11_A_preliminary/portable_metric_reproduction/) — the 45 recorded paired contrasts can be checked without camera data. Run the included verify.py with NumPy; this does not reproduce upstream inference or independently validate labels.
