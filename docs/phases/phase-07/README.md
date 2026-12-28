# Phase 07 — Future trajectories

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="832" alt="Phase 7 concept illustration: Future trajectories"></a>

*Concept illustration — Predicted future positions of actors (road users such as vehicles, cyclists or pedestrians); dotted paths are forecasts, not ego driving commands. Not an experimental output.*

## Phase at a glance

Phase 7 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test whether a learned model forecasts the next three seconds better than a simple straight line at constant speed. |
| **Pipeline relationship** | **Builds on:** The velocity from [Phase 6](../phase-06/README.md), and past positions based on [Phase 2](../phase-02/README.md) and [Phase 4](../phase-04/README.md).<br>**Provides:** Up to six future positions for each road user. [Phase 8](../phase-08/README.md) measures how uncertain they are, [Phase 9](../phase-09/README.md) tests them in a simulator and [Phase 11](../phase-11/README.md) analyzes their errors. The forecast does not steer the car. |
| **Methodology** | Simple and learned forecasts were compared on the same 3,370 cases, with the decision rule fixed before the test. |
| **Key findings** | On 58 test scenes, constant speed with the Phase 6 velocity had an average movement error of **1.63 m** over 3 seconds, against 4.16 m with a Kalman velocity. An LSTM reached 1.55 m, but missed the fixed rule of a 5% gain. |
| **Limitations** | Including the wrong starting position, the average error is about 5.7 m. The model gives one path and knows no lanes or other cars. |

## Research notes

**Research question:** Compare causal kinematic and learned 1–3 second forecasts.

**What we tried:** CV-HGB, stationary, KF and recurrent learned models; holdouts and expanded training.

**Decision:** Retain CV-HGB as the provisional kinematic default; learned methods did not pass their displacement gates.

**Headline result:** On the sealed 25-scene diagnostic test, 3 s displacement FDE was 4.999 m for CV-HGB and 4.977 m for LSTM; point differences did not justify promotion.

**What this does not prove:** Not a calibrated multimodal trajectory planner; absolute error also inherits the initial localization error.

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
