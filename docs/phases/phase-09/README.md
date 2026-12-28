# Phase 09 — Simulation transfer

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="832" alt="Phase 9 concept illustration: CARLA simulation transfer"></a>

*Concept illustration — CARLA simulation concept: illustrates a merging actor (a road user, here a vehicle) and spatial occupancy evidence. This is not a simulator screenshot, measured occupancy map, or calibrated motion envelope.*

## Phase at a glance

Phase 9 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test the frozen components of the earlier phases under controlled and dangerous situations, and find out which part fails first. |
| **Pipeline relationship** | **Builds on:** All components from [Phase 1](../phase-01/README.md) to [Phase 8](../phase-08/README.md), unchanged.<br>**Provides:** Evidence about where the chain breaks. [Phase 10](../phase-10/README.md) continues with real videos and uses the original system, because the repair tested here was not approved. [Phase 11](../phase-11/README.md) includes the corrected results. |
| **Methodology** | The unchanged system, a depth repair and a safety guard were tested in the CARLA simulator, with limits fixed in advance. |
| **Key findings** | A depth repair cut the median position error from 12.8 m to **1.0 m**, but object surface wrongly called free rose from 6.5% to **18.1%** (limit 2%). A guard lowered it to 10.6%. Neither was adopted. |
| **Limitations** | A simulator is not a real road, and both exams used the same simulated towns. |

## Research notes

**Research question:** Stress frozen perception and motion components under CARLA scenarios.

**What we tried:** Original and fresh cohorts, depth/geometry adaptation, visibility guards, transfer stress and uncertainty audit.

**Decision:** Reject adaptation/guard promotion; preserve failed candidates and evaluator correction.

**Headline result:** Fresh clearance guard false-FREE improved 18.13% to 10.55%, but failed the 2% criterion. Corrected adapted joint coverage 97.26% (not 100%).

**What this does not prove:** Rendered/sparse reference support does not establish dense occupancy or safety.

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
- [Gate-by-gate scientific disposition](../../V2/phase9_scientific_disposition.md)

- [Page navigator](Page_Index.csv) — exact physical PDF pages and textual headings.

This public report removes local path text where detected; original report remains unchanged locally.
