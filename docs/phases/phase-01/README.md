# Phase 01 — Semantic perception

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="832" alt="Phase 1 concept illustration: Semantic perception"></a>

*Concept illustration — Semantic segmentation of road, drivable regions and lane markings. Not an experimental output.*

## Phase at a glance

Phase 1 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test whether a neural network can label road and lane pixels well enough to support the later steps, which work in three dimensions. |
| **Pipeline relationship** | **Builds on:** The first step of the pipeline. It works on the raw camera image. The segmentation model of the earlier DriveScene V1 is the baseline.<br>**Provides:** A road and lane mask for [Phase 3](../phase-03/README.md), which only calls ground free if this mask says it is road. [Phase 10](../phase-10/README.md) also runs the model on real road videos. The mask says what a pixel shows, not how far away it is. |
| **Methodology** | Three segmentation models compared on 1,000 BDD100K development images, after training on up to 8,000 images. |
| **Key findings** | On the same 1,000 development images, lane overlap (IoU) rose from 13.9% (V1) to 21.2% with more data and to **35.0%** with SegFormer-B2. (The first SegFormer-B2 run reached 35.2%, but its weights were lost. Later phases use the repeated run.) |
| **Limitations** | Lane overlap is still only about one third. These are development scores; the sealed images were never scored. |

## Research notes

**Research question:** Learn road, drivable-area and lane segmentation.

**What we tried:** Compare training scale and segmentation approaches on BDD100K, with lane annotation support and qualitative failure review.

**Decision:** Keep segmentation as a research observation layer; lane support remains conditional.

**Headline result:** The Phase 1 lane-focused SegFormer-B2 result reached lane IoU 0.3524 in the documented evaluation; absent annotations are not proof that a lane does not exist.

**What this does not prove:** No full coverage of physical lane markings, arbitrary domains or road-ready accuracy.

## Phase Study Guide

[Open the Phase Study Guide](Study_Guide.md): a detailed, step-by-step guide that starts from zero and walks you through how this phase works. It has all 48 slides on one page, plus a quick reference with practice questions.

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
