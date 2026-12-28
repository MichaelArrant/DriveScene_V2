# Phase 07 study guide: Future trajectories

Where will that car be in one, two or three seconds?

**[Overview](#overview)** · **[All 49 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_07_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 7 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test whether a learned model forecasts the next three seconds better than a simple straight line at constant speed.

**Pipeline relationship.**

- **Builds on:** The velocity from [Phase 6](../phase-06/Study_Guide.md), and past positions based on [Phase 2](../phase-02/Study_Guide.md) and [Phase 4](../phase-04/Study_Guide.md).
- **Provides:** Up to six future positions for each road user. [Phase 8](../phase-08/Study_Guide.md) measures how uncertain they are, [Phase 9](../phase-09/Study_Guide.md) tests them in a simulator and [Phase 11](../phase-11/Study_Guide.md) analyzes their errors. The forecast does not steer the car.

**Methodology.** Simple forecasts were compared with learned models, including a recurrent network (LSTM). All methods were scored on the same 3,370 forecasts from 58 scenes. The rule for replacing the simple method was fixed before the test: at least 5% less error.

**Key findings.**

| Average error of the predicted movement over 3 seconds | Result |
|---|---|
| Constant speed, velocity from a Kalman filter | 4.16 m |
| Car stays where it is | 2.20 m |
| **Constant speed, velocity from Phase 6 (kept)** | **1.63 m** |
| LSTM network | 1.55 m |

The LSTM was 4.9% better and missed the 5% rule narrowly. The gain was also uncertain (between 2% worse and 10% better), so the simple method was kept.

**Limitations.** Including the wrong starting position, the average error is about 5.7 m. For moving cars, the predicted movement is off by about 10 m after three seconds. The model gives only one path and knows nothing about lanes, traffic lights or other cars.

New to the topic? Read the slides in order. They start from the basics and explain every term.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–3 | What a forecast is for, and the two ways to make one. |
| [What a forecast is](#what-a-forecast-is) | 4–8 | A path as a list of positions, and how to read the plots. |
| [Measuring the error](#measuring-the-error) | 9–14 | How to score a path, and why the starting point matters so much. |
| [Rules of the experiment](#rules-of-the-experiment) | 15–17 | Which forecasts can be graded, and which rules were fixed before the test. |
| [Simple forecasters](#simple-forecasters) | 18–20 | What a straight line can do, and what it cannot. |
| [A network with memory](#a-network-with-memory) | 21–30 | How a recurrent network reads past sightings. |
| [Results](#results) | 31–45 | The final test, the decision, and three real cases. |
| [Limits and hand-off](#limits-and-hand-off) | 46–49 | What worked, what failed, and what Phase 8 receives. |
| [Quick reference](#quick-reference) | | Formulas, worked examples, practice questions and report pages |

## Getting oriented

What a forecast is for, and the two ways to make one.

![Slide 1: Where will that car be in three seconds?](slides/Phase_07_01_Purpose.webp)

![Slide 2: The route through this tutorial](slides/Phase_07_02_Roadmap.webp)

![Slide 3: The whole pipeline on one page](slides/Phase_07_03_Pipeline.webp)

[Back to contents](#contents)

## What a forecast is

A path as a list of positions, and how to read the plots.

![Slide 4: A path is a list of positions](slides/Phase_07_04_Path.webp)

![Slide 5: The simplest forecast: it goes on like this](slides/Phase_07_05_Cv.webp)

![Slide 6: What if the car brakes?](slides/Phase_07_06_Brake.webp)

![Slide 7: How to read plot type 1: one car, seen from itself](slides/Phase_07_07_Plot1.webp)

![Slide 8: How to read plot type 2: all cars, seen from us](slides/Phase_07_08_Plot2.webp)

[Back to contents](#contents)

## Measuring the error

How to score a path, and why the starting point matters so much.

![Slide 9: Two numbers for one path: ADE and FDE](slides/Phase_07_09_Ade.webp)

![Slide 10: The start is already wrong](slides/Phase_07_10_Anchor.webp)

![Slide 11: Separate the start from the movement](slides/Phase_07_11_Motion.webp)

![Slide 12: Two errors can hide each other](slides/Phase_07_12_Cancel.webp)

![Slide 13: How wrong is the start in reality?](slides/Phase_07_13_Anchor_Real.webp)

![Slide 14: The future is only for grading](slides/Phase_07_14_Causal.webp)

[Back to contents](#contents)

## Rules of the experiment

Which forecasts can be graded, and which rules were fixed before the test.

![Slide 15: Which forecasts can be graded?](slides/Phase_07_15_Funnel.webp)

![Slide 16: Practice, choose, final exam](slides/Phase_07_16_Split.webp)

![Slide 17: Five rules, written down before the test](slides/Phase_07_17_Rules.webp)

[Back to contents](#contents)

## Simple forecasters

What a straight line can do, and what it cannot.

![Slide 18: Six simple methods, one formula](slides/Phase_07_18_Simple.webp)

![Slide 19: A false speed becomes a false journey](slides/Phase_07_19_Ghost.webp)

![Slide 20: What a straight line cannot do](slides/Phase_07_20_Hints.webp)

[Back to contents](#contents)

## A network with memory

How a recurrent network reads past sightings.

![Slide 21: What the learned model is given](slides/Phase_07_21_Inputs.webp)

![Slide 22: The film: five rows of five numbers](slides/Phase_07_22_Sequence.webp)

![Slide 23: What does a neuron calculate?](slides/Phase_07_23_Neuron.webp)

![Slide 24: Memory: reading the film row by row](slides/Phase_07_24_Recurrent.webp)

![Slide 25: LSTM: a memory with three valves](slides/Phase_07_25_Lstm.webp)

![Slide 26: The complete network](slides/Phase_07_26_Arch.webp)

![Slide 27: From the output to a position](slides/Phase_07_27_Decode.webp)

![Slide 28: How is a bad forecast punished?](slides/Phase_07_28_Loss.webp)

![Slide 29: Training: small corrections, thirty rounds](slides/Phase_07_29_Train.webp)

![Slide 30: The other candidates](slides/Phase_07_30_Candidates.webp)

[Back to contents](#contents)

## Results

The final test, the decision, and three real cases.

![Slide 31: First round: a small gain, not enough](slides/Phase_07_31_Round1.webp)

![Slide 32: First round: other data, other winner](slides/Phase_07_32_Round1b.webp)

![Slide 33: Was it starved? Six times more scenes](slides/Phase_07_33_Scaling.webp)

![Slide 34: The decision is locked before the final exam](slides/Phase_07_34_Freeze.webp)

![Slide 35: The final exam](slides/Phase_07_35_Exam.webp)

![Slide 36: Missed by one millimeter](slides/Phase_07_36_Gate.webp)

![Slide 37: How sure are we about these gains?](slides/Phase_07_37_Boot.webp)

![Slide 38: The further ahead, the worse](slides/Phase_07_38_Horizon.webp)

![Slide 39: Parked, slow, moving: three different worlds](slides/Phase_07_39_Groups.webp)

![Slide 40: Case by case: who wins how often?](slides/Phase_07_40_Paired.webp)

![Slide 41: Where does it work, where not?](slides/Phase_07_41_Slices.webp)

![Slide 42: Camera case 1: the LSTM sees the speed](slides/Phase_07_42_Good.webp)

![Slide 43: Camera case 2: nobody expects the turn](slides/Phase_07_43_Parity.webp)

![Slide 44: Camera case 3: the LSTM goes the wrong way](slides/Phase_07_44_Bad.webp)

![Slide 45: What do these three cases prove?](slides/Phase_07_45_Three.webp)

[Back to contents](#contents)

## Limits and hand-off

What worked, what failed, and what Phase 8 receives.

![Slide 46: What worked, what failed, and why](slides/Phase_07_46_Worked_Failed.webp)

![Slide 47: What Phase 7 does not claim](slides/Phase_07_47_Limits.webp)

![Slide 48: Check your understanding](slides/Phase_07_48_Check.webp)

![Slide 49: What the next phase receives](slides/Phase_07_49_Handoff.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what is useful to look up, and what the slides do not cover or explain only in passing.

### Scoring a path by hand

```math
\mathrm{ADE}=\frac1H\sum_{k=1}^{H}\lVert\hat{\mathbf p}_k-\mathbf p_k\rVert,\qquad \mathrm{FDE}=\lVert\hat{\mathbf p}_H-\mathbf p_H\rVert
```

ADE is the average error over all future moments. FDE is the error at the last one. For *displacement* errors, the starting point is subtracted first, so that only the movement is scored.

**Worked example.** A car really drives 2 m per second and passes 2, 4 and 6 m. Both forecasts start 1 m too far ahead.

| Forecast | Speed | Positions | Position errors | Movement errors |
|---|---|---|---|---|
| A | 2 m/s (right) | 3, 5, 7 m | 1, 1, 1 m: ADE 1 m, FDE 1 m | 0, 0, 0 m: ADE 0 m, FDE 0 m |
| B | 1.5 m/s (wrong) | 2.5, 4, 5.5 m | 0.5, 0, 0.5 m: ADE 0.33 m, FDE 0.5 m | 0.5, 1, 1.5 m: ADE 1 m, FDE 1.5 m |

B looks better by position, although A understood the movement. In B, two errors cancel each other. That is why Phase 7 reports both kinds of error.

### Why the two errors cannot simply be subtracted

With the start error $`\mathbf a`$ and the movement error $`\mathbf d`$:

```math
\lVert\mathbf a+\mathbf d\rVert^2=\lVert\mathbf a\rVert^2+\lVert\mathbf d\rVert^2+2\,\mathbf a^\top\mathbf d
```

The last term can be positive or negative. So position ADE minus movement ADE is not the start error.

### The LSTM cell

```math
\begin{aligned}
f_t&=\sigma(W_f[x_t,h_{t-1}]+b_f) && \text{what to forget}\\
i_t&=\sigma(W_i[x_t,h_{t-1}]+b_i) && \text{what to store}\\
\tilde c_t&=\tanh(W_c[x_t,h_{t-1}]+b_c) && \text{new content}\\
c_t&=f_t\odot c_{t-1}+i_t\odot\tilde c_t && \text{new memory}\\
o_t&=\sigma(W_o[x_t,h_{t-1}]+b_o) && \text{what to show}\\
h_t&=o_t\odot\tanh(c_t) && \text{output}
\end{aligned}
```

This is the general form of the cell. The slides explain it step by step.

### Compare only equal cases

A model that gives no forecast for difficult cases can look better on the rest. Always compare the same forecasts, and report how many could be scored.

### Practice questions

1. Why does a stationary hold baseline matter?
2. Write CV for an object at (10,2) m moving (3,−1) m/s at 2 s.
3. For errors 1,3,2 m, what are ADE and FDE?
4. Why did the worse motion model in our worked example win absolute FDE?
5. What is leakage if a forecast feature is derived from a future camera frame?
6. A learned model improves absolute FDE by 2% but fails displacement acceptance. Should you automatically promote it?

<details>
<summary><b>Show the answers</b></summary>

1. A large stationary cohort can reward simple predictions; compare moving regimes too.
2. (16,0) m.
3. ADE=2 m; FDE=2 m.
4. Its velocity bias opposed the anchor bias, reducing their vector sum.
5. The information isn't available at the prediction anchor; it makes offline performance artificially favorable.
6. No. Apply the predeclared multi-metric gate and uncertainty/support constraints; an isolated favorable point metric does not override it.

</details>

### Where to find the evidence

- [Report pp. 9–17](Technical_Report.pdf#page=9): anchor, displacement, ADE and FDE.
- [Report pp. 26–39](Technical_Report.pdf#page=26): recurrent and CV models, metric comparisons.
- [Report pp. 48–54](Technical_Report.pdf#page=48): confirmation and learned comparison.
- [Report pp. 57–77](Technical_Report.pdf#page=57): localization/trajectory case comparisons and scope.
- [Phase 11 pp. 19–21](../phase-11/Technical_Report.pdf#page=19): matched forecast comparison.
- [Phase 11 pp. 41–43](../phase-11/Technical_Report.pdf#page=41): exact squared-error identity and cancellation.
- [AB06 register](../phase-11/evidence/selected_controlled_ablation_register.csv).

### Image credits

- **nuScenes** (slides 1, 8 and 42–44): H. Caesar et al., [nuScenes: A multimodal dataset for autonomous driving](https://arxiv.org/abs/1903.11027), published under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The images were cropped, scaled and combined with DriveScene results. They stay under the same license.
