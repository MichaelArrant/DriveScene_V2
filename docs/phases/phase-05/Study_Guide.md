# Phase 05 study guide: Persistent state

How should a driving system treat a car that the camera saw a moment ago but does not see now?

**[Overview](#overview)** · **[All 49 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_05_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 5 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test how long the system should remember a road user that is no longer detected, without presenting the memory as a new observation.

**Pipeline relationship.**

- **Builds on:** Named histories from [Phase 4](../phase-04/Study_Guide.md), positions based on the distances from [Phase 2](../phase-02/Study_Guide.md), and the current map from [Phase 3](../phase-03/Study_Guide.md).
- **Provides:** A clear separation between "seen now" and "only remembered". The later phases rely on it: [Phase 6](../phase-06/Study_Guide.md) and [Phase 7](../phase-07/Study_Guide.md) give no speed or forecast to a hidden car. The memory is a separate layer and never changes the map.

**Methodology.** Each tracked road user has its own memory record. When a detection is missing, the record is kept for a limited time and labeled as a *hypothesis*. Two policies were tested on 25 held-out scenes: a fixed time limit, and a small neural network (the learned gate) that decides which hypotheses are worth keeping.

**Key findings.**

| Test on held-out driving scenes | Before | After | What it cost or gained |
|---|---|---|---|
| Memory of 2 seconds instead of 1 second | The missing road user was still remembered in 69.5% of 233 checked cases | In **87.6%** of them | Guesses without support rose from 301 to 555 |
| Learned gate instead of the fixed 2 seconds | 1,505 supported guesses, 2,558 unsupported | **1,401** supported, **1,850** unsupported | Keeps 93.1% of the useful guesses and removes 27.7% of the unsupported ones |

A guess is *supported* when the dataset labels confirm that the road user was still there. The second row also includes gaps that were created on purpose, so the two rows should not be compared with each other.

**Limitations.** A remembered car is a guess, not a confirmed car. The learned gate met its targets on average, but its uncertainty ranges (86.4–96.2% kept, 13.0–34.3% removed) reach below the targets of 90% and 20%. The 25 test scenes also come from only five recordings, and the project had used those recordings before. It is a research result, not a system ready for the road.

New to the topic? Read the slides in order. They start from the basics and explain every term. An *actor* on the slides means a road user such as a car, a cyclist or a pedestrian.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–6 | What Phase 5 is for, which words you need, and what it receives from Phases 1 to 4. |
| [Camera perception](#camera-perception) | 7–10 | How an image becomes road labels and object boxes. |
| [Depth estimation](#depth-estimation) | 11–15 | How the system estimates distance from a single camera image. |
| [Spatial geometry](#spatial-geometry) | 16–23 | How a pixel with a depth becomes a position next to the car, and later a position in the world. |
| [Occupancy grids](#occupancy-grids) | 24–27 | The top-down map and the meaning of free, occupied and unknown. |
| [Cell classification](#cell-classification) | 28–34 | The exact rules that turn sampled pixels into colored map cells. |
| [Reading real maps](#reading-real-maps) | 35–39 | What the green, amber and dark areas in real outputs mean, and what they do not mean. |
| [Persistent state](#persistent-state) | 40–45 | The core of Phase 5: remembering an actor that is no longer detected, and deciding when to let go. |
| [Evaluating memory](#evaluating-memory) | 46–48 | How the memory was tested and what the held-out results show. |
| [Next steps](#next-steps) | 49 | Test yourself, then continue with Phase 6. |
| [Quick reference](#quick-reference) | | Rules, formulas, practice questions and report pages |

## Getting oriented

What Phase 5 is for, which words you need, and what it receives from Phases 1 to 4.

Slide 2 says that the visual lessons for the earlier phases are not published yet. They are now: [Phase 1](../phase-01/DriveScene_V2_Phase_01_Expanded_Visual_Lessons.pdf), [Phase 2](../phase-02/DriveScene_V2_Phase_02_Expanded_Visual_Lessons.pdf), [Phase 3](../phase-03/DriveScene_V2_Phase_03_Expanded_Visual_Lessons.pdf), [Phase 4](../phase-04/DriveScene_V2_Phase_04_Expanded_Visual_Lessons.pdf).

![Slide 1: What should a perception system remember?](slides/Phase_05_01_Purpose_And_Actors.webp)

![Slide 2: What should you know before Phase 5?](slides/Phase_05_02_Prerequisite_Roadmap.webp)

![Slide 3: How the previous phases feed Phase 5](slides/Phase_05_03_Phase_Dependency_Pipeline.webp)

![Slide 4: A video is a sequence of camera frames](slides/Phase_05_04_Video_Frames_And_Time.webp)

![Slide 5: Actors, obstacles and obstacle surfaces](slides/Phase_05_05_Actors_And_Obstacle_Surfaces.webp)

![Slide 6: A detection is not a persistent identity](slides/Phase_05_06_Detection_Versus_Track_ID.webp)

[Back to contents](#contents)

## Camera perception

How an image becomes road labels and object boxes.

![Slide 7: A camera image is a matrix of pixel colors](slides/Phase_05_07_RGB_Pixels.webp)

![Slide 8: Semantic segmentation asks what each pixel is](slides/Phase_05_08_Segmentation_Channels.webp)

![Slide 9: Phase 1: what the trained segmentation model produces](slides/Phase_05_09_Actual_Phase1_Output.webp)

![Slide 10: A detector answers a different question](slides/Phase_05_10_Detector_Versus_Segmentation.webp)

[Back to contents](#contents)

## Depth estimation

How the system estimates distance from a single camera image.

![Slide 11: One pixel can correspond to many depths](slides/Phase_05_11_Pixel_Ray_And_Depth_Ambiguity.webp)

![Slide 12: Relative depth and metric depth are different](slides/Phase_05_12_Relative_Versus_Metric_Depth.webp)

![Slide 13: Which model estimates depth in DriveScene?](slides/Phase_05_13_Depth_Anything_V2_Model.webp)

![Slide 14: How the depth model learned metric distance](slides/Phase_05_14_Depth_Training_And_Inference.webp)

![Slide 15: A real adapted depth prediction](slides/Phase_05_15_Actual_Phase2_Depth_Example.webp)

[Back to contents](#contents)

## Spatial geometry

How a pixel with a depth becomes a position next to the car, and later a position in the world.

![Slide 16: Three ways to look at the same front camera](slides/Phase_05_16_Front_Side_Top_Views.webp)

![Slide 17: Two coordinate systems describe the same point](slides/Phase_05_17_Camera_And_Ego_Axes.webp)

![Slide 18: Intrinsics connect image pixels to viewing rays](slides/Phase_05_18_Intrinsics_And_Pixel_Coordinates.webp)

![Slide 19: Back-project a pixel with its estimated depth](slides/Phase_05_19_Backprojection_Worked_Example.webp)

![Slide 20: Extrinsics locate the camera on the vehicle](slides/Phase_05_20_Extrinsics_Worked_Example.webp)

![Slide 21: Why calculate height above the ego ground plane?](slides/Phase_05_21_Why_Height_Matters.webp)

![Slide 22: Depth error becomes position error](slides/Phase_05_22_Depth_Error_Propagation.webp)

![Slide 23: Global coordinates keep a fixed world reference](slides/Phase_05_23_Global_Versus_Ego_Position.webp)

[Back to contents](#contents)

## Occupancy grids

The top-down map and the meaning of free, occupied and unknown.

![Slide 24: Why build a top-down grid at all?](slides/Phase_05_24_Why_A_BEV_Grid.webp)

![Slide 25: DriveScene analyzes an 80 m by 50 m area](slides/Phase_05_25_Actual_Grid_Dimensions.webp)

![Slide 26: How a physical point becomes a cell](slides/Phase_05_26_Point_To_Cell_Index.webp)

![Slide 27: What does evidence mean in this project?](slides/Phase_05_27_Evidence_And_Three_Labels.webp)

[Back to contents](#contents)

## Cell classification

The exact rules that turn sampled pixels into colored map cells.

![Slide 28: The algorithm samples pixels instead of using all of them](slides/Phase_05_28_Pixel_Sampling_Stride.webp)

![Slide 29: Free-ground step 1: choose plausible road pixels](slides/Phase_05_29_Free_Ground_Semantic_Check.webp)

![Slide 30: Free-ground step 2: check depth and height](slides/Phase_05_30_Free_Ground_Depth_And_Height.webp)

![Slide 31: Free-ground step 3: mark the cell](slides/Phase_05_31_Free_Ground_Cell_Update.webp)

![Slide 32: Occupied step 1: sample inside a detected object](slides/Phase_05_32_Occupied_Surface_Pixel_Sampling.webp)

![Slide 33: Occupied step 2: project surfaces, then mark cells](slides/Phase_05_33_Occupied_Surface_To_Grid.webp)

![Slide 34: Combine the two evidence masks into one grid](slides/Phase_05_34_Combine_Free_Occupied_Unknown.webp)

[Back to contents](#contents)

## Reading real maps

What the green, amber and dark areas in real outputs mean, and what they do not mean.

![Slide 35: How much of an actual map has a label?](slides/Phase_05_35_Actual_Grid_Cell_Counts.webp)

![Slide 36: Zoom in: the colored squares are real grid cells](slides/Phase_05_36_Actual_Map_Zoom.webp)

![Slide 37: Why does the green area resemble a wedge?](slides/Phase_05_37_Wedge_Sampling_Geometry.webp)

![Slide 38: Why do the amber strips change shape?](slides/Phase_05_38_Amber_Strips_And_Asymmetry.webp)

![Slide 39: Why is there so much empty-looking space?](slides/Phase_05_39_Blank_Space_And_Coverage.webp)

[Back to contents](#contents)

## Persistent state

The core of Phase 5: remembering an actor that is no longer detected, and deciding when to let go.

![Slide 40: The memory record belongs to an individual actor ID](slides/Phase_05_40_Per_Actor_State_And_Timestamps.webp)

![Slide 41: Observed, missing and expired are different states](slides/Phase_05_41_Separate_Observed_And_Memory_Layers.webp)

![Slide 42: The phase 5 policy holds a last global point](slides/Phase_05_42_Memory_Global_Point_Reprojection.webp)

![Slide 43: How long should a missing track be retained?](slides/Phase_05_43_TTL_Memory_Expiry.webp)

![Slide 44: Phase 5 also learned when to keep a hypothesis](slides/Phase_05_44_Learned_Memory_Gate.webp)

![Slide 45: Follow one real ID through a missing observation](slides/Phase_05_45_Real_Observed_Missed_Reobserved.webp)

[Back to contents](#contents)

## Evaluating memory

How the memory was tested and what the held-out results show.

![Slide 46: How do we judge a missing-track guess?](slides/Phase_05_46_What_The_Reference_Can_Verify.webp)

![Slide 47: Longer memory recovers more gaps—but adds guesses](slides/Phase_05_47_Natural_Gaps_TTL_Tradeoff.webp)

![Slide 48: What did the learned gate achieve?](slides/Phase_05_48_Held_Out_Learned_Gate_Results.webp)

[Back to contents](#contents)

## Next steps

Test yourself, then continue with Phase 6.

![Slide 49: Check your understanding before Phase 6](slides/Phase_05_49_Knowledge_Check_And_Phase_6_Bridge.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what the slides do not cover, in short form.

### Three states of a memory record

| State | Meaning |
|---|---|
| Observed | A real detection was matched to this actor now |
| Hypothesis | No matched detection now, but the record is still within its time limit |
| Expired | The time limit has passed and the actor is no longer reported |

### Time limit (time-to-live, TTL)

The age of a record is the time since the last **real** detection: $\tau(t)=t-t_{last}$. The record is kept while

$$\tau(t)\le T_{TTL}.$$

A prediction must never reset the age. Otherwise the memory would never end.

*Example.* A car is last seen at 1.0 s and should be measured every 0.25 s. The next four measurements, at 1.25, 1.50, 1.75 and 2.0 s, all miss it. With a limit of 0.75 s the record is still kept at 1.75 s and has expired at 2.0 s. With a limit of 1.25 s it is still kept at 2.0 s.

### Why a remembered position gets worse

If the speed is uncertain, the position becomes more uncertain with every moment that passes. For a car assumed to move at constant speed, ignoring other sources of error:

$$P_{pp}(\Delta t)=P_{pp}(0)+P_{vv} \Delta t^2$$

Here $P_{pp}$ is the variance (squared uncertainty) of the position and $P_{vv}$ that of the speed. *Example with invented numbers:* starting with 1 m² and 4 m²/s², the position variance is 2 m² after 0.5 s and 17 m² after 2 s. This explains the general effect. The fixed memory policy in Phase 5 keeps the last point and does not predict motion (slide 42).

### Rules for reading the results

- **Always report both sides.** The share of remembered cases means little without the number of unsupported guesses.
- **"Unsupported" is not "wrong".** The dataset may simply have no label for that car at that moment.
- **Compare only equal test cases.** Different missing moments can make one policy look better than it is.
- **Later phases must know the difference.** Speed estimates and forecasts should not treat a remembered point as a new measurement.

### Practice questions

1. Why must the age depend on the last real detection and not on the last update of the record?
2. The last detection was at 3 s and the limit is 1 s. Is the record kept at 4 s? At 4.01 s?
3. Why can a longer limit cover more missed detections and still be a worse choice?
4. What happens to the position uncertainty during a long gap?
5. Why is a remembered car without a label not automatically an error?

<details>
<summary><b>Show the answers</b></summary>

1. A prediction is not evidence from the sensor. If it reset the age, the record would never expire.
2. Yes at 4 s, because the rule includes the limit itself. No at 4.01 s.
3. It keeps more cars that were only briefly missed, but also more outdated and unsupported guesses.
4. It normally grows, because the speed is not known exactly.
5. A missing label does not prove that the car was absent.

</details>

### Where to find the evidence

| Topic | Pages |
|---|---|
| Hypothesis states and time limit | [Report pp. 7–12](Technical_Report.pdf#page=7) |
| Observed and persistent state | [Report pp. 17–22](Technical_Report.pdf#page=17) |
| Unsupported guesses and choice of the limit | [Report pp. 35–38](Technical_Report.pdf#page=35) |
| Example cases | [Report pp. 75–81](Technical_Report.pdf#page=75) |
| Later review of the 1 s and 2 s comparison (called AB04) | [Phase 11 report pp. 16–18](../phase-11/Technical_Report.pdf#page=16), [comparison table](../phase-11/evidence/selected_controlled_ablation_register.csv) |

### Image credits

- **nuScenes** (camera images on slides 1, 4, 15 and 45; maps computed from them on slides 35, 36, 38 and 45): H. Caesar et al., [nuScenes: A multimodal dataset for autonomous driving](https://arxiv.org/abs/1903.11027), published under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The images were scaled and combined with DriveScene results. They stay under the same license.
- **BDD100K** (slide 9): © 2018 The Regents of the University of California. See the [license and copyright notice](../phase-01/visuals/BDD100K_DATA_LICENSE.rst). The image was scaled and combined with DriveScene results.
