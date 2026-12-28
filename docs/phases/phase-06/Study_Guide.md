# Phase 06 study guide: Causal velocity

How fast is that car moving, and in which direction?

**[Overview](#overview)** · **[All 47 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_06_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 6 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test whether the speed and direction of a road user can be estimated from past camera observations only. This is what *causal* means: no look into the future.

**Pipeline relationship.**

- **Builds on:** Named histories from [Phase 4](../phase-04/Study_Guide.md) and positions based on the distances from [Phase 2](../phase-02/Study_Guide.md). It uses only real sightings, not the remembered positions from [Phase 5](../phase-05/Study_Guide.md).
- **Provides:** The current velocity of each visible, tracked road user. [Phase 7](../phase-07/Study_Guide.md) extends it into a forecast, and [Phase 8](../phase-08/Study_Guide.md) studies how uncertain that forecast is. A speed is not yet a future path.

**Methodology.** Classical estimators, such as a line fit and a Kalman filter, were compared with a learned model (boosted decision trees, HGB). The learned model reads 46 clues from the last two seconds. The simple answer "nothing moves" was always included as a control, because many cars are parked.

**Key findings.**

| Average velocity error | "Nothing moves" | Kalman filter | Learned model |
|---|---|---|---|
| First final test: 25 scenes | 1.90 m/s | 2.32 m/s | **1.57 m/s** |
| Later test after training on 194 instead of 32 scenes: 58 new scenes | 1.51 m/s | | **1.08 m/s** |

On the 58 new scenes, the version trained on 32 scenes had an error of 1.37 m/s. So more training data reduced it by 21%. The two rows use different scenes and should not be compared with each other.

**Limitations.** Moving cars remain hard: their average error is still about 4 m/s, and 1 in 100 errors is above 10 m/s. In the first test, the Kalman filter was even slightly better for them (3.7 against 4.4 m/s). The tests cover only five and seven recordings. Cars that were not detected or labeled do not appear in the scores.

New to the topic? Read the slides in order. They start from the basics and explain every term.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–3 | Why speed matters, and where it is estimated in the pipeline. |
| [What velocity means](#what-velocity-means) | 4–9 | Speed, direction, frames of reference and the closing rate. |
| [Why it is hard](#why-it-is-hard) | 10–13 | Why small position errors become large speed errors. |
| [Rules of the experiment](#rules-of-the-experiment) | 14–17 | What counts as the true speed, and how the tests are kept fair. |
| [Classical estimators](#classical-estimators) | 18–25 | Simple methods, from "nothing moves" to the Kalman filter. |
| [A learned estimator](#a-learned-estimator) | 26–33 | The clues and the decision trees behind the learned model. |
| [Results](#results) | 34–42 | What the learned model achieved, for whom, and where it fails. |
| [Limits and hand-off](#limits-and-hand-off) | 43–47 | What worked, what failed, and what the next phases receive. |
| [Quick reference](#quick-reference) | | Formulas, worked examples, practice questions and report pages |

## Getting oriented

Why speed matters, and where it is estimated in the pipeline.

![Slide 1: How fast is that car moving, and in which direction?](slides/Phase_06_01_Purpose.webp)

![Slide 2: The route through this tutorial](slides/Phase_06_02_Roadmap.webp)

![Slide 3: The whole pipeline on one page](slides/Phase_06_03_Pipeline.webp)

[Back to contents](#contents)

## What velocity means

Speed, direction, frames of reference and the closing rate.

![Slide 4: Velocity is speed plus direction](slides/Phase_06_04_Vector.webp)

![Slide 5: A parked car seems to come toward us](slides/Phase_06_05_Apparent.webp)

![Slide 6: From a pixel to a fixed point in the world](slides/Phase_06_06_Frames.webp)

![Slide 7: Forward and left, as seen by our own heading](slides/Phase_06_07_Yaw.webp)

![Slide 8: Closing rate: how fast does the gap shrink?](slides/Phase_06_08_Closing.webp)

![Slide 9: Five quick situations](slides/Phase_06_09_Four.webp)

[Back to contents](#contents)

## Why it is hard

Why small position errors become large speed errors.

![Slide 10: Two small position errors make one large speed error](slides/Phase_06_10_Finite.webp)

![Slide 11: The rule behind it: noise over time](slides/Phase_06_11_Noise.webp)

![Slide 12: Real data: a parked car that will not stand still](slides/Phase_06_12_Parked.webp)

![Slide 13: Four more ways to be fooled](slides/Phase_06_13_Traps.webp)

[Back to contents](#contents)

## Rules of the experiment

What counts as the true speed, and how the tests are kept fair.

![Slide 14: Where does the true velocity come from?](slides/Phase_06_14_Reference.webp)

![Slide 15: Which sightings can be graded?](slides/Phase_06_15_Funnel.webp)

![Slide 16: How large is the mistake? Compare the arrows](slides/Phase_06_16_Metric.webp)

![Slide 17: Split by recording, not by picture](slides/Phase_06_17_Split.webp)

[Back to contents](#contents)

## Classical estimators

Simple methods, from "nothing moves" to the Kalman filter.

![Slide 18: The opponent to beat: 'nothing moves'](slides/Phase_06_18_Zero.webp)

![Slide 19: Smoothing 1: do not believe the last jump completely](slides/Phase_06_19_Ema.webp)

![Slide 20: Smoothing 2: lay a straight line through all points](slides/Phase_06_20_Wls.webp)

![Slide 21: Smoothing 3: the Kalman filter, now in meters](slides/Phase_06_21_Kalman.webp)

![Slide 22: A small success that did not survive](slides/Phase_06_22_Pilot.webp)

![Slide 23: The filter is good for one group and terrible for the other](slides/Phase_06_23_Groups.webp)

![Slide 24: A switch: moving or parked?](slides/Phase_06_24_Gate.webp)

![Slide 25: The switch was not enough](slides/Phase_06_25_Gate_Fail.webp)

[Back to contents](#contents)

## A learned estimator

The clues and the decision trees behind the learned model.

![Slide 26: Clue 1: the size of the box](slides/Phase_06_26_Size.webp)

![Slide 27: Clue 2: is the car where a parked car would be?](slides/Phase_06_27_Bearing.webp)

![Slide 28: All 46 clues at a glance](slides/Phase_06_28_Features.webp)

![Slide 29: A decision tree asks simple questions](slides/Phase_06_29_Tree.webp)

![Slide 30: Boosting: every new tree repairs what is left](slides/Phase_06_30_Boost.webp)

![Slide 31: Choosing a model without peeking](slides/Phase_06_31_Cv.webp)

![Slide 32: Four learners compete](slides/Phase_06_32_Compare.webp)

![Slide 33: The development check](slides/Phase_06_33_Dev.webp)

[Back to contents](#contents)

## Results

What the learned model achieved, for whom, and where it fails.

![Slide 34: The final test](slides/Phase_06_34_Final.webp)

![Slide 35: Who benefits?](slides/Phase_06_35_Subgroup.webp)

![Slide 36: Every test row in one picture](slides/Phase_06_36_Scatter.webp)

![Slide 37: One car over twenty seconds](slides/Phase_06_37_One.webp)

![Slide 38: Passed all four rules, with a warning](slides/Phase_06_38_Gates.webp)

![Slide 39: Distance, class and swapped names](slides/Phase_06_39_Splits.webp)

![Slide 40: Look at a failure: the distant car](slides/Phase_06_40_Failure.webp)

![Slide 41: Six times more training scenes](slides/Phase_06_41_Scale.webp)

![Slide 42: The median is wonderful, the tail is not](slides/Phase_06_42_Tail.webp)

[Back to contents](#contents)

## Limits and hand-off

What worked, what failed, and what the next phases receive.

![Slide 43: Can velocity carry a hidden car forward?](slides/Phase_06_43_Gap.webp)

![Slide 44: What worked, what failed, and why](slides/Phase_06_44_Worked_Failed.webp)

![Slide 45: Limits you should be able to name](slides/Phase_06_45_Limits.webp)

![Slide 46: Check your understanding](slides/Phase_06_46_Check.webp)

![Slide 47: What Phase 6 hands to the next phases](slides/Phase_06_47_Handoff.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what is useful to look up, and what the slides do not cover or explain only in passing.

### Closing rate by hand

With the relative position $`\mathbf r`$ and the relative velocity $`\mathbf v`$, the closing rate is

```math
c=-\frac{\mathbf r^\top\mathbf v}{\lVert\mathbf r\rVert}
```

A positive value means that the gap shrinks. *Example:* a car is 20 m ahead, r = (20, 0) m, and moves with v = (−5, 2) m/s relative to us. The closing rate is 5 m/s, although the relative speed is √29 ≈ 5.4 m/s. A closing rate alone does not say when, or whether, two cars will meet.

### Velocity error by hand

The true velocity is (−4, 1) m/s, the estimate is (−3, 3) m/s. The error is √(1² + 2²) ≈ 2.24 m/s. If the car is straight ahead, the closing rate is wrong by only 1 m/s. So a good closing rate does not prove a good sideways speed.

### Rules to remember

- **Longer time windows are calmer, but slower.** They reduce noise and react later when a car brakes.
- **Only the past counts.** A method that also uses later images can look better, but cannot run in a car.
- **Movement in the image is not movement in the world.** Our own driving and turning also shift every object.
- **Always include "nothing moves".** It is hard to beat when many cars are parked.
- **Never mix the tests.** The results on 25 scenes and on 58 scenes come from different data.

### Practice questions

1. Why does velocity noise grow as the sample interval shrinks?
2. If a stationary world object moves in the camera frame, what could cause that motion?
3. For $\mathbf r=(0,10)$ m and $\mathbf v_{rel}=(3,-2)$ m/s, calculate $c$.
4. Explain why a future-aware smoother cannot be used as a causal runtime estimator.
5. What is the difference between HGB velocity estimation and CV-HGB forecasting?
6. Why must we compare moving and stationary subgroups?

<details>
<summary><b>Show the answers</b></summary>

1. Position differences are divided by time; noise variance scales with inverse interval squared for independent noise.
2. Ego translation/rotation, depth or measurement error; image-space movement alone is not world motion.
3. $c=-(0\cdot3+10\cdot(-2))/10=2$ m/s.
4. It accesses observations unavailable at the inference anchor, creating leakage.
5. HGB estimates velocity; CV-HGB extrapolates an anchor using constant velocity for future positions.
6. Zero predictions may do well on stationary targets, while a learned estimator can hallucinate movement; overall mixtures can hide these effects.

</details>

### Where to find the evidence

- [Report pp. 12–21](Technical_Report.pdf#page=12): vector/closing definitions, zero and Kalman controls.
- [Report pp. 39–47](Technical_Report.pdf#page=39): velocity features and HGB.
- [Report pp. 90–95](Technical_Report.pdf#page=90): expanded training/confirmation.
- [Report pp. 104–116](Technical_Report.pdf#page=104): scaling results/closeout.
- [Phase 11 pp. 18–19](../phase-11/Technical_Report.pdf#page=18): matched velocity ablation.
- [AB05 register](../phase-11/evidence/selected_controlled_ablation_register.csv).

### Image credits

- **nuScenes** (slides 1 and 40): H. Caesar et al., [nuScenes: A multimodal dataset for autonomous driving](https://arxiv.org/abs/1903.11027), published under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The images were cropped, scaled and combined with DriveScene results. They stay under the same license.
