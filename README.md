# DriveScene V2

[![Illustrated camera-to-scene perception pipeline](docs/assets/drivescene-banner.jpg)](docs/VISUALS.md)

**Michael Arrant | Independent camera-centric perception research**

**[Explore the 11 Research Phases](docs/VISUALS.md)** — phase overviews, study guides, and research documentation.

DriveScene V2 is an independent engineering research project investigating how camera-based perception components combine into a scene representation, from segmentation and depth to tracking, forecasting and uncertainty.

**Research progression:**
- **Phases 1–8 — Develop the perception components.** Build and evaluate the algorithms using BDD100K and nuScenes.
- **Phases 9–10 — Evaluate the developed components in new environments.** Apply the earlier methods to controlled CARLA simulation (Phase 9) and recorded real-vehicle footage (Phase 10); investigate how performance, measurement validity and computational trade-offs change. Phase 10 also uses separate annotation-backed nuScenes diagnostics. This is what *transfer* means here: testing previously developed methods under different data and conditions.
- **Phase 11 — Audit and synthesize the evidence.** Review failures, verify metrics and consolidate engineering findings.

Across the investigations, one pattern emerged: improvements in individual components do not necessarily improve downstream representations, and favorable metrics can conceal important failure mechanisms.

## Key research findings

**1. Better depth can worsen occupancy (Phase 9).** On 3,200 paired CARLA frames (196.8 million common valid depth pixels), a learned multiplicative depth correction improved typical near-surface localization while increasing larger depth errors and incorrect free-space assertions. Detector boxes and occupancy gates were unchanged.

| Metric | Original | Adapted | Change |
|---|---:|---:|---:|
| Depth mean absolute error (MAE) | 6.96 m | 5.49 m | −21.23% |
| Median matched near-surface error | 12.82 m | 1.04 m | −91.88% |
| Depth root mean square error (RMSE) | 10.18 m | 12.04 m | +18.20% |
| Actor-surface cells incorrectly FREE | 6.47% | 18.13% | +11.66 pp |

