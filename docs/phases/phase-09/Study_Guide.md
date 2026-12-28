# Phase 09 study guide: Simulation transfer

Does the system still work in a world it has never seen, where the truth is known exactly?

**[Overview](#overview)** · **[All 49 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_09_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 9 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test the frozen components of the earlier phases under controlled and dangerous situations, and find out which part fails first.

**Pipeline relationship.**

- **Builds on:** All components from [Phase 1](../phase-01/Study_Guide.md) to [Phase 8](../phase-08/Study_Guide.md), unchanged.
- **Provides:** Evidence about where the chain breaks. [Phase 10](../phase-10/Study_Guide.md) continues with real videos and uses the original system, because the repair tested here was not approved. [Phase 11](../phase-11/Study_Guide.md) includes the corrected results.

**Methodology.** The CARLA simulator produced pairs of episodes: one with a challenge, such as a car cutting in, and one without. After a first exam with 80 episodes, a small network was trained to repair the distances. It was tested on 80 new episodes, with limits fixed in advance.

**Key findings.**

| Second exam: 80 new episodes | Before the repair | After the repair |
|---|---|---|
| Average depth error | 6.96 m | **5.49 m** |
| Median position error of found objects | 12.8 m | **1.0 m** |
| Object surface wrongly called free (limit 2%) | **6.5%** | 18.1% |

An extra guard reduced the last value to 10.6%, still above the limit. Neither the repair nor the guard was adopted. In the first exam, the unchanged system found 96% of the objects in the image, but half of them were placed more than 11 m wrong.

**Limitations.** A simulator is not a real road, and both exams used the same simulated towns. DriveScene only watched and never controlled the car. The exact reason why far distances became worse was not proven.

New to the topic? Read the slides in order. They start from the basics and explain every term.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–3 | Why the whole system goes on a test bench. |
| [A world with known truth](#a-world-with-known-truth) | 4–9 | How the simulator creates controlled situations with exact answers. |
| [The first exam](#the-first-exam) | 10–17 | How the unchanged system performed. |
| [Finding the cause](#finding-the-cause) | 18–23 | Which part is to blame, found by replacing one part at a time. |
| [A repair](#a-repair) | 24–28 | A small network that corrects the distances, and the rules it must meet. |
| [The second exam](#the-second-exam) | 29–39 | Whether the repair works on 80 new episodes. |
| [Consequences](#consequences) | 40–45 | What the repair changes for forecasts, regions and warnings. |
| [Limits and hand-off](#limits-and-hand-off) | 46–49 | What worked, what failed, and what Phase 10 receives. |
| [Quick reference](#quick-reference) | | Formulas, worked examples, practice questions and report pages |

## Getting oriented

Why the whole system goes on a test bench.

![Slide 1: Found the car, but where is the road?](slides/Phase_09_01_Purpose.webp)

![Slide 2: The route through this tutorial](slides/Phase_09_02_Roadmap.webp)

![Slide 3: The whole system on the test bench](slides/Phase_09_03_Pipeline.webp)

[Back to contents](#contents)

## A world with known truth

How the simulator creates controlled situations with exact answers.

![Slide 4: Why use a simulator at all?](slides/Phase_09_04_Whysim.webp)

![Slide 5: One situation, twice: challenge and control](slides/Phase_09_05_Pairs.webp)

![Slide 6: Five kinds of situations](slides/Phase_09_06_Families.webp)

![Slide 7: Three clocks](slides/Phase_09_07_Clocks.webp)

![Slide 8: First test the tester](slides/Phase_09_08_Convention.webp)

![Slide 9: What does the reference know, and what not?](slides/Phase_09_09_Refmap.webp)

[Back to contents](#contents)

## The first exam

How the unchanged system performed.

![Slide 10: Practice, exam, second exam](slides/Phase_09_10_Cohorts.webp)

![Slide 11: The plan failed once, and was repaired in time](slides/Phase_09_11_Revision.webp)

![Slide 12: The result: good eyes, bad sense of distance](slides/Phase_09_12_Baseline.webp)

![Slide 13: What the failure looks like](slides/Phase_09_13_Frame802.webp)

![Slide 14: Two averages, two opinions](slides/Phase_09_14_Maermse.webp)

![Slide 15: Three questions to a map](slides/Phase_09_15_Threeq.webp)

![Slide 16: A car fills the image, and nobody sees it](slides/Phase_09_16_Missed.webp)

![Slide 17: Tracking: a score below zero](slides/Phase_09_17_Mota.webp)

[Back to contents](#contents)

## Finding the cause

Which part is to blame, found by replacing one part at a time.

![Slide 18: The trick: give one part the right answer](slides/Phase_09_18_Oracle.webp)

![Slide 19: Depth is the main cause, but not the only one](slides/Phase_09_19_Factorial.webp)

![Slide 20: Four simple corrections, four compromises](slides/Phase_09_20_Simple.webp)

![Slide 21: The wrong forecaster wins](slides/Phase_09_21_Paradox.webp)

![Slide 22: Two errors can cancel each other](slides/Phase_09_22_Cancel.webp)

![Slide 23: Swap the start, swap the speed](slides/Phase_09_23_Swap.webp)

[Back to contents](#contents)

## A repair

A small network that corrects the distances, and the rules it must meet.

![Slide 24: Do not replace the depth, correct it](slides/Phase_09_24_Factor.webp)

![Slide 25: What the small network gets to see](slides/Phase_09_25_Inputs.webp)

![Slide 26: How mistakes are punished in training](slides/Phase_09_26_Loss.webp)

![Slide 27: Training and choosing](slides/Phase_09_27_Train.webp)

![Slide 28: Four rules, all must be met](slides/Phase_09_28_Rules.webp)

[Back to contents](#contents)

## The second exam

Whether the repair works on 80 new episodes.

![Slide 29: 80 new episodes, and five weak pairs](slides/Phase_09_29_Support.webp)

![Slide 30: Better on average, worse in the extremes](slides/Phase_09_30_Headline.webp)

![Slide 31: Near became good, far became bad](slides/Phase_09_31_Byrange.webp)

![Slide 32: Who votes in the average?](slides/Phase_09_32_Votes.webp)

![Slide 33: The map wakes up, with mistakes](slides/Phase_09_33_Wakes.webp)

![Slide 34: The same image, three maps](slides/Phase_09_34_Map794.webp)

![Slide 35: The cut-in is by far the worst](slides/Phase_09_35_Cutin.webp)

![Slide 36: 98.8% correct, and still dangerous](slides/Phase_09_36_Precision.webp)

![Slide 37: No pair improves in both respects](slides/Phase_09_37_Quadrants.webp)

![Slide 38: How certain is that, with 40 pairs?](slides/Phase_09_38_Boot.webp)

![Slide 39: A guard that takes back doubtful promises](slides/Phase_09_39_Guard.webp)

[Back to contents](#contents)

## Consequences

What the repair changes for forecasts, regions and warnings.

![Slide 40: Forecasts: much closer, not much smarter](slides/Phase_09_40_Forecast.webp)

![Slide 41: 100% coverage: too good to be true](slides/Phase_09_41_Double.webp)

![Slide 42: The regions after the correction](slides/Phase_09_42_Corrected.webp)

![Slide 43: Smaller regions, more false alarms](slides/Phase_09_43_Risk.webp)

![Slide 44: Seen from above: how a false alarm is born](slides/Phase_09_44_Newfp.webp)

![Slide 45: Stress test: what if data are missing?](slides/Phase_09_45_Stress.webp)

[Back to contents](#contents)

## Limits and hand-off

What worked, what failed, and what Phase 10 receives.

![Slide 46: What worked, what failed, and why](slides/Phase_09_46_Worked_Failed.webp)

![Slide 47: What Phase 9 does not claim](slides/Phase_09_47_Limits.webp)

![Slide 48: Check your understanding](slides/Phase_09_48_Check.webp)

![Slide 49: What the next phase receives](slides/Phase_09_49_Handoff.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what is useful to look up, and what the slides do not cover or explain only in passing.

### Did the guard pass?

The base is all visible surface cells of objects. The question is how many of them the map wrongly calls free.

| Version after the repair | Wrongly called free | Limit |
|---|---|---|
| Without a guard | 18.13% | 2% |
| Distance guard | 10.55% | 2% |
| Distance and shadow guard together | 9.00% | 2% |

The distance guard improves the value by 18.13 − 10.55 = 7.58 percentage points, or about 42% of the error. It still fails. The guard can only turn "free" into "unknown". It never finds a missing car.

### Position error and movement error

A forecast error is the start error plus the movement error. With the Kalman forecast in the second exam:

| Average error | Before the repair | After the repair |
|---|---|---|
| Start position | 13.62 m | 3.16 m |
| Position of the forecast (ADE) | 13.08 m | 3.48 m |
| Movement only (ADE) | 1.48 m | 1.51 m |

The forecast is much closer because the car now starts at the right place. The movement itself is not understood better.

### Checking a stored region

If the stored shape $`S`$ already contains the size factor $`q`$, a point is inside when

```math
\sqrt{\mathbf e^\top S^{-1}\mathbf e}\le 1
```

*Example:* a circle with a basic radius of 1 m and q = 2 is stored with a radius of 2 m. An error of 3 m gives 1.5, so the point is outside. Comparing 1.5 with q = 2 would wrongly accept it. This mistake had produced coverage values of 100%. The corrected value after the repair is 97.26%.

### Words to know

- **Oracle:** a test in which one part gets the true answer. It shows which part causes an error. A real car has no such answer.
- **Attrition:** cases that disappear because data are missing. The average of the remaining cases can look good, so always report how many are left.

### Practice questions

1. What is the purpose of an oracle experiment? Why isn't it a deployable model?
2. A candidate improves average depth but doubles far MAE. Why must we avoid selecting it on pooled MAE alone?
3. Recompute the guard improvement in pp and compare to its 2% criterion.
4. Why could a tracking metric be identical after a large metric depth correction?
5. Explain support attrition versus conditional error under missing history.
6. Write correct ellipse membership for scaled $S$. What is wrong with applying $q$ again?

<details>
<summary><b>Show the answers</b></summary>

1. Isolate/bound a contributing failure mechanism using reference information unavailable at runtime.
2. Population imbalance masks high-consequence errors; report range-specific support and frozen gates.
3. −7.58 pp; candidate remains 10.55%, above 2%, so fails.
4. Image-space detection/association inputs and variant may be unchanged.
5. Fewer valid targets remain; average over survivors is not performance on original population.
6. $\sqrt{e^\top S^{-1}e}\le1$; applying scale again tests a different, inflated region.

</details>

### Where to find the evidence

- [Report pp. 9–16](Technical_Report.pdf#page=9): simulation and reference setup.
- [Report pp. 32–33](Technical_Report.pdf#page=32): occupancy and oracle evidence.
- [Report pp. 45–51](Technical_Report.pdf#page=45): motion/uncertainty and membership.
- [Report pp. 81–88](Technical_Report.pdf#page=81): false-FREE and clearance guard.
- [Report pp. 108–114](Technical_Report.pdf#page=108): stress/coverage correction.
- [Phase 11 pp. 23–28](../phase-11/Technical_Report.pdf#page=23): cross-domain geometry and evaluator correction.
- [Phase 9 scientific disposition](../../V2/phase9_scientific_disposition.md) and [AB08 register](../phase-11/evidence/selected_controlled_ablation_register.csv).

### Image credits

- **CARLA simulator** (slides 1, 6, 9, 13, 16, 34, 35 and 44): images made with [CARLA](https://carla.org). Its assets are published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The images were cropped, scaled and combined with DriveScene results.
