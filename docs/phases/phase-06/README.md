# Phase 06 — Causal velocity

<a href="Visuals.md"><img src="visuals/concept-cover.jpg" width="832" alt="Phase 6 concept illustration: Causal velocity"></a>

*Concept illustration — Estimating motion from changes in position over elapsed time. Not an experimental output.*

## Phase at a glance

Phase 6 is one milestone in a larger perception system, not a standalone solution.

| Topic | In short |
|---|---|
| **Research objective** | Test whether the speed and direction of a road user can be estimated from past camera observations only. This is what *causal* means: no look into the future. |
| **Pipeline relationship** | **Builds on:** Named histories from [Phase 4](../phase-04/README.md) and positions based on the distances from [Phase 2](../phase-02/README.md). It uses only real sightings, not the remembered positions from [Phase 5](../phase-05/README.md).<br>**Provides:** The current velocity of each visible, tracked road user. [Phase 7](../phase-07/README.md) extends it into a forecast, and [Phase 8](../phase-08/README.md) studies how uncertain that forecast is. A speed is not yet a future path. |
| **Methodology** | Classical estimators were compared with boosted decision trees that use only the last two seconds of real sightings. |
| **Key findings** | On 58 new scenes, the learned model had an average velocity error of **1.08 m/s**, against 1.51 m/s for the control "nothing moves". Training on more scenes reduced its error by 21%. |
| **Limitations** | Moving cars remain hard, with an average error of about 4 m/s. The final tests cover only five and seven recordings. |

## Research notes

**Research question:** Estimate the velocity and closing motion of actors (road users such as vehicles, cyclists or pedestrians) from historical genuine metric observations.

**Causal** means using only the current and past observations available at the moment of estimation, never looking ahead at future frames. Future annotation information is used only for offline evaluation, not as an estimator input.

**What we tried:** Classical KF, zero and learned HGB controls; expanded 194-scene training with frozen confirmation.

**Decision:** HGB retained as a provisional research velocity estimator on its supported cohort.

**Headline result:** Expanded confirmation vector MAE 1.075823 m/s and closing MAE 0.973595 m/s for HGB; zero 1.510824/1.382064 m/s.

**What this does not prove:** Conditional reference support; no universal physical velocity accuracy. The scaling addendum is included in the canonical 116-page report.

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
