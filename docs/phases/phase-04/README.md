# Phase 04 — Temporal object tracking

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="832" alt="Phase 4 concept illustration: Temporal object tracking"></a>

*Concept illustration — Matching persistent object IDs across past observations. Not an experimental output.*

## Phase at a glance

Phase 4 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test how well each road user can keep one identity from image to image. |
| **Pipeline relationship** | **Builds on:** The camera image and object boxes from a detector. It does not use the map of [Phase 3](../phase-03/README.md). Matching with the distances from [Phase 2](../phase-02/README.md) was tested and rejected, because they were too noisy.<br>**Provides:** A named history for each road user. [Phase 5](../phase-05/README.md) needs it to remember, [Phase 6](../phase-06/README.md) to estimate speed and [Phase 7](../phase-07/README.md) to forecast. The tracker itself works in pixels and knows no meters. |
| **Methodology** | Six trackers were compared on exactly the same detections. The DriveScene tracker combines position, camera motion and appearance. |
| **Key findings** | On 20 unseen scenes, the DriveScene tracker reached **37.7% HOTA** and **45.5% IDF1** (two scores for keeping the right names), against 34.6% and 41.7% for the best published tracker tested. That tracker had fewer name switches (94 against 132). |
| **Limitations** | More than half of the labeled objects are not followed, mostly because the detector misses them. |

## Research notes

**Research question:** Keep the identities of actors (road users such as vehicles, cyclists or pedestrians) through changing observations.

**What we tried:** Custom hybrid motion/association tracker, multi-camera feasibility, and matched GMC on/off contrast.

**Decision:** Retain the frozen hybrid tracker; no global GMC promotion.

**Headline result:** Phase 11 AB03: the GMC contrast did not improve ID-switch performance reliably; the paired IDF1 interval spans zero.

**What this does not prove:** Reference-conditioned MOT scores do not establish perfect identity, or safe tracking across all cameras.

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
