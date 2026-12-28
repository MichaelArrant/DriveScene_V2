# Phase 02 — Metric geometry and depth

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="832" alt="Phase 2 concept illustration: Metric geometry and depth"></a>

*Concept illustration — From camera observations to metric geometry and estimated depth. Not an experimental output.*

## Phase at a glance

Phase 2 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test whether a single camera image can be turned into distances in meters, and measure how wrong those distances are. |
| **Pipeline relationship** | **Builds on:** The raw camera image, the known camera calibration and a public depth model. It does not need the result of Phase 1.<br>**Provides:** Distances for [Phase 3](../phase-03/README.md), which combines them with road labels, detected objects and calibration to build a map. [Phase 5](../phase-05/README.md) and [Phase 6](../phase-06/README.md) use them to place road users in the world. Depth alone does not describe the scene. |
| **Methodology** | A public depth model was adapted with laser measurements as the reference, then tested once on two scenes that were kept back. |
| **Key findings** | On two unseen scenes, the average depth error fell from 4.71 m to **2.86 m** (39% lower). |
| **Limitations** | The error between 40 and 60 m became worse (9.9 m to 11.0 m). Two test scenes and one camera setup are a narrow basis. |

## Research notes

**Research question:** Recover supported metric depth and project camera observations.

**What we tried:** Relative depth, calibration using projected LiDAR, and range-sensitive aggregation.

**Decision:** Retain the calibrated interface for research; report range regressions rather than hiding them.

**Headline result:** Phase 11 AB01: matched point-weighted depth MAE 4.714 m raw to 2.856 m adapted, on two frozen holdout scenes.

**What this does not prove:** Not general calibrated physical range on Tesla; point and equal-bin weighting differ.

## Phase Study Guide

[Open the Phase Study Guide](Study_Guide.md): a detailed, step-by-step guide that starts from zero and walks you through how this phase works. It has all 47 slides on one page, plus a quick reference with practice questions.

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
