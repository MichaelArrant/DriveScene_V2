# Phase 08 study guide: Uncertainty regions

How far can we trust a forecast?

**[Overview](#overview)** · **[All 49 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_08_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 8 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test whether each forecast can get a region that contains the real path in at least 90 of 100 cases, and whether that region is useful as a warning.

**Pipeline relationship.**

- **Builds on:** The forecasts from [Phase 7](../phase-07/Study_Guide.md), which use the velocity from [Phase 6](../phase-06/Study_Guide.md). Phase 8 does not improve them. It measures their errors.
- **Provides:** Frozen regions that [Phase 9](../phase-09/Study_Guide.md) tests under controlled conditions and [Phase 11](../phase-11/Study_Guide.md) reviews. They describe how uncertain a position is, not how likely a collision is.

**Methodology.** The size of the regions was learned from the forecast errors on earlier drives. Circles and ellipses, with and without separate groups for near and far cars, were compared. The chosen version was frozen and then tested on 14 other drives with 7,892 forecasts.

**Key findings.**

| Test on 14 drives, target 90% | Whole path inside the region | Average area |
|---|---|---|
| One circle for all | 94.5% | 1,513 m² |
| One ellipse for all | 94.2% | 743 m² |
| **Ellipse by group (chosen)** | **93.0%** | **607 m²** |

As a warning, the region failed. It caught all 20 real close approaches, but also flagged 56% of the harmless cases.

**Limitations.** A region of 607 m² is about as large as 50 parking spaces, far too large for a useful alarm. The 14 test drives had already been used in an earlier phase. The result is a statement about many cases, not a probability of a collision.

New to the topic? Read the slides in order. They start from the basics and explain every term.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–3 | Why a forecast needs a statement about its uncertainty. |
| [What uncertainty means](#what-uncertainty-means) | 4–8 | The difference between an error and an uncertainty, and how to check a promise. |
| [How sure is the present?](#how-sure-is-the-present) | 9–14 | How far off the measured position is today. |
| [How sure is the future?](#how-sure-is-the-future) | 15–24 | How regions grow over three seconds, and why ellipses beat circles. |
| [Two cars approaching](#two-cars-approaching) | 25–29 | What happens when two cars come closer to each other. |
| [Is our way free?](#is-our-way-free) | 30–34 | Whether a region can tell us that our way is free. |
| [Results](#results) | 35–45 | The test on 14 other drives, and four real cases. |
| [Limits and hand-off](#limits-and-hand-off) | 46–49 | What worked, what failed, and what Phase 9 receives. |
| [Quick reference](#quick-reference) | | Formulas, worked examples, practice questions and report pages |

## Getting oriented

Why a forecast needs a statement about its uncertainty.

![Slide 1: How far can we trust a forecast?](slides/Phase_08_01_Purpose.webp)

![Slide 2: The route through this tutorial](slides/Phase_08_02_Roadmap.webp)

![Slide 3: The whole pipeline on one page](slides/Phase_08_03_Pipeline.webp)

[Back to contents](#contents)

## What uncertainty means

The difference between an error and an uncertainty, and how to check a promise.

![Slide 4: The same forecast can deserve different trust](slides/Phase_08_04_Trust.webp)

![Slide 5: Error and uncertainty are not the same](slides/Phase_08_05_Errunc.webp)

![Slide 6: From past errors to a radius](slides/Phase_08_06_Quant.webp)

![Slide 7: Did the promise hold? Count the hits](slides/Phase_08_07_Coverage.webp)

![Slide 8: Being right is easy if the region is huge](slides/Phase_08_08_Sharp.webp)

[Back to contents](#contents)

## How sure is the present?

How far off the measured position is today.

![Slide 9: Four groups of drives with four jobs](slides/Phase_08_09_Splits.webp)

![Slide 10: How far off is the measured position?](slides/Phase_08_10_Posradius.webp)

![Slide 11: The promise checked on other drives](slides/Phase_08_11_Reliab.webp)

![Slide 12: Near and far need different radii](slides/Phase_08_12_Bygroup.webp)

![Slide 13: What if a group has only few examples?](slides/Phase_08_13_Shrink.webp)

![Slide 14: The built-in uncertainty was too optimistic](slides/Phase_08_14_Proxy.webp)

[Back to contents](#contents)

## How sure is the future?

How regions grow over three seconds, and why ellipses beat circles.

![Slide 15: Two errors work together](slides/Phase_08_15_Grow.webp)

![Slide 16: Errors have a favorite direction](slides/Phase_08_16_Direction.webp)

![Slide 17: An ellipse in three numbers](slides/Phase_08_17_Ellipse.webp)

![Slide 18: Is a point inside the ellipse?](slides/Phase_08_18_Inside.webp)

![Slide 19: The table behind the ellipse](slides/Phase_08_19_Moment.webp)

![Slide 20: Let the table travel three seconds ahead](slides/Phase_08_20_Propagate.webp)

![Slide 21: Six promises at once are harder than one](slides/Phase_08_21_Joint.webp)

![Slide 22: How to set one size for the whole path](slides/Phase_08_22_Maxscore.webp)

![Slide 23: Circle against ellipse, step by step](slides/Phase_08_23_Circell.webp)

![Slide 24: Five candidates, three rules](slides/Phase_08_24_Select.webp)

[Back to contents](#contents)

## Two cars approaching

What happens when two cars come closer to each other.

![Slide 25: Look at the other car as if we stood still](slides/Phase_08_25_Relative.webp)

![Slide 26: Time to contact, the simple way](slides/Phase_08_26_Radial.webp)

![Slide 27: Coming closer does not mean meeting](slides/Phase_08_27_Disk.webp)

![Slide 28: How good are these times in practice?](slides/Phase_08_28_Ttcres.webp)

![Slide 29: What did this chapter teach us?](slides/Phase_08_29_Interim.webp)

[Back to contents](#contents)

## Is our way free?

Whether a region can tell us that our way is free.

![Slide 30: Same place is not enough: same place, same time](slides/Phase_08_30_Sametime.webp)

![Slide 31: Does the region touch our space?](slides/Phase_08_31_Touch.webp)

![Slide 32: Four possible answers, and a fifth](slides/Phase_08_32_Answers.webp)

![Slide 33: Counting right and wrong answers](slides/Phase_08_33_Confusion.webp)

![Slide 34: First look: hopeful and sobering](slides/Phase_08_34_Devlook.webp)

[Back to contents](#contents)

## Results

The test on 14 other drives, and four real cases.

![Slide 35: The big test on other drives](slides/Phase_08_35_Transfer.webp)

![Slide 36: The promise holds on other drives](slides/Phase_08_36_Main.webp)

![Slide 37: For whom does the promise hold?](slides/Phase_08_37_Forwhom.webp)

![Slide 38: Fourteen drives, fourteen results](slides/Phase_08_38_Drives.webp)

![Slide 39: Seven rules: five passed, two failed](slides/Phase_08_39_Gates.webp)

![Slide 40: Is the way free? The sobering numbers](slides/Phase_08_40_Conflict.webp)

![Slide 41: What if the assumed car size changes?](slides/Phase_08_41_Size.webp)

![Slide 42: Case 1: the bus right in front of us](slides/Phase_08_42_Bus.webp)

![Slide 43: Case 2: the forecast is wrong, the region helps](slides/Phase_08_43_Moto.webp)

![Slide 44: Case 3: a false alarm in a traffic jam](slides/Phase_08_44_Night.webp)

![Slide 45: Case 4: free, as far as we can tell](slides/Phase_08_45_Clear.webp)

[Back to contents](#contents)

## Limits and hand-off

What worked, what failed, and what Phase 9 receives.

![Slide 46: What worked, what failed, and why](slides/Phase_08_46_Worked_Failed.webp)

![Slide 47: What Phase 8 does not claim](slides/Phase_08_47_Limits.webp)

![Slide 48: Check your understanding](slides/Phase_08_48_Check.webp)

![Slide 49: What the next phase receives](slides/Phase_08_49_Handoff.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what is useful to look up, and what the slides do not cover or explain only in passing.

### Is a point inside the ellipse?

Let $`\mathbf e`$ be the error, $`B`$ the basic shape and $`q`$ the size factor. The stored shape $`S=q^2B`$ already contains the factor. These two tests mean the same:

```math
\sqrt{\mathbf e^\top B^{-1}\mathbf e}\le q\quad\Longleftrightarrow\quad\sqrt{\mathbf e^\top S^{-1}\mathbf e}\le 1
```

```math
\text{Area}=\pi q^2\sqrt{\det B}=\pi\sqrt{\det S}
```

*Example:* B = diag(4, 1) m² and q = 2 give S = diag(16, 4) m². The half axes are 4 m and 2 m, and the area is 8π ≈ 25.1 m². An error of (3, 1) m gives 9/16 + 1/4 = 0.81, so it is inside. An error of (5, 0) m gives 25/16 = 1.56, so it is outside.

**Never use the factor twice.** Comparing the second test with q instead of 1 would accept the point (5, 0). A scoring program in Phase 9 made this mistake. It was corrected there.

### Two kinds of coverage

- **At one moment:** the share of cases in which the real position is inside the region at, for example, 2 seconds.
- **For the whole path:** the share of cases in which the position is inside at *every* moment. One miss is enough to fail, so this value is usually lower.

### A warning flag by hand

*Example with invented numbers:* a region flags 80 of 100 real conflicts and 160 of 900 harmless cases.

- **Conflicts found:** 80 / 100 = 80%.
- **Flags that are right:** 80 / 240 = 33.3%.
- **Harmless cases flagged:** 160 / 900 = 17.8%.

None of these numbers is the probability of a crash. A larger region finds more conflicts and also raises more false alarms.

### Formula or measured errors?

If errors followed a perfect bell curve, the size of a 90% region could be taken from a formula. Phase 8 sets the size from measured errors instead. Both can fail in a new environment, so the promise must be checked again there.

### Practice questions

1. What are the units of $B,S$ and the quadratic membership score?
2. For $S=\mathrm{diag}(9,1)$ and error $(2,0)$ m, is the point inside?
3. What is the area of that ellipse?
4. Why can 95% coverage be a poor uncertainty estimator?
5. If a 3-step window is covered at steps 1 and 3 but not 2, does it count as joint coverage?
6. Explain why an already-scaled ellipse must use a unit threshold.
7. Why can't a geometric false-positive rate be called probability of a collision?

<details>
<summary><b>Show the answers</b></summary>

1. Matrices are m²; the quadratic score is dimensionless.
2. Yes: 4/9 is less than 1.
3. $3\pi$ m².
4. The region could be excessively large, under-cover a critical subgroup, or be evaluated on exposed/biased support.
5. No.
6. $S=q^2B$ already incorporates the scale; comparing to $q$ again changes the region.
7. The reference is a geometric predicate on available support, not independently observed physical collision outcomes.

</details>

### Where to find the evidence

- [Report pp. 6–12](Technical_Report.pdf#page=6): uncertainty construction and quantiles.
- [Report pp. 22–25](Technical_Report.pdf#page=22): shape, area and joint coverage.
- [Report pp. 35–49](Technical_Report.pdf#page=35): ellipse performance and coverage.
- [Phase 11 pp. 21–22](../phase-11/Technical_Report.pdf#page=21): uncertainty comparison.
- [Phase 11 pp. 27–28](../phase-11/Technical_Report.pdf#page=27): corrected membership derivation.
- [AB07 register](../phase-11/evidence/selected_controlled_ablation_register.csv).

### Image credits

- **nuScenes** (slides 1 and 42–45): H. Caesar et al., [nuScenes: A multimodal dataset for autonomous driving](https://arxiv.org/abs/1903.11027), published under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The images were cropped, scaled and combined with DriveScene results. They stay under the same license.
