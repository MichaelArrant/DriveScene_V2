# Phase 03 study guide: Occupancy evidence

Which ground around the car is free, which is occupied, and where do we simply not know?

**[Overview](#overview)** · **[All 47 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_03_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 3 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test whether camera evidence can be combined into a top-down map that keeps "unknown" separate from "free".

**Pipeline relationship.**

- **Builds on:** Road labels from [Phase 1](../phase-01/Study_Guide.md), distances from [Phase 2](../phase-02/Study_Guide.md), object boxes from a detector (YOLOv8m) and the camera calibration.
- **Provides:** A map of the current moment. [Phase 5](../phase-05/Study_Guide.md) shows it together with remembered road users, and [Phase 9](../phase-09/Study_Guide.md) tests it in a simulator. The map has no memory of individual cars; that starts with [Phase 4](../phase-04/Study_Guide.md).

**Methodology.** The map uses geometry and fixed rules, without any training of its own. A cell is called free only if its point is labeled as road, lies near the ground and is outside every detected object. The rules were frozen and then tested once on 146 unseen nuScenes scenes (5,857 images).

**Key findings.**

| Test on 146 unseen scenes | Result |
|---|---|
| Known free cells that the map found | **61.1%** |
| Known occupied cells that the map found | **22.0%** |
| Known occupied cells wrongly called free | 5.6% |
| Known free cells wrongly called occupied | 0.8% |

Using many points on each vehicle instead of one raised the share of occupied cells found from 0.5% to 22.4%, averaged over images.

**Limitations.** More than three quarters of the known occupied cells are still missing. Within 10 m of the car, almost one in five occupied cells is wrongly called free. The reference itself says nothing about 96% of the cells. "Free" is evidence, not a promise that driving there is safe.

New to the topic? Read the slides in order. They start from the basics and explain every term.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–3 | Why a car needs a map of free and occupied ground. |
| [The grid](#the-grid) | 4–9 | How the top-down map is built and tested. |
| [Evidence for free space](#evidence-for-free-space) | 10–17 | Which rules must be met before a cell is called free. |
| [Evidence for occupied space](#evidence-for-occupied-space) | 18–24 | How detected vehicles get onto the map. |
| [Combining evidence](#combining-evidence) | 25–29 | What happens when the evidence disagrees, and whether the previous image helps. |
| [Scoring with incomplete truth](#scoring-with-incomplete-truth) | 30–34 | How to score a map when most of the truth is unknown. |
| [Results and causes](#results-and-causes) | 35–39 | What the frozen map achieved, and why cells are missing. |
| [Reading the maps](#reading-the-maps) | 40–44 | Three real cases, step by step. |
| [Limits and hand-off](#limits-and-hand-off) | 45–47 | What worked, what failed, and what the next phases receive. |
| [Quick reference](#quick-reference) | | Formulas, worked examples, practice questions and report pages |

## Getting oriented

Why a car needs a map of free and occupied ground.

![Slide 1: Where can the car actually go?](slides/Phase_03_01_Purpose.webp)

![Slide 2: The route through this tutorial](slides/Phase_03_02_Roadmap.webp)

![Slide 3: The whole pipeline on one page](slides/Phase_03_03_Pipeline.webp)

[Back to contents](#contents)

## The grid

How the top-down map is built and tested.

![Slide 4: A bird's-eye-view grid: graph paper on the road](slides/Phase_03_04_The_Grid.webp)

![Slide 5: Three labels, and what each one promises](slides/Phase_03_05_States.webp)

![Slide 6: From one pixel to a point in the car's frame](slides/Phase_03_06_Pixel_To_Ego.webp)

![Slide 7: From meters to a cell](slides/Phase_03_07_To_Cell.webp)

![Slide 8: Testing the grid before trusting any result](slides/Phase_03_08_Grid_Test.webp)

![Slide 9: Before any network runs: cells the camera can never see](slides/Phase_03_09_Coverage.webp)

[Back to contents](#contents)

## Evidence for free space

Which rules must be met before a cell is called free.

![Slide 10: Idea 1: road lies at height zero](slides/Phase_03_10_Height_Idea.webp)

![Slide 11: A depth error lifts or buries the road](slides/Phase_03_11_Height_Error.webp)

![Slide 12: How thick should the height band be?](slides/Phase_03_12_Height_Sweep.webp)

![Slide 13: What does the height rule get wrong?](slides/Phase_03_13_Contact_Errors.webp)

![Slide 14: Idea 2: also ask Phase 1 whether the pixel is road](slides/Phase_03_14_Semantic_Gate.webp)

![Slide 15: Did the second opinion help?](slides/Phase_03_15_Semantic_Result.webp)

![Slide 16: Idea 3: remove everything inside detected objects](slides/Phase_03_16_Veto.webp)

![Slide 17: Follow five pixels through the free-space rules](slides/Phase_03_17_Five_Pixels.webp)

[Back to contents](#contents)

## Evidence for occupied space

How detected vehicles get onto the map.

![Slide 18: Placing vehicles: start from an object detector](slides/Phase_03_18_Yolo.webp)

![Slide 19: First attempt: one depth, one cell](slides/Phase_03_19_Single_Point.webp)

![Slide 20: A tempting shortcut that did not work](slides/Phase_03_20_Ground_Contact.webp)

![Slide 21: Second attempt: use many pixels of the vehicle](slides/Phase_03_21_Surface_Rule.webp)

![Slide 22: The gain: from half a percent to twenty-two](slides/Phase_03_22_Surface_Gain.webp)

![Slide 23: Visible surface against full footprint](slides/Phase_03_23_Surface_Footprint.webp)

![Slide 24: The trap: worse depth can score higher](slides/Phase_03_24_Noise_Trap.webp)

[Back to contents](#contents)

## Combining evidence

What happens when the evidence disagrees, and whether the previous image helps.

![Slide 25: When the two witnesses disagree](slides/Phase_03_25_Arbitration.webp)

![Slide 26: Build one small map by hand](slides/Phase_03_26_By_Hand.webp)

![Slide 27: Using the previous frame requires undoing our own motion](slides/Phase_03_27_Ego_Motion.webp)

![Slide 28: Four ways to use memory](slides/Phase_03_28_Temporal_Policies.webp)

![Slide 29: More memory, more coverage, more danger](slides/Phase_03_29_Temporal_Results.webp)

[Back to contents](#contents)

## Scoring with incomplete truth

How to score a map when most of the truth is unknown.

![Slide 30: Where does the 'correct' map come from?](slides/Phase_03_30_Reference.webp)

![Slide 31: 96% of the reference is silence](slides/Phase_03_31_Silence.webp)

![Slide 32: The six numbers, counted by hand](slides/Phase_03_32_Metrics.webp)

![Slide 33: Averaging frames or averaging cells?](slides/Phase_03_33_Macro_Micro.webp)

![Slide 34: Develop on 81 frames, judge on 5,857](slides/Phase_03_34_Protocol.webp)

[Back to contents](#contents)

## Results and causes

What the frozen map achieved, and why cells are missing.

![Slide 35: The headline: cautious, honest and incomplete](slides/Phase_03_35_Headline.webp)

![Slide 36: Distance changes everything](slides/Phase_03_36_By_Range.webp)

![Slide 37: 98% precision sounds perfect. Read the fine print.](slides/Phase_03_37_Precision_Trap.webp)

![Slide 38: Why are occupied cells missed? Remove one suspect at a time](slides/Phase_03_38_Root_Cause.webp)

![Slide 39: Half of the visible objects have no matching box](slides/Phase_03_39_Detection.webp)

[Back to contents](#contents)

## Reading the maps

Three real cases, step by step.

![Slide 40: Case 1, inputs: a night street in Singapore](slides/Phase_03_40_Case1_Inputs.webp)

![Slide 41: Case 1, maps: what matches and what does not](slides/Phase_03_41_Case1_Maps.webp)

![Slide 42: Why is most of the map gray?](slides/Phase_03_42_Why_Gray.webp)

![Slide 43: Case 2: the dangerous error up close](slides/Phase_03_43_Case2.webp)

![Slide 44: Case 3: vehicles that never reached the map](slides/Phase_03_44_Case3.webp)

[Back to contents](#contents)

## Limits and hand-off

What worked, what failed, and what the next phases receive.

![Slide 45: What worked, what failed, and why](slides/Phase_03_45_Worked_Failed.webp)

![Slide 46: Check your understanding](slides/Phase_03_46_Check.webp)

![Slide 47: What Phase 3 hands to the next phases](slides/Phase_03_47_Handoff.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what is useful to look up, and what the slides do not cover or explain only in passing.

### What a ray can tell

A line of sight that ends on a surface suggests that the space in front of it is free. The surface itself is evidence for "occupied". Everything behind it was not observed, so it stays unknown.

### Scores by hand

*Example with invented numbers:* the reference knows 100 occupied cells. The map calls 30 of them occupied, 10 free and 60 unknown.

- **Occupied cells found:** 30 / 100 = 30%.
- **Wrongly called free (false-FREE):** 10 / 100 = 10%. The base is the *known occupied* cells, not all cells that were called free.

If a guard turns the 10 wrong free cells into unknown, false-FREE falls to 0%. But the map has not found one more occupied cell. A map that calls everything unknown would also reach 0%, and would be useless.

### Move the old map before using it

A pole is 10 m ahead. Our car drives 2 m forward. The pole now belongs at 8 m. Copying the old cell without this step creates an error of 2 m.

### Background: adding up evidence over time

Many robot maps add evidence in the form of log odds:

```math
\ell_t(c)=\ell_{t-1}(c)+\log\frac{p(c\mid z_t)}{1-p(c\mid z_t)}-\ell_0(c)
```

Here $`c`$ is a cell, $`z_t`$ the new measurement and $`\ell=\log(p/(1-p))`$. DriveScene does **not** work this way. Its map uses rules and is not a calibrated probability map.

### Practice questions

1. Why should a ray behind an opaque obstacle be UNKNOWN?
2. In the example, what changes if 10 UNKNOWN cells become correct OCC?
3. Why is 99% cell accuracy on a mostly empty grid potentially meaningless?
4. Explain why temporal fusion must align coordinate frames and account for motion.
5. Does a low false-FREE value prove that a useful free-space map exists?

<details>
<summary><b>Show the answers</b></summary>

1. There is no direct measurement behind the obstacle; unobserved is not empty.
2. OCC recall rises to 40%; false-FREE stays 10%. UNKNOWN falls to 50%.
3. Dominant classes or unsupported cells can mask missing actors; evaluate per-class supported denominators.
4. Ego motion changes the sensor frame; dynamic actor positions change even in world coordinates. Carry introduces stale evidence.
5. No. A map declaring everything UNKNOWN could score zero false-FREE while providing no usable free-space coverage.

</details>

### Where to find the evidence

- [Report pp. 7–10](Technical_Report.pdf#page=7): evidence representation and surface support.
- [Report pp. 11–15](Technical_Report.pdf#page=11): UNKNOWN/FREE/OCCUPIED, ego motion, reference semantics.
- [Report pp. 18–23](Technical_Report.pdf#page=18): false-FREE and occupied results.
- [Phase 11 pp. 13–15](../phase-11/Technical_Report.pdf#page=13): matched surface and carry analysis.
- [AB02 register](../phase-11/evidence/selected_controlled_ablation_register.csv).

### Image credits

- **nuScenes** (camera images and maps on slides 1, 8, 18 and 40–44): H. Caesar et al., [nuScenes: A multimodal dataset for autonomous driving](https://arxiv.org/abs/1903.11027), published under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The images were cropped, scaled and combined with DriveScene results. They stay under the same license.
