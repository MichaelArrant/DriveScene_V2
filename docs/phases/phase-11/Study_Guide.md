# Phase 11 study guide: Cross-phase evidence synthesis

Which of our own conclusions can we defend?

**[Overview](#overview)** · **[All 50 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_11_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 11 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test whether the results of Phases 1 to 10 hold up when they are checked, recalculated and compared side by side.

**Pipeline relationship.**

- **Builds on:** The archived results of all earlier phases, from [Phase 1](../phase-01/Study_Guide.md) to [Phase 10](../phase-10/Study_Guide.md).
- **Provides:** One documented decision per component and a list of open questions for [Phase 12](../phase-12/Study_Guide.md). It adds no new part to the pipeline.

**Methodology.** No model was trained. The archive was checked with digital fingerprints, and ten main comparisons were reviewed on matching data. Key results were recalculated with single drives left out, and forecast errors were split into their causes.

**Key findings.**

- **The archive is unchanged:** all 901 fingerprint checks passed, on 872 different files.
- **Ten main comparisons:** four of the ten proposed changes were not adopted. The others were kept for research only, with their limits.
- **The start matters most:** for the chosen Phase 7 forecast, the wrong starting position makes up **78%** of the average squared error. So better positions would help more than a better forecast network.
- **Agreement is not accuracy:** the gap found in Phase 10 (36.7 points) stayed between 35.7 and 39.0 points when single drives were left out.

**Limitations.** Checking old data again does not create new evidence. A matching fingerprint shows that a file is unchanged, not that it is correct. Independent labels, a new dataset and a complete run from raw image to final result are still missing.

New to the topic? Read the slides in order. They start from the basics and explain every term.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–5 | Why ten phases need a final check. |
| [Checking the archive](#checking-the-archive) | 6–11 | What an archive check proves, and what it does not. |
| [One comparison per phase](#one-comparison-per-phase) | 12–22 | The most important comparison of every phase. |
| [When the yardstick is wrong](#when-the-yardstick-is-wrong) | 23–25 | Three cases in which the way of measuring gave a wrong picture. |
| [Is the result stable?](#is-the-result-stable) | 26–32 | Whether the results change when single drives are left out. |
| [Failures and their causes](#failures-and-their-causes) | 33–44 | Typical failures, and how an error travels through the system. |
| [Decisions and limits](#decisions-and-limits) | 45–50 | What stays, what does not, and what is still missing. |
| [Quick reference](#quick-reference) | | Formulas, worked examples, practice questions and report pages |

## Getting oriented

Why ten phases need a final check.

![Slide 1: Ten phases, hundreds of numbers](slides/Phase_11_01_Purpose.webp)

![Slide 2: Your route through this phase](slides/Phase_11_02_Roadmap.webp)

![Slide 3: How the phases depend on each other](slides/Phase_11_03_Pipeline.webp)

![Slide 4: Six words you need](slides/Phase_11_04_Words.webp)

![Slide 5: Four questions to every result](slides/Phase_11_05_Questions.webp)

[Back to contents](#contents)

## Checking the archive

What an archive check proves, and what it does not.

![Slide 6: A fingerprint for a file](slides/Phase_11_06_Hashing.webp)

![Slide 7: 901 of 901 fingerprints match](slides/Phase_11_07_Audit901.webp)

![Slide 8: 668 rows are not 668 experiments](slides/Phase_11_08_Inventory.webp)

![Slide 9: What is a fair comparison?](slides/Phase_11_09_Fair.webp)

![Slide 10: Zero, or nothing at all?](slides/Phase_11_10_Zero.webp)

![Slide 11: One table, two averages](slides/Phase_11_11_Averages.webp)

[Back to contents](#contents)

## One comparison per phase

The most important comparison of every phase.

![Slide 12: The ten main comparisons](slides/Phase_11_12_Ten.webp)

![Slide 13: Phase 1: few lane pixels, poor overlap](slides/Phase_11_13_P1.webp)

![Slide 14: Phase 2: better, but not everywhere](slides/Phase_11_14_P2.webp)

![Slide 15: Phase 2: 39% better or 15% better?](slides/Phase_11_15_P2w.webp)

![Slide 16: Phase 3: finding more cars on the map](slides/Phase_11_16_P3.webp)

![Slide 17: Phase 4: no clear effect](slides/Phase_11_17_P4.webp)

![Slide 18: Phase 5: more memory, more ghosts?](slides/Phase_11_18_P5.webp)

![Slide 19: Phase 6: always include 'zero'](slides/Phase_11_19_P6.webp)

![Slide 20: Phase 7: two errors in one forecast](slides/Phase_11_20_P7.webp)

![Slide 21: Phase 8: smaller, but less often right](slides/Phase_11_21_P8.webp)

![Slide 22: Phase 9: better on average, worse where it hurts](slides/Phase_11_22_P9.webp)

[Back to contents](#contents)

## When the yardstick is wrong

Three cases in which the way of measuring gave a wrong picture.

![Slide 23: 100% was an error in the scoring](slides/Phase_11_23_Ellipse.webp)

![Slide 24: Two measures, two winners](slides/Phase_11_24_Ranking.webp)

![Slide 25: Only the survivors were scored](slides/Phase_11_25_Survivors.webp)

[Back to contents](#contents)

## Is the result stable?

Whether the results change when single drives are left out.

![Slide 26: Leave one drive out](slides/Phase_11_26_Looidea.webp)

![Slide 27: Agreement is still not truth](slides/Phase_11_27_Loogap.webp)

![Slide 28: Draw the drives again](slides/Phase_11_28_Boot.webp)

![Slide 29: The new forecast stays worse](slides/Phase_11_29_Loometric.webp)

![Slide 30: The coordinate repair loses in every group](slides/Phase_11_30_Coord.webp)

![Slide 31: The missed limit stays missed](slides/Phase_11_31_Cadence.webp)

![Slide 32: Stable is not the same as proven](slides/Phase_11_32_Stable.webp)

[Back to contents](#contents)

## Failures and their causes

Typical failures, and how an error travels through the system.

![Slide 33: 4,658 entries, not 4,658 accidents](slides/Phase_11_33_Register.webp)

![Slide 34: 38 cases under the microscope](slides/Phase_11_34_Cases.webp)

![Slide 35: Case 1: 'free', although a car stands there](slides/Phase_11_35_Case3.webp)

![Slide 36: A stricter rule, and its price](slides/Phase_11_36_Price.webp)

![Slide 37: Case 2: too slow by 12 m/s](slides/Phase_11_37_Case6.webp)

![Slide 38: Split the error: start and movement](slides/Phase_11_38_Split.webp)

![Slide 39: The same calculation with squares](slides/Phase_11_39_Squares.webp)

![Slide 40: Most of the error is there at the start](slides/Phase_11_40_Anchor.webp)

![Slide 41: The start decides](slides/Phase_11_41_Scatter.webp)

![Slide 42: Case 3: start and movement both wrong](slides/Phase_11_42_Case7.webp)

![Slide 43: Case 4: right by accident](slides/Phase_11_43_Cancel.webp)

![Slide 44: How an error travels through the system](slides/Phase_11_44_Travel.webp)

[Back to contents](#contents)

## Decisions and limits

What stays, what does not, and what is still missing.

![Slide 45: What stays, what does not](slides/Phase_11_45_Decisions.webp)

![Slide 46: What is still missing](slides/Phase_11_46_Gaps.webp)

![Slide 47: When should research stop?](slides/Phase_11_47_Stop.webp)

![Slide 48: Limits you must know](slides/Phase_11_48_Limits.webp)

![Slide 49: Check your understanding](slides/Phase_11_49_Check.webp)

![Slide 50: What Phase 12 receives](slides/Phase_11_50_Handoff.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what is useful to look up, and what the slides do not cover or explain only in passing.

### Two averages, two answers

*Example with invented numbers:* a method finds 90 of 100 cars in drive A, 6 of 10 in drive B and 4 of 10 in drive C.

- **Every car counts equally:** 100 / 120 = 83.3%.
- **Every drive counts equally:** (90% + 60% + 40%) / 3 = 63.3%.

The first value is dominated by drive A. A drive without any labeled car cannot have a rate at all. It is not 0%.

### Splitting a forecast error exactly

With the start error $`\mathbf a`$ and the movement error $`\mathbf d`$:

```math
\lVert\mathbf a+\mathbf d\rVert^2=\lVert\mathbf a\rVert^2+\lVert\mathbf d\rVert^2+2\,\mathbf a^\top\mathbf d
```

*Example:* a = (3, 0) m and d = (−2, 1) m. The parts are 9 + 5 − 12 = 2 m², so the whole error is only √2 ≈ 1.4 m. The two errors partly cancel. With d = (2, 1) m, the result is 9 + 5 + 12 = 26 m². The movement error has the same size, but the whole error is much larger.

This works for squared errors only. Average distances cannot be added up in this way.

### What a check proves

| Check | It shows | It does not show |
|---|---|---|
| Fingerprint (SHA-256) matches | The file is unchanged | The content is correct |
| Leaving one drive out | No single drive creates the result | The result holds on new drives |
| Bootstrap over whole drives | How much the result varies between these drives | What happens on other roads |

Images from one drive resemble each other. So whole drives are drawn again, not single images. With few drives, the resulting ranges are only a rough guide.

### Practice questions

1. What exactly does a successful SHA-256 recheck guarantee?
2. Why are 901 checks not 901 independent samples?
3. In the worked example, compute the cross term and total squared error.
4. Why resample by scenes/logs rather than individual frames?
5. Is stable leave-one-clip-out performance evidence of independent held-out generalization?
6. What is the difference between "no promotion" and "failed to finish research"?

<details>
<summary><b>Show the answers</b></summary>

1. Current inspected file bytes match the expected digest, subject to the recorded reference; not scientific validity.
2. Some paths repeat; files and observations can be correlated, and provenance checks aren't experiments.
3. −12 m²; total $9+5-12=2$ m².
4. Neighboring observations are dependent; cluster sampling better reflects recording structure, though assumptions remain.
5. No; it establishes descriptive robustness to one omission on the current cohort.
6. A complete experiment may reject a candidate on its predefined gate. Research completion describes the investigation, not accepted deployment performance.

</details>

### Where to find the evidence

- [Report pp. 4–10](Technical_Report.pdf#page=4): roadmap, study design and audit.
- [Report pp. 10–38](Technical_Report.pdf#page=10): cross-phase matched evidence.
- [Report pp. 39–43](Technical_Report.pdf#page=39): failure-evidence register and exact error decomposition.
- [Report pp. 44–47](Technical_Report.pdf#page=44): robustness, decision register and gaps.
- [Individual evidence appendix](Technical_Report.pdf#page=48): figure plates.
- [Figure index](Figure_Index.csv), [selected comparison register](evidence/selected_controlled_ablation_register.csv), [architecture register](evidence/architecture_decision_register.csv), [portable replay](../../REPRODUCIBILITY.md).

### Image credits

- **nuScenes** (slides 35, 37, 42 and 43): H. Caesar et al., [nuScenes: A multimodal dataset for autonomous driving](https://arxiv.org/abs/1903.11027), published under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The images were cropped, scaled and combined with DriveScene results. They stay under the same license.
