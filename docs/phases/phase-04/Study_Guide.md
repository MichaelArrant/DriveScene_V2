# Phase 04 study guide: Temporal object tracking

Is this the same car as half a second ago?

**[Overview](#overview)** · **[All 49 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_04_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 4 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test how well each road user can keep one identity from image to image.

**Pipeline relationship.**

- **Builds on:** The camera image and object boxes from a detector. It does not use the map of [Phase 3](../phase-03/Study_Guide.md). Matching with the distances from [Phase 2](../phase-02/Study_Guide.md) was tested and rejected, because they were too noisy.
- **Provides:** A named history for each road user. [Phase 5](../phase-05/Study_Guide.md) needs it to remember, [Phase 6](../phase-06/Study_Guide.md) to estimate speed and [Phase 7](../phase-07/Study_Guide.md) to forecast. The tracker itself works in pixels and knows no meters.

**Methodology.** A classical tracker predicts where each box should be, compensates for camera motion and compares position and appearance. Six trackers received exactly the same 5,613 boxes from 20 unseen nuScenes scenes and were scored once.

**Key findings.**

| Final test on 20 unseen scenes | Best published tracker tested (BoT-SORT) | DriveScene tracker (DS-Track-A) |
|---|---|---|
| HOTA: finding and naming combined | 34.6% | **37.7%** |
| IDF1: correct names over time | 41.7% | **45.5%** |
| MOTA: misses, false alarms and name switches | **21.9%** | 18.3% |
| Name switches (lower is better) | **94** | 132 |

DriveScene was best at keeping names overall, but not in every score. A separate comparison on 45 scenes found no clear benefit from camera motion compensation alone.

**Limitations.** More than half of the labeled objects are not followed, mostly because the detector already misses them. Names are still swapped at crossings and after long gaps. Two learned versions were tested and not adopted.

New to the topic? Read the slides in order. They start from the basics and explain every term.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–3 | Why tracking is needed, and the five steps of the tracker. |
| [The task](#the-task) | 4–7 | What the tracker receives and what makes the task hard. |
| [Prediction](#prediction) | 8–14 | How the tracker guesses where a car will be next. |
| [Matching](#matching) | 15–21 | How new boxes are assigned to known cars. |
| [Camera motion](#camera-motion) | 22–24 | What to do when the whole image moves because our car turns. |
| [Scoring](#scoring) | 25–29 | How tracking is graded, and why one score is not enough. |
| [Experiments](#experiments) | 30–41 | Three ideas, the final test against other trackers, and its uncertainty. |
| [Two cameras and limits](#two-cameras-and-limits) | 42–49 | Following a car across two cameras, and the limits of Phase 4. |
| [Quick reference](#quick-reference) | | Formulas, worked examples, practice questions and report pages |

## Getting oriented

Why tracking is needed, and the five steps of the tracker.

![Slide 1: Is this the same car as half a second ago?](slides/Phase_04_01_Purpose.webp)

![Slide 2: The route through this tutorial](slides/Phase_04_02_Roadmap.webp)

![Slide 3: One turn of the tracking loop](slides/Phase_04_03_Pipeline.webp)

[Back to contents](#contents)

## The task

What the tracker receives and what makes the task hard.

![Slide 4: From loose boxes to named tracks](slides/Phase_04_04_Words.webp)

![Slide 5: What the tracker receives](slides/Phase_04_05_Inputs.webp)

![Slide 6: IoU: how much do two boxes agree?](slides/Phase_04_06_Iou.webp)

![Slide 7: Three situations that break simple matching](slides/Phase_04_07_Hard.webp)

[Back to contents](#contents)

## Prediction

How the tracker guesses where a car will be next.

![Slide 8: What the tracker remembers about one car](slides/Phase_04_08_State.webp)

![Slide 9: Step forward: assume constant speed](slides/Phase_04_09_Predict.webp)

![Slide 10: How to say 'about here' with a number](slides/Phase_04_10_Variance.webp)

![Slide 11: Waiting makes us less sure](slides/Phase_04_11_Grow.webp)

![Slide 12: Correct: blend prediction and measurement](slides/Phase_04_12_Correct.webp)

![Slide 13: One complete step with DriveScene's settings](slides/Phase_04_13_Full_Step.webp)

![Slide 14: The gate: is this box even plausible?](slides/Phase_04_14_Gate.webp)

[Back to contents](#contents)

## Matching

How new boxes are assigned to known cars.

![Slide 15: A price for every possible pair](slides/Phase_04_15_Cost.webp)

![Slide 16: Describing a look with 512 numbers](slides/Phase_04_16_Look.webp)

![Slide 17: Match everyone at once, not one after another](slides/Phase_04_17_Assign.webp)

![Slide 18: Two rounds: strong boxes first, weak boxes later](slides/Phase_04_18_Two_Rounds.webp)

![Slide 19: What gets reported: the filter's box or the detector's box?](slides/Phase_04_19_Raw.webp)

![Slide 20: The life of a track](slides/Phase_04_20_Life.webp)

![Slide 21: Put it together: one picture, four boxes](slides/Phase_04_21_Together.webp)

[Back to contents](#contents)

## Camera motion

What to do when the whole image moves because our car turns.

![Slide 22: When we turn, every car seems to jump](slides/Phase_04_22_Turn.webp)

![Slide 23: Measuring the shift from the background](slides/Phase_04_23_Gmc.webp)

![Slide 24: Applying the shift to a remembered car](slides/Phase_04_24_Warp.webp)

[Back to contents](#contents)

## Scoring

How tracking is graded, and why one score is not enough.

![Slide 25: Hits, misses and false alarms](slides/Phase_04_25_Counts.webp)

![Slide 26: Same boxes, different names](slides/Phase_04_26_Scores.webp)

![Slide 27: HOTA step by step](slides/Phase_04_27_Hota.webp)

![Slide 28: A real identity switch](slides/Phase_04_28_Switch.webp)

![Slide 29: A fair race needs rules](slides/Phase_04_29_Protocol.webp)

[Back to contents](#contents)

## Experiments

Three ideas, the final test against other trackers, and its uncertainty.

![Slide 30: Idea A: match in meters instead of pixels](slides/Phase_04_30_Metric.webp)

![Slide 31: Why the meters were too noisy](slides/Phase_04_31_Noisy.webp)

![Slide 32: Where do missing cars get lost?](slides/Phase_04_32_Lost.webp)

![Slide 33: Idea B: let a small network learn the price](slides/Phase_04_33_Mlp.webp)

![Slide 34: Excellent in the exam, worse on the road](slides/Phase_04_34_Learned_Fail.webp)

![Slide 35: Idea C: camera motion plus look](slides/Phase_04_35_Idea_C.webp)

![Slide 36: The final test: 20 unseen scenes, six trackers](slides/Phase_04_36_Final.webp)

![Slide 37: Is the lead real or luck?](slides/Phase_04_37_Paired.webp)

![Slide 38: Who gets followed, and who is lost?](slides/Phase_04_38_Classes.webp)

![Slide 39: More pictures per second help names, not everything](slides/Phase_04_39_Cadence.webp)

![Slide 40: Is it fast enough?](slides/Phase_04_40_Runtime.webp)

![Slide 41: Look at the pictures: a good, a middle and a bad scene](slides/Phase_04_41_Cases.webp)

[Back to contents](#contents)

## Two cameras and limits

Following a car across two cameras, and the limits of Phase 4.

![Slide 42: One car, seen by two cameras](slides/Phase_04_42_Two_Cams.webp)

![Slide 43: How often was the shared car recognized?](slides/Phase_04_43_Overlap.webp)

![Slide 44: Phase 4P: does ten times more data help?](slides/Phase_04_44_Scale.webp)

![Slide 45: A bug that only large data revealed](slides/Phase_04_45_Dup.webp)

![Slide 46: What worked, what failed, and why](slides/Phase_04_46_Worked_Failed.webp)

![Slide 47: Limits you should be able to name](slides/Phase_04_47_Limits.webp)

![Slide 48: Check your understanding](slides/Phase_04_48_Check.webp)

![Slide 49: What Phase 4 hands to the next phases](slides/Phase_04_49_Handoff.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what is useful to look up, and what the slides do not cover or explain only in passing.

### The Kalman filter in one place

**Predict** where the object is now, and how uncertain that is:

```math
\hat x^-=F\hat x,\qquad P^-=FPF^\top+Q
```

**Correct** the prediction with a new measurement $`z`$:

```math
r=z-H\hat x^-,\quad S=HP^-H^\top+R,\quad K=P^-H^\top S^{-1}
```

```math
\hat x^+=\hat x^-+Kr,\qquad P^+=(I-KH)P^-
```

| Symbol | Meaning |
|---|---|
| x, P | State (position and speed) and its uncertainty |
| F, Q | Motion model and the uncertainty that it adds |
| H, R | What is measured, and how noisy the measurement is |
| r, S, K | Surprise, expected size of the surprise, and trust in the measurement |

*Example:* the prediction is 10 m with variance 4 m². The measurement is 13 m with variance 1 m². Then S = 5, K = 4 / 5 = 0.8, and the new position is 10 + 0.8 · 3 = 12.4 m with variance 0.8 m². With a noisier measurement (variance 16 m²), K is only 0.2 and the result is 10.6 m.

### Is this box plausible? (gating)

```math
d^2=r^\top S^{-1}r
```

*Example:* the box is off by (3, 1) pixels. With variances (9, 1), d² = 9/9 + 1/1 = 2. With variances (1, 1), d² = 10. The same difference is less surprising when the tracker is less sure.

### Scores by hand

```math
\mathrm{IDF1}=\frac{2\,IDTP}{2\,IDTP+IDFP+IDFN},\qquad \mathrm{MOTA}=1-\frac{FN+FP+IDSW}{GT}
```

*Example:* with IDTP = 80, IDFP = 10 and IDFN = 20, IDF1 = 160 / 190 = 84.2%. With 100 labeled objects, 20 misses, 10 false alarms and 5 name switches, MOTA = 65%.

### Limits of camera motion compensation

The correction treats the image as if it moved as one flat picture. When the car drives forward, near things move more than far things, so one shift cannot fit all of them. Moving cars, dark images and plain surfaces can also spoil the estimate.

### Practice questions

1. If $\Delta t$ doubles, what happens to the position prediction for fixed velocity?
2. Given a high innovation covariance, why may a large residual still pass gating?
3. Predict first or assign first? Explain the ordering in a tracker cycle.
4. Why can MOTA be negative?
5. Explain how GMC can make a tracker worse even if most static feature matches appear accurate.
6. Why is failing to promote not the same as saying every instance was worse?

<details>
<summary><b>Show the answers</b></summary>

1. The modeled position increment doubles. Process noise should reflect the longer unsupported interval.
2. The distance is normalized by $S^{-1}$; model uncertainty makes the deviation less surprising.
3. Predict states to the measurement timestamp, gate/associate detections using those predictions, update matched tracks, then handle misses/births.
4. Total FN+FP+IDSW can exceed GT; MOTA is not bounded below by zero.
5. Parallax/dynamic motion/outliers may make one warp inappropriate for the target; transformation error propagates into the residual.
6. The selection gate is cohort-level, and uncertainty/equivalent support matter; it does not exclude localized wins.

</details>

### Where to find the evidence

- [Report pp. 4–12](Technical_Report.pdf#page=4): Kalman, tracking workflow and gating.
- [Report pp. 15–16](Technical_Report.pdf#page=15): MOTA/IDF1.
- [Report pp. 22–33](Technical_Report.pdf#page=22): association, Mahalanobis and GMC contrast.
- [Report pp. 70–94](Technical_Report.pdf#page=70): later tracked examples and GMC discussion.
- [Phase 11 pp. 15–17](../phase-11/Technical_Report.pdf#page=15): paired tracking comparison.
- [AB03 register](../phase-11/evidence/selected_controlled_ablation_register.csv).

### Image credits

- **nuScenes** (slides 1, 16, 28, 41, 42 and 45): H. Caesar et al., [nuScenes: A multimodal dataset for autonomous driving](https://arxiv.org/abs/1903.11027), published under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The images were cropped, scaled and combined with DriveScene results. They stay under the same license.
