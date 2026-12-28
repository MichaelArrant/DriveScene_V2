# Phase 08 — Uncertainty regions

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="832" alt="Phase 8 concept illustration: Uncertainty regions"></a>

*Concept illustration — Predicted centers of actors (road users such as vehicles, cyclists or pedestrians) and illustrative uncertainty ellipses at future horizons. Not an experimental output.*

## Phase at a glance

Phase 8 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test whether each forecast can get a region that contains the real path in at least 90 of 100 cases, and whether that region is useful as a warning. |
| **Pipeline relationship** | **Builds on:** The forecasts from [Phase 7](../phase-07/README.md), which use the velocity from [Phase 6](../phase-06/README.md). Phase 8 does not improve them. It measures their errors.<br>**Provides:** Frozen regions that [Phase 9](../phase-09/README.md) tests under controlled conditions and [Phase 11](../phase-11/README.md) reviews. They describe how uncertain a position is, not how likely a collision is. |
| **Methodology** | Region sizes were learned from forecast errors on earlier drives, then frozen and tested on 14 other drives. |
| **Key findings** | The chosen regions contained the whole path in **93.0%** of 7,892 forecasts (target 90%) and were 18% smaller than one ellipse for all. As a warning they failed: 56% of the harmless cases were flagged. |
| **Limitations** | The regions are very large (607 m² on average), the test drives were not completely new, and the result is not a collision probability. |

## Research notes

**Research question:** Represent future trajectory uncertainty with geometric regions and assess sharpness/coverage.

**What we tried:** Compare fixed and conditioned ellipse designs, joint coverage, region area and geometric conflict flags.

**Decision:** Retain uncertainty as research geometry; not a calibrated collision-risk predictor.

**Headline result:** AB07 demonstrates an uncertainty coverage/sharpness tradeoff; Phase 9 identified a separate transfer-evaluator membership error.

**What this does not prove:** Geometric membership/coverage is not a probability of safe motion.

## Phase Study Guide

[Open the Phase Study Guide](Study_Guide.md): a detailed, step-by-step guide that starts from zero and walks you through how this phase works. It has all 49 slides on one page, plus a quick reference with practice questions.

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

- [Page navigator](Page_Index.csv) — exact physical PDF pages and textual headings.
