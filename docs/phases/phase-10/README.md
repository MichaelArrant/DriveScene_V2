# Phase 10 — Real-world transfer

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="832" alt="Phase 10 concept illustration: Real-world transfer diagnostics"></a>

*Concept illustration — Illustrates transfer of the perception pipeline to separate recorded real-vehicle observations. Not actual Tesla footage or independently ground-truthed results.*

## Phase at a glance

Phase 10 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test what can be said honestly about the system on real videos from the project owner's own car, where no correct answers exist. |
| **Pipeline relationship** | **Builds on:** The parts that need only an image: segmentation from [Phase 1](../phase-01/README.md), tracking from [Phase 4](../phase-04/README.md) and relative depth from [Phase 2](../phase-02/README.md). Parts that need meters, such as [Phase 3](../phase-03/README.md), [Phase 6](../phase-06/README.md), [Phase 7](../phase-07/README.md) and [Phase 8](../phase-08/README.md), cannot run on these videos, because the exact camera data are unknown.<br>**Provides:** A warning about how results are measured, which [Phase 11](../phase-11/README.md) checks again. No new component goes into the pipeline. |
| **Methodology** | 49,474 images from the project owner's car were analyzed with unchanged models. Labeled nuScenes scenes served as a check. |
| **Key findings** | On labeled scenes, tracks agreed with the project's own detector in **81.6%** of cases, but only **44.9%** of the real objects were found. Two proposed improvements missed their goals and were not adopted. |
| **Limitations** | The videos have no independent labels, so the real accuracy on them is unknown. |

## Research notes

**Research question:** Test measurement truth, causal forecasts and detector scheduling on Tesla recordings and historical reference-supported diagnostics.

**What we tried:** Original pilot, expanded transfer tests, measurement reference audit, metric and image-space forecasting, adaptive cadence.

**Decision:** No candidate promoted; retain existing research baselines.

**Headline result:** Dense proxy versus projected-reference recall diverged; 2 s coordinate restoration was worse than raw robust by 3.042 px. Adaptive 4→8 agreement loss 2.274 pp exceeded 2 pp gate despite 5.67% scoped latency savings.

**What this does not prove:** No independent Tesla labels, calibrated physical trajectory or road-readiness; raw recordings remain local; selected original report visuals are included.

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
- [Final research disposition](../../V2/phase10_final_research_disposition.md)

- [Page navigator](Page_Index.csv) — exact physical PDF pages and textual headings.

**Public-edition disclosure:** original 228 page positions preserved; images withheld on 123 pages. Local filesystem path text redacted. The local full original remains the authoritative visual record.

- [Figure index](Figure_Index.csv) — figure identifiers, physical page numbers, and whether visual evidence was withheld in this public edition.
