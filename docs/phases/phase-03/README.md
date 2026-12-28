# Phase 03 — Occupancy evidence

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="520" alt="Phase 3 concept illustration: Occupancy evidence"></a>

*Concept illustration — A conceptual map of free space, occupied space and the ego vehicle. Not an experimental output.*

## Phase at a glance

Phase 3 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test whether camera evidence can be combined into a top-down map that keeps "unknown" separate from "free". |
| **Pipeline relationship** | **Builds on:** Road labels from [Phase 1](../phase-01/README.md), distances from [Phase 2](../phase-02/README.md), object boxes from a detector (YOLOv8m) and the camera calibration.<br>**Provides:** A map of the current moment. [Phase 5](../phase-05/README.md) shows it together with remembered road users, and [Phase 9](../phase-09/README.md) tests it in a simulator. The map has no memory of individual cars; that starts with [Phase 4](../phase-04/README.md). |
| **Methodology** | Geometry and fixed rules combine three kinds of evidence into free, occupied or unknown cells. The frozen rules were tested once. |
| **Key findings** | On 146 unseen scenes, the map found **61.1%** of the known free cells and **22.0%** of the known occupied cells. It wrongly called 5.6% of the occupied cells free. |
| **Limitations** | Most occupied cells are still missing, and errors are most frequent close to the car. "Free" does not mean safe. |

## Research notes

**Research question:** Represent observed FREE, OCCUPIED and UNKNOWN space without declaring unsupported cells free.

**What we tried:** Point versus surface evidence, ego-aligned temporal carry, sparse reference checks.

**Decision:** Retain the surface representation as provisional research; track false FREE and false OCC.

**Headline result:** Phase 11 AB02 records an increased supported occupied recall for the surface representation, with a false-occupied trade-off.

**What this does not prove:** Sparse reference support cannot certify dense traversability or collision risk.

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
