# Phase 05 — Persistent state

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="832" alt="Phase 5 concept illustration: Persistent state"></a>

*Concept illustration — Remembering the estimated state of an actor (a road user such as a vehicle, cyclist or pedestrian) during missed observations. The translucent cars denote remembered hypotheses, not new detections. Not an experimental output.*

## Phase at a glance

Phase 5 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test how long the system should remember a road user that is no longer detected, without presenting the memory as a new observation. |
| **Pipeline relationship** | **Builds on:** Named histories from [Phase 4](../phase-04/README.md), positions based on the distances from [Phase 2](../phase-02/README.md), and the current map from [Phase 3](../phase-03/README.md).<br>**Provides:** A clear separation between "seen now" and "only remembered". The later phases rely on it: [Phase 6](../phase-06/README.md) and [Phase 7](../phase-07/README.md) give no speed or forecast to a hidden car. The memory is a separate layer and never changes the map. |
| **Methodology** | A fixed time limit and a small neural network were compared as rules for keeping or dropping a remembered road user. |
| **Key findings** | Remembering for 2 seconds instead of 1 kept the missing road user in **87.6%** instead of 69.5% of 233 checked cases, but guesses without support rose from 301 to 555. A learned gate removed 27.7% of the unsupported guesses and kept 93.1% of the useful ones. |
| **Limitations** | A remembered car is a guess, not a confirmed car. The tests come from only five recordings that the project had used before. |

## Research notes

**Research question:** Preserve observed versus hypothesized state during missing measurements.

**What we tried:** Time-to-live (TTL) persistence and natural-gap support, separating actual observations from hypotheses.

**Decision:** Keep observed/hypothesis separation; longer retention increases unsupported burden.

**Headline result:** AB04 shows retention/unsupported-state trade-off on matched reference-supported gaps.

**What this does not prove:** A retained hypothesis is not confirmation of actor existence or an independently calibrated probability.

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
