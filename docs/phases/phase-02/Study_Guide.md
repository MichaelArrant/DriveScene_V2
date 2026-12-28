# Phase 02 study guide: Metric geometry and depth

How far away is each thing that the camera sees, in meters?

**[Overview](#overview)** · **[All 47 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_02_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 2 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test whether a single camera image can be turned into distances in meters, and measure how wrong those distances are.

**Pipeline relationship.**

- **Builds on:** The raw camera image, the known camera calibration and a public depth model. It does not need the result of Phase 1.
- **Provides:** Distances for [Phase 3](../phase-03/Study_Guide.md), which combines them with road labels, detected objects and calibration to build a map. [Phase 5](../phase-05/Study_Guide.md) and [Phase 6](../phase-06/Study_Guide.md) use them to place road users in the world. Depth alone does not describe the scene.

**Methodology.** The public model Depth Anything V2 was adapted to street scenes by retraining only its last part. Laser measurements (LiDAR) served for training and checking, never as an input. Two nuScenes scenes were kept back and used once for the final test.

**Key findings.**

| Final test on two unseen scenes, 212,778 laser points | Before | After |
|---|---|---|
| Average depth error | 4.71 m | **2.86 m** (39% lower) |
| Median depth error | 3.26 m | **0.67 m** |
| Average error if every distance range counts equally | 8.12 m | 6.94 m |

Most of the gain is close to the car.

**Limitations.** The adapted model became worse between 40 and 60 m: 9.9 m error before, 11.0 m after. The final test has only two scenes from one dataset and one camera setup. The result does not transfer to another camera without a new check.

New to the topic? Read the slides in order. They start from the basics and explain every term.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–3 | Why pixels are not meters, and how Phase 2 closes the gap. |
| [The camera](#the-camera) | 4–10 | How a point in the world becomes a pixel, and how to go back. |
| [Coordinate frames](#coordinate-frames) | 11–14 | How positions move between camera, car and world. |
| [Depth from a network](#depth-from-a-network) | 15–18 | What a depth network can and cannot know from one image. |
| [Checking against LiDAR](#checking-against-lidar) | 19–23 | How laser points show the size of the error. |
| [Fixing the scale](#fixing-the-scale) | 24–34 | Three attempts to correct the distances, and the final test. |
| [From depth to objects](#from-depth-to-objects) | 35–39 | From a depth image to the position of a vehicle. |
| [Reading the gallery](#reading-the-gallery) | 40–43 | How to read the figures in the Phase 2 gallery. |
| [Limits and hand-off](#limits-and-hand-off) | 44–47 | What worked, what failed, and what Phase 3 receives. |
| [Quick reference](#quick-reference) | | Formulas, worked examples, practice questions and report pages |

## Getting oriented

Why pixels are not meters, and how Phase 2 closes the gap.

![Slide 1: How far away is that car?](slides/Phase_02_01_Purpose.webp)

![Slide 2: The route through this tutorial](slides/Phase_02_02_Roadmap.webp)

![Slide 3: Two answers are combined: direction and distance](slides/Phase_02_03_Pipeline.webp)

[Back to contents](#contents)

## The camera

How a point in the world becomes a pixel, and how to go back.

![Slide 4: A pinhole camera is a machine for similar triangles](slides/Phase_02_04_Pinhole.webp)

![Slide 5: Camera axes: X right, Y down, Z forward](slides/Phase_02_05_Camera_Axes.webp)

![Slide 6: From a 3D point to a pixel](slides/Phase_02_06_Projection.webp)

![Slide 7: Zoom: the camera axis does not hit the image center](slides/Phase_02_07_Principal.webp)

![Slide 8: Backprojection: run the formula in reverse](slides/Phase_02_08_Backprojection.webp)

![Slide 9: One pixel, endless possible depths](slides/Phase_02_09_Ambiguity.webp)

![Slide 10: Depth errors grow into position errors](slides/Phase_02_10_Error_Growth.webp)

[Back to contents](#contents)

## Coordinate frames

How positions move between camera, car and world.

![Slide 11: Four frames, one physical point](slides/Phase_02_11_Frames.webp)

![Slide 12: A rigid transform is a turn plus a shift](slides/Phase_02_12_Rigid.webp)

![Slide 13: Checking our geometry against the official toolkit](slides/Phase_02_13_Transform_Check.webp)

![Slide 14: LiDAR and camera do not fire at the same instant](slides/Phase_02_14_Timing.webp)

[Back to contents](#contents)

## Depth from a network

What a depth network can and cannot know from one image.

![Slide 15: Relative depth: only the order is meaningful](slides/Phase_02_15_Relative.webp)

![Slide 16: How good is the ordering across many frames?](slides/Phase_02_16_Ordering.webp)

![Slide 17: Inside Depth Anything V2 Metric](slides/Phase_02_17_Architecture.webp)

![Slide 18: Reading a metric depth image](slides/Phase_02_18_Read_Depth.webp)

[Back to contents](#contents)

## Checking against LiDAR

How laser points show the size of the error.

![Slide 19: The reference: laser points painted on the photo](slides/Phase_02_19_Lidar.webp)

![Slide 20: Four error numbers, computed by hand](slides/Phase_02_20_Metrics.webp)

![Slide 21: First metric test: every dot is one laser point](slides/Phase_02_21_Scatter_First.webp)

![Slide 22: Scenes, not frames, must be kept apart](slides/Phase_02_22_Splits.webp)

![Slide 23: The downloaded model on eight development scenes](slides/Phase_02_23_Zeroshot.webp)

[Back to contents](#contents)

## Fixing the scale

Three attempts to correct the distances, and the final test.

![Slide 24: Attempt 1: multiply everything by one number](slides/Phase_02_24_Global_Cal.webp)

![Slide 25: Why one number cannot work: the sign flips](slides/Phase_02_25_Signed_Bias.webp)

![Slide 26: Attempt 2: bend the ruler with a monotonic curve](slides/Phase_02_26_Monotonic.webp)

![Slide 27: Attempt 3: let the network relearn meters](slides/Phase_02_27_Supervision.webp)

![Slide 28: The training loss works with ratios](slides/Phase_02_28_Silog.webp)

![Slide 29: DriveScene's change: each distance range gets one vote](slides/Phase_02_29_Balancing.webp)

![Slide 30: What was trained, exactly](slides/Phase_02_30_Training_Setup.webp)

![Slide 31: Two runs, three epochs each: watch the far range](slides/Phase_02_31_Training_Curves.webp)

![Slide 32: Choosing the model: average the ranges, not the points](slides/Phase_02_32_Selection.webp)

![Slide 33: The one-time test on unseen scenes](slides/Phase_02_33_Holdout.webp)

![Slide 34: What does a 2.9 m average really mean?](slides/Phase_02_34_Meaning.webp)

[Back to contents](#contents)

## From depth to objects

From a depth image to the position of a vehicle.

![Slide 35: From a depth image to one position per vehicle](slides/Phase_02_35_Object_Xyz.webp)

![Slide 36: 336 vehicles: sideways good, forward poor](slides/Phase_02_36_Object_Results.webp)

![Slide 37: An oracle test: which ingredient is to blame?](slides/Phase_02_37_Oracle.webp)

![Slide 38: Would a different sampling rule help?](slides/Phase_02_38_Sampling.webp)

![Slide 39: Surface is not center](slides/Phase_02_39_Surface_Center.webp)

[Back to contents](#contents)

## Reading the gallery

How to read the figures in the Phase 2 gallery.

![Slide 40: The six-panel figures, panel by panel](slides/Phase_02_40_Six_Panels.webp)

![Slide 41: Zoom on panel F: the top view](slides/Phase_02_41_Zoom_Top.webp)

![Slide 42: A good overlay can hide a bad distance](slides/Phase_02_42_Overlay_Hides.webp)

![Slide 43: Six examples side by side: the error is not a constant](slides/Phase_02_43_Six_Cases.webp)

[Back to contents](#contents)

## Limits and hand-off

What worked, what failed, and what Phase 3 receives.

![Slide 44: What worked, what failed, and why](slides/Phase_02_44_Worked_Failed.webp)

![Slide 45: What Phase 2 does not claim](slides/Phase_02_45_Limits.webp)

![Slide 46: Check your understanding](slides/Phase_02_46_Check.webp)

![Slide 47: What Phase 3 receives](slides/Phase_02_47_Handoff.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what is useful to look up, and what the slides do not cover or explain only in passing.

### From a pixel to a point

```math
X=\frac{(u-c_x)\,Z}{f_x},\qquad Y=\frac{(v-c_y)\,Z}{f_y}
```

*Example with invented numbers:* focal lengths $`f_x=f_y=800`$ pixels, image center $`c_x=640`$, $`c_y=360`$. The pixel (800, 440) has a depth of 10 m. Then X = 160 · 10 / 800 = 2 m and Y = 80 · 10 / 800 = 1 m.

- **Depth is not distance.** Depth $`Z`$ is measured along the camera axis. The straight distance to this point is √(2² + 1² + 10²) ≈ 10.25 m.
- **A depth error scales everything.** If the depth is 20% too large, X, Y and Z are all 20% too large.

### Changing the frame, and going back

```math
\mathbf p_r=R\,\mathbf p_c+\mathbf t,\qquad \mathbf p_c=R^\top(\mathbf p_r-\mathbf t)
```

Always note the direction of a transform. Using the wrong one can place objects behind the car.

### Two averages, two answers

*Example with invented numbers:* 900 near points have an error of 1 m, and 100 far points have an error of 9 m.

| Average | Calculation | What it answers |
|---|---|---|
| Every point counts equally | (900 · 1 + 100 · 9) / 1,000 = 1.8 m | How wrong is a typical measured point? |
| Every distance range counts equally | (1 + 9) / 2 = 5 m | How wrong is the model across all distances? |

Both are correct. Report both, because the first one can hide a problem far away.

### Check what a depth model puts out

A model can return depth, one divided by depth (inverse depth), or only an order from near to far. A correction that fits one of these is wrong for the others.

### Practice questions

1. What do camera intrinsics describe versus extrinsics?
2. Back-project pixel $(720,360)$ at $Z=8$ m for the camera in the worked example.
3. Why is a monocular relative signal not a metric depth estimate?
4. Why would RMSE increase even when MAE falls?
5. Which evaluation aggregation answers "what is the error for the most typical supported point" and which exposes equal range-bin performance?

<details>
<summary><b>Show the answers</b></summary>

1. Intrinsics model image projection; extrinsics model rigid transform between coordinate frames.
2. $(0.8,0,8)$ m in the camera frame.
3. Scale and projection ambiguities; reference calibration and output convention are necessary.
4. Fewer but larger outliers can dominate squared errors.
5. Point-weighted versus equal-bin. Report both, plus support and range-specific results.

</details>

### Where to find the evidence

- [Report pp. 5–7](Technical_Report.pdf#page=5): camera intrinsics and projection.
- [Report pp. 10–14](Technical_Report.pdf#page=10): relative depth, transforms and projected LiDAR.
- [Report pp. 18–21](Technical_Report.pdf#page=18): calibration.
- [Report pp. 25–29](Technical_Report.pdf#page=25): range/MAE results.
- [Phase 11 pp. 11–13](../phase-11/Technical_Report.pdf#page=11): paired depth contrast and aggregation.
- [AB01 register](../phase-11/evidence/selected_controlled_ablation_register.csv).

### Image credits

- **nuScenes** (slides 1, 7, 13, 15, 18, 19 and 40–43): H. Caesar et al., [nuScenes: A multimodal dataset for autonomous driving](https://arxiv.org/abs/1903.11027), published under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The images were cropped, scaled and combined with DriveScene results. They stay under the same license.
