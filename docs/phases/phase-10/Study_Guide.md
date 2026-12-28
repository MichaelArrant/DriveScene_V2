# Phase 10 study guide: Real-world transfer

The system looks right on our own road videos. But is it right?

**[Overview](#overview)** · **[All 50 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_10_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 10 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test what can be said honestly about the system on real videos from the project owner's own car, where no correct answers exist.

**Pipeline relationship.**

- **Builds on:** The parts that need only an image: segmentation from [Phase 1](../phase-01/Study_Guide.md), tracking from [Phase 4](../phase-04/Study_Guide.md) and relative depth from [Phase 2](../phase-02/Study_Guide.md). Parts that need meters, such as [Phase 3](../phase-03/Study_Guide.md), [Phase 6](../phase-06/Study_Guide.md), [Phase 7](../phase-07/Study_Guide.md) and [Phase 8](../phase-08/Study_Guide.md), cannot run on these videos, because the exact camera data are unknown.
- **Provides:** A warning about how results are measured, which [Phase 11](../phase-11/Study_Guide.md) checks again. No new component goes into the pipeline.

**Methodology.** 49,474 images from the front camera were analyzed without changing any model. Some questions need correct answers. For these, the study went back to 58 labeled nuScenes scenes. Two proposed improvements had to meet limits that were fixed in advance.

**Key findings.**

| Question | Result | Decision |
|---|---|---|
| Does agreement with our own detector show what is really found? (labeled nuScenes scenes) | Agreement **81.6%**, really found **44.9%** | Agreement is not accuracy |
| Can the detector run only when needed? | 5.7% less time, but 2.27 points less agreement (limit 2) | Not adopted |
| Does adding back camera motion improve forecasts in the image? | Error rose from 20.6 to 23.7 pixels | Not adopted |

**Limitations.** There are no independent labels for the project owner's videos. So nobody knows how often the system is right on them. The many images come from only a few drives, and nothing here shows that the system is ready for the road.

New to the topic? Read the slides in order. They start from the basics and explain every term.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–4 | Which parts of the system can run on our own videos. |
| [The recordings](#the-recordings) | 5–9 | What the recordings contain, and how scenes were chosen. |
| [Measuring without a ruler](#measuring-without-a-ruler) | 10–16 | What can still be said when distances are unknown. |
| [The camera moves too](#the-camera-moves-too) | 17–22 | How the movement of our own car disturbs the image. |
| [Tracking and forecasting](#tracking-and-forecasting) | 23–32 | How tracks and forecasts behave with fewer measurements. |
| [How honest is our yardstick?](#how-honest-is-our-yardstick) | 33–37 | Why agreement with our own detector is not the same as being right. |
| [Two final tests](#two-final-tests) | 38–45 | Two last ideas, each with a limit fixed in advance. |
| [Limits and hand-off](#limits-and-hand-off) | 46–50 | What is still needed, and what Phase 11 receives. |
| [Quick reference](#quick-reference) | | Formulas, worked examples, practice questions and report pages |

## Getting oriented

Which parts of the system can run on our own videos.

![Slide 1: It looks right. But is it right?](slides/Phase_10_01_Purpose.webp)

![Slide 2: Your route through this phase](slides/Phase_10_02_Roadmap.webp)

![Slide 3: Only half of the chain can run](slides/Phase_10_03_Pipeline.webp)

![Slide 4: Three kinds of evidence](slides/Phase_10_04_Evidence.webp)

[Back to contents](#contents)

## The recordings

What the recordings contain, and how scenes were chosen.

![Slide 5: From 420 files to a usable set](slides/Phase_10_05_Funnel.webp)

![Slide 6: Choosing without peeking](slides/Phase_10_06_Choose.webp)

![Slide 7: 49,474 images are not 49,474 proofs](slides/Phase_10_07_Independent.webp)

![Slide 8: Six very different moments](slides/Phase_10_08_Gallery.webp)

![Slide 9: Suspicious places](slides/Phase_10_09_Suspicious.webp)

[Back to contents](#contents)

## Measuring without a ruler

What can still be said when distances are unknown.

![Slide 10: A small near car or a large far one?](slides/Phase_10_10_Ambiguity.webp)

![Slide 11: How much does a guess cost?](slides/Phase_10_11_Sensitivity.webp)

![Slide 12: Do not trust '8 images per second'](slides/Phase_10_12_Clock.webp)

![Slide 13: Near and far, but not how far](slides/Phase_10_13_Reldepth.webp)

![Slide 14: If you cannot test truth, test stability](slides/Phase_10_14_Affine.webp)

![Slide 15: Better in the background, worse on vehicles](slides/Phase_10_15_Stability.webp)

![Slide 16: The program had the wrong pictures](slides/Phase_10_16_Wrongframe.webp)

[Back to contents](#contents)

## The camera moves too

How the movement of our own car disturbs the image.

![Slide 17: A pole that seems to run](slides/Phase_10_17_Egomotion.webp)

![Slide 18: One movement for most points](slides/Phase_10_18_Ransac.webp)

![Slide 19: Accepted and rejected in real images](slides/Phase_10_19_Cases.webp)

![Slide 20: Smaller steps are easier](slides/Phase_10_20_Cadence.webp)

![Slide 21: Three ways to find points again](slides/Phase_10_21_Methods.webp)

![Slide 22: How rarely may we look?](slides/Phase_10_22_Lowrate.webp)

[Back to contents](#contents)

## Tracking and forecasting

How tracks and forecasts behave with fewer measurements.

![Slide 23: Tracks in a real scene](slides/Phase_10_23_Tracks.webp)

![Slide 24: Measuring rarely, predicting often](slides/Phase_10_24_Rhythm.webp)

![Slide 25: What happens with fewer looks?](slides/Phase_10_25_Mixed.webp)

![Slide 26: Which change helped the tracker?](slides/Phase_10_26_Onefactor.webp)

![Slide 27: A forecast inside the image](slides/Phase_10_27_Imgforecast.webp)

![Slide 28: Five ways to continue a line](slides/Phase_10_28_Rules.webp)

![Slide 29: The simple method wins, one fails badly](slides/Phase_10_29_Ranking.webp)

![Slide 30: Mean 17, middle 0: who is right?](slides/Phase_10_30_Tail.webp)

![Slide 31: A possible cause: subtracted, never added back](slides/Phase_10_31_Mismatch.webp)

![Slide 32: The repair helps, but not enough](slides/Phase_10_32_Restore.webp)

[Back to contents](#contents)

## How honest is our yardstick?

Why agreement with our own detector is not the same as being right.

![Slide 33: Darker or blurred on purpose](slides/Phase_10_33_Corrupt.webp)

![Slide 34: Fewer forecasts, same error](slides/Phase_10_34_Survivors.webp)

![Slide 35: Two witnesses with the same blind spot](slides/Phase_10_35_Blindspot.webp)

![Slide 36: 82% agreement, 45% found](slides/Phase_10_36_Proxytruth.webp)

![Slide 37: 2,306 objects nobody saw](slides/Phase_10_37_Shared.webp)

[Back to contents](#contents)

## Two final tests

Two last ideas, each with a limit fixed in advance.

![Slide 38: Test 1: a new forecast in meters](slides/Phase_10_38_Gate.webp)

![Slide 39: Better than yesterday, worse than the best](slides/Phase_10_39_Metric.webp)

![Slide 40: Standing, slow, moving](slides/Phase_10_40_Regimes.webp)

![Slide 41: Could it be chance?](slides/Phase_10_41_Bootstrap.webp)

![Slide 42: The last attempt on our own videos](slides/Phase_10_42_Coordinate.webp)

![Slide 43: Test 2: look more often only when needed](slides/Phase_10_43_Adaptive.webp)

![Slide 44: 0.27 points too much](slides/Phase_10_44_Tradeoff.webp)

![Slide 45: Why 29% fewer runs save only 6%](slides/Phase_10_45_Latency.webp)

[Back to contents](#contents)

## Limits and hand-off

What is still needed, and what Phase 11 receives.

![Slide 46: What a real answer key would need](slides/Phase_10_46_Answerkey.webp)

![Slide 47: What worked, what failed, and why](slides/Phase_10_47_Worked_Failed.webp)

![Slide 48: Limits you must know](slides/Phase_10_48_Limits.webp)

![Slide 49: Check your understanding](slides/Phase_10_49_Check.webp)

![Slide 50: What Phase 11 receives](slides/Phase_10_50_Handoff.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what is useful to look up, and what the slides do not cover or explain only in passing.

### Agreement and recall are different

| Measure | Compared with | Phase 10 result on nuScenes, 2 measurements per second |
|---|---|---|
| Agreement | Boxes from our own detector running on every image | 3,382 / 4,143 = 81.63% |
| Recall | Objects marked by people | 2,201 / 4,901 = 44.91% |

Both versions missed the same 2,306 objects, about 47%. Agreement cannot show this. The gap of 36.72 points is a warning, not a correction factor for our own videos.

### The detector schedules

| Schedule | Agreement | Loss | Time per image |
|---|---:|---:|---:|
| Always, 8 per second | 92.3143% | | 128.252 ms |
| 6 per second | 89.9107% | 2.4036 points | 122.272 ms |
| 4 per second | 86.8459% | 5.4684 points | 117.006 ms |
| Adaptive, between 4 and 8 | 90.0408% | 2.2735 points | 120.979 ms |

The limit was a loss of 2 points, measured on 65 recordings. The time was measured on four recordings. It does not include motion compensation, forecasting or display, so it is not the speed of the complete system.

### Points and percent

A loss from 92.31% to 90.04% is 2.27 percentage *points*. A time of 120.979 instead of 128.252 ms is a saving of 5.67 *percent*. These are different kinds of numbers.

### Three tools for finding camera motion

- **Optical flow (Lucas–Kanade):** follows small brightness patterns from one image to the next. It works best for small movements.
- **Feature points (ORB, SIFT):** finds striking points and matches them by their appearance.
- **RANSAC:** tries many possible movements and keeps the one that most points agree with. The other points are ignored.

The estimated movement treats the scene as flat. Things at different distances shift differently, so an error remains. When several estimates are chained, their errors add up.

### Rules to remember

- **Reusing an old box is not a new measurement.** Its age must stay visible.
- **Pixels are not meters.** Without exact camera data, one fixed factor cannot convert them.

### Practice questions

1. Compute the proxy/reference gap from 81.63% and 44.91%; can it be labeled Tesla true recall bias?
2. How can a sparse schedule agree perfectly with a dense detector while both miss the same actor?
3. Why does pixel motion not automatically yield physical velocity?
4. Why compare a coordinate-restored robust method to the *same history and raw robust control* rather than a weaker KF?
5. For adaptive D4→8, calculate loss and timing saving from the table. Does it pass?
6. If 29.1% fewer detector calls save 5.67% scoped latency, what does that suggest about bottlenecks?
7. If a 2 Hz detector is used but the state is updated at 8 Hz, are missing measurements at 6 Hz newly observed targets?
8. Name two data needs before claiming true Tesla metric prediction accuracy.

<details>
<summary><b>Show the answers</b></summary>

1. 36.72 pp; no, denominators differ and reference is historical projected nuScenes, not Tesla labels.
2. Shared detector errors; proxy is not independent physical truth.
3. Perspective, depth, camera ego pose, projection and actual timestamps affect the pixel coordinate.
4. Matched support and method control isolate the coordinate restoration contribution; beating weaker methods doesn't establish added value.
5. $92.3143-90.0408=2.2735$ pp; $(128.252-120.979)/128.252=5.67\%$. Fails $\le2$ pp gate.
6. Much of the scoped computation remains outside detector invocation; measured segmentation/depth dominant.
7. No; propagated/cached states are hypotheses or held measurements, not new evidence.
8. Independent label/trajectory reference with synchronized calibration/ego pose; drive-level held-out split and eligible reference protocol.

</details>

### Where to find the evidence

- [Report pp. 9–18](Technical_Report.pdf#page=9): original pilot, cohorts, motion/GMC and phase evolution.
- [Report pp. 19–41](Technical_Report.pdf#page=19): expanded transfer G–N, calibration and downstream issues.
- [Report pp. 48–58](Technical_Report.pdf#page=48): forecast and post-pilot experiments.
- [Report pp. 59–62](Technical_Report.pdf#page=59): measurement truth and projected-reference recall.
- [Report pp. 72–75](Technical_Report.pdf#page=72): coordinate restoration diagnostics.
- [Report pp. 76–80](Technical_Report.pdf#page=76): cadence, timing and computational scope.
- [Report pp. 83–86](Technical_Report.pdf#page=83): reproducibility and final disposition.
- [Phase 11 pp. 29–38](../phase-11/Technical_Report.pdf#page=29): measurement, forecast and cadence sensitivity.
- [Phase 10 final research disposition](../../V2/phase10_final_research_disposition.md) and [AB09–AB10 register](../phase-11/evidence/selected_controlled_ablation_register.csv).

**Evidence note:** GitHub now includes the complete original PDF with its original visuals. The full individual figure archive and raw recordings remain on the workstation.

### Image credits

- **Road images** (slides 1, 8, 9, 13, 19, 23 and 27): recorded by the project owner's own car. Two license plates were pixelated.