*Evidence: [Phase 9 report, pp. 60–61, 73–74, 82](docs/phases/phase-09/Technical_Report.pdf#page=73) · [Adaptation implementation](src/v2/phase9_X_adapt.py). MAE/RMSE summarize depth pixels; the median summarizes matched actor surfaces. False-free cells are simulator-supported obstacle-surface cells incorrectly classified as free.*

**2. A stronger lane segmentation baseline (Phase 1).** With 8,000 training images and the same 1,000-image BDD100K development split, DeepLabV3 versus the recovered SegFormer-B2 checkpoint achieved lane intersection-over-union (IoU) of 21.20% versus 35.01% (+13.81 pp) and foreground mean IoU of 49.04% versus 60.10%. Lane markings are a thin, difficult class. The original historical lane result was 35.24%, but its exact weights are missing; the recovered checkpoint was used in Phase 3. These are development-set results, not an independent test.

*Evidence: [Phase 1 report, pp. 11–13](docs/phases/phase-01/Technical_Report.pdf#page=11) · [DeepLabV3 training CSV](results/v2/deeplabv3_data_scale_history.csv) · [Recovered checkpoint evaluation CSV](docs/phases/phase-01/data/DriveScene_Phase1_Review_Graphics/04_plot_source_data/summary.csv).*

**3. Detector agreement can overstate measurement validity (Phase 10).** On 1,152 common odd frames without a scheduled detection from 58 nuScenes scenes (seven logs), the 2 Hz schedule (D2) matched 81.63% of dense-detector proxy boxes (3,382/4,143) but only 44.91% of eligible projected reference boxes (2,201/4,901). Both the schedule and the dense detector missed 2,306 of the 4,901 eligible reference boxes (47.05%). Agreement with another detector is not equivalent to recall against independent annotations; this reference diagnostic was not performed on the author’s own vehicle footage.

*Evidence: [Phase 10 report, pp. 60–62](docs/phases/phase-10/Technical_Report.pdf#page=60) · [Reference-validation CSV](docs/phases/phase-10/data/DriveScene_Phase10_Footage/Phase10_Closure_ReferenceValidation_v1/summary.csv) (aggregate D2 row, common unobserved odd frames).*

**4. Uncertainty coverage fell below its target (Phase 9).** A membership-evaluator audit of 53,001 method-windows across ten cohorts invalidated the archived 100% joint coverage. Corrected conditioned-ellipse coverage (regions scaled by range and track history) was 85.97% on 2,195 original-holdout windows, 4.03 percentage points below the 90% target. Joint coverage requires all six forecast horizons to fall inside their corresponding regions.

*Evidence: [Phase 9 report, pp. 51, 111–113](docs/phases/phase-09/Technical_Report.pdf#page=111) · [Corrected coverage CSV](docs/phases/phase-09/data/DriveScene_Phase9_Report_Review/uncertainty_coverage_all_cohorts_summary.csv).*

## Core perception pipeline

![DriveScene V2 core perception pipeline: road segmentation, metric depth, detection, occupancy, tracking, memory, velocity, trajectory prediction and uncertainty](docs/assets/readme/architecture.png)

*Conceptual research architecture and data relationships; not a validated road-ready driving system.*

### Core Models and Algorithms

| Phase | Model / Algorithm | Purpose |
|---|---|---|
| 1 | **SegFormer-B2** — vision transformer | Road and lane segmentation |
| 2 | **Depth Anything V2** — vision transformer-based model | Metric depth estimation |
| V1 | **YOLOv8m** — convolutional neural network | Object detection |
| 3 | **Custom-developed occupancy mapping algorithm** | Top-down spatial representation |
| 4 | **Custom-developed object tracking algorithm** | Object identity tracking across frames |
| 5 | **Custom-developed persistent memory algorithm** | Retention of temporarily undetected road users |
| 6 | **Kalman filtering and gradient boosting** | Velocity estimation |
| 7 | **Constant-velocity forecasting and LSTM (evaluated)** | Future trajectory prediction |
| 8 | **Custom implementation of calibrated uncertainty regions** | Quantifying forecast uncertainty |

<details>
<summary>See a real simulation example: predicted occupancy vs. reference</summary>

![Four overhead occupancy maps from the same CARLA frame: original prediction, adapted prediction, guarded prediction, and reference proxy](docs/assets/readme/carla-occupancy-maps.png)

Four occupancy maps from CARLA frame 794 (lead-braking scenario); top row: original and adapted predictions; bottom row: guarded prediction and simulator-derived reference proxy. Green = free; orange = occupied; magenta = incorrectly free actor surface; dark = unknown. The original misses the supported actor surface rather than marking it free; adaptation incorrectly marks 17 of the 31 actor-surface cells free, and the guard reduces that to seven. Labels enlarged from Figure 9.02; map data are unchanged. This is one illustrative case, not an aggregate benchmark.

</details>

## Limitations

The four headline findings come from simulation, a development split or nuScenes reference data; none establishes real-world accuracy. Phase 10 is a transfer and measurement diagnostic, not an independently ground-truthed real-world accuracy benchmark. Phases 1–11 are documented research investigations; Phase 12 is unfinished. DriveScene V2 is not a road-ready driving system or a safety certification.

## Start here

DriveScene V2 consists of 11 interconnected research phases, progressing from image-level perception to spatial representation, temporal reasoning, trajectory forecasting, and system-level evaluation.

- **Explore the research:** [Browse all 11 phases](docs/VISUALS.md) and their individual contributions.
- **Learn how the system works:** Follow the [structured study plan](docs/STUDY_PLAN.md) in phase order, starting with the fundamentals.

## Research Documentation

[Browse all research documentation](docs/README.md) — source code, experimental data, reproduction instructions, and supporting documentation.
