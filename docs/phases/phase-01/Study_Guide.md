# Phase 01 study guide: Semantic perception

Which pixels in a camera image show drivable road, and which show lane markings?

**[Overview](#overview)** · **[All 60 slides](#contents)** · **[Quick reference](#quick-reference)** · **[Download the slides as PDF](DriveScene_V2_Phase_01_Expanded_Visual_Lessons.pdf)**

## Overview

*Phase 1 is one milestone in a larger perception system, not a standalone solution.*

**Research objective.** Test whether a neural network can label road and lane pixels well enough to support the later steps, which work in three dimensions.

**Pipeline relationship.**

- **Builds on:** The first step of the pipeline. It works on the raw camera image. The segmentation model of the earlier DriveScene V1 is the baseline.
- **Provides:** A road and lane mask for [Phase 3](../phase-03/Study_Guide.md), which only calls ground free if this mask says it is road. [Phase 10](../phase-10/Study_Guide.md) also runs the model on real road videos. The mask says what a pixel shows, not how far away it is.

**Methodology.** 10,000 labeled images from the public BDD100K dataset were split into 8,000 for training, 1,000 for development and 1,000 kept sealed. Three models were compared on the same 1,000 development images: the V1 model, the same architecture (DeepLabV3) trained on more data, and a newer architecture (SegFormer-B2).

**Key findings.**

| Model | Overlap with labeled lanes (IoU) | Average overlap of road and lane classes |
|---|---|---|
| DriveScene V1 (about 160 training images) | 13.9% | 33.0% |
| DeepLabV3 with 8,000 images | 21.2% | 49.0% |
| **SegFormer-B2 with 8,000 images** | **35.0%** | **60.1%** |

IoU is the shared area divided by the total area of label and prediction. In a Phase 3 test, the road mask also reduced ground wrongly called free from 15.2% to 5.4%. The price was less free ground found: 61.6% instead of 85.6%.

The first SegFormer-B2 run reached 35.2%, but its trained weights were lost. The repeated run with 35.0% is the one that later phases use.

**Limitations.** Lane overlap is still only about one third, mostly because the model marks too many pixels as lane. All scores come from the development images that were also used to choose the model. The sealed images were never scored. A missing lane label does not prove that no lane is there.

New to the topic? Read the slides in order. They start from the basics and explain every term.

## Contents

| Section | Slides | What you learn |
|---|---|---|
| [Getting oriented](#getting-oriented) | 1–3 | The question of Phase 1, the route through the lesson and its place in the pipeline. |
| [The target](#the-target) | 4–11 | What goes into the model, what comes out, and where the correct answers come from. |
| [Convolution and DeepLabV3](#convolution-and-deeplabv3) | 12–17 | How a classical image network works, and the first DriveScene model. |
| [Training](#training) | 18–24 | How the model learns from its mistakes, and what more data changed. |
| [CNNs vs. Vision Transformers](#cnns-vs-vision-transformers) | 25–38 | How two families of image networks work, what each one costs, and where DriveScene uses them. |
| [Attention and SegFormer-B2](#attention-and-segformer-b2) | 39–42 | How our transformer is built, and what we actually ran. |
| [Measuring quality](#measuring-quality) | 43–46 | What IoU means, and why simple accuracy misleads. |
| [Results and failures](#results-and-failures) | 47–57 | What the three models achieved, and where they still fail. |
| [Limits and hand-off](#limits-and-hand-off) | 58–60 | What the results support, and what Phase 3 receives. |
| [Quick reference](#quick-reference) | | Formulas, worked examples, practice questions and report pages |

## Getting oriented

The question of Phase 1, the route through the lesson and its place in the pipeline.

![Slide 1: What should a car recognize in one camera image?](slides/Phase_01_01_Purpose.webp)

![Slide 2: The route through this tutorial](slides/Phase_01_02_Roadmap.webp)

![Slide 3: Where Phase 1 sits in DriveScene](slides/Phase_01_03_Pipeline.webp)

[Back to contents](#contents)

## The target

What goes into the model, what comes out, and where the correct answers come from.

![Slide 4: The input: an image is three grids of numbers](slides/Phase_01_04_Input_Tensor.webp)

![Slide 5: The output: exactly one of four classes per pixel](slides/Phase_01_05_Four_Classes.webp)

![Slide 6: Four ways to describe the same scene](slides/Phase_01_06_Task_Types.webp)

![Slide 7: Where the correct answers come from: BDD100K](slides/Phase_01_07_Dataset_Split.webp)

![Slide 8: Turning annotation lines into a training mask](slides/Phase_01_08_Rasterize.webp)

![Slide 9: Why lane targets are only two or three pixels wide](slides/Phase_01_09_Lane_Width.webp)

![Slide 10: Rare class, thin class: the imbalance problem](slides/Phase_01_10_Imbalance.webp)

![Slide 11: No annotation does not mean no lane](slides/Phase_01_11_Annotation_Limits.webp)

[Back to contents](#contents)

## Convolution and DeepLabV3

How a classical image network works, and the first DriveScene model.

![Slide 12: A neural network is adjustable arithmetic](slides/Phase_01_12_Neuron.webp)

![Slide 13: Convolution: one small filter slides over the image](slides/Phase_01_13_Convolution.webp)

![Slide 14: Stacking layers: from edges to road shapes](slides/Phase_01_14_Feature_Hierarchy.webp)

![Slide 15: Dilated convolution: see wider without shrinking](slides/Phase_01_15_Dilation.webp)

![Slide 16: DeepLabV3: the first DriveScene architecture](slides/Phase_01_16_Deeplab.webp)

![Slide 17: From scores to one label: softmax and argmax](slides/Phase_01_17_Softmax.webp)

[Back to contents](#contents)

## Training

How the model learns from its mistakes, and what more data changed.

![Slide 18: Cross-entropy: how wrong was this pixel?](slides/Phase_01_18_Cross_Entropy.webp)

![Slide 19: Class weights: making rare lane pixels count](slides/Phase_01_19_Class_Weights.webp)

![Slide 20: Dice loss: reward overlapping shapes](slides/Phase_01_20_Dice.webp)

![Slide 21: One training step, start to finish](slides/Phase_01_21_Training_Step.webp)

![Slide 22: Transfer learning in two stages](slides/Phase_01_22_Transfer.webp)

![Slide 23: Experiment 1: was V1 simply short of data?](slides/Phase_01_23_Data_Scale.webp)

![Slide 24: Reading a real training history](slides/Phase_01_24_Training_History.webp)

[Back to contents](#contents)

## CNNs vs. Vision Transformers

How two families of image networks work, what each one costs, and where DriveScene uses them.

![Slide 25: Two families, built for two different problems](slides/Phase_01_25_Two_Families.webp)

![Slide 26: How a CNN reads the street: small windows, layer by layer](slides/Phase_01_26_Cnn_Reach.webp)

![Slide 27: Why look beyond the neighborhood?](slides/Phase_01_27_Why_Attention.webp)

![Slide 28: A Vision Transformer starts by cutting the photo into patches](slides/Phase_01_28_Vit_Patches.webp)

![Slide 29: Patch embedding: from a square of pixels to a vector](slides/Phase_01_29_Patch_Embedding.webp)

![Slide 30: Why position has to be added](slides/Phase_01_30_Position.webp)

![Slide 31: Self-attention: patches ask each other for help](slides/Phase_01_31_Attention_Intuition.webp)

![Slide 32: Attention with numbers](slides/Phase_01_32_Attention_Math.webp)

![Slide 33: Multi-head attention: several conversations at once](slides/Phase_01_33_Multi_Head.webp)

![Slide 34: How far can one location see?](slides/Phase_01_34_Reach.webp)

![Slide 35: One street, two ways of processing it](slides/Phase_01_35_Side_By_Side.webp)

![Slide 36: What each design costs, and what it buys](slides/Phase_01_36_Tradeoffs.webp)

![Slide 37: SegFormer-B2 is not a conventional ViT](slides/Phase_01_37_Segformer_Vs_Vit.webp)

![Slide 38: Where these ideas live in DriveScene](slides/Phase_01_38_In_Drivescene.webp)

[Back to contents](#contents)

## Attention and SegFormer-B2

How our transformer is built, and what we actually ran.

![Slide 39: SegFormer: four resolutions instead of one](slides/Phase_01_39_Segformer_Stages.webp)

![Slide 40: Making attention affordable](slides/Phase_01_40_Efficient_Attention.webp)

![Slide 41: SegFormer-B2 as DriveScene runs it](slides/Phase_01_41_Segformer_Ours.webp)

![Slide 42: What is, and is not, held constant](slides/Phase_01_42_Fairness.webp)

[Back to contents](#contents)

## Measuring quality

What IoU means, and why simple accuracy misleads.

![Slide 43: IoU: how much do two shapes overlap?](slides/Phase_01_43_Iou.webp)

![Slide 44: Why 95% pixel accuracy proves very little](slides/Phase_01_44_Pixel_Accuracy.webp)

![Slide 45: Pooled score or average of images?](slides/Phase_01_45_Pooled.webp)

![Slide 46: A one-pixel shift can halve lane IoU](slides/Phase_01_46_Thin_Lines.webp)

[Back to contents](#contents)

## Results and failures

What the three models achieved, and where they still fail.

![Slide 47: Main result: three models on the same dev images](slides/Phase_01_47_Main_Result.webp)

![Slide 48: Why do two SegFormer numbers exist: 35.24% and 35.01%?](slides/Phase_01_48_Recovery.webp)

![Slide 49: The model finds lanes generously](slides/Phase_01_49_Precision_Recall.webp)

![Slide 50: Performance varies a lot between images](slides/Phase_01_50_Distribution.webp)

![Slide 51: How to read a gallery case: five panels](slides/Phase_01_51_Read_Gallery.webp)

![Slide 52: A typical daytime case: crosswalks count as lanes](slides/Phase_01_52_Typical_Case.webp)

![Slide 53: A failure worth studying: the dark, wet road](slides/Phase_01_53_Failure_Case.webp)

![Slide 54: From lane pixels to lane objects](slides/Phase_01_54_Lane_Slots.webp)

![Slide 55: The hidden bug: curve points are not corners](slides/Phase_01_55_Bezier.webp)

![Slide 56: CLRerNet: a careful negative result](slides/Phase_01_56_Clrernet.webp)

![Slide 57: Could classical image processing do it instead?](slides/Phase_01_57_Classical.webp)

[Back to contents](#contents)

## Limits and hand-off

What the results support, and what Phase 3 receives.

![Slide 58: Does a better mask help the next phases?](slides/Phase_01_58_Downstream.webp)

![Slide 59: What Phase 1 supports, and what it does not](slides/Phase_01_59_Limits.webp)

![Slide 60: Knowledge check, and the bridge to Phase 2](slides/Phase_01_60_Knowledge_Check.webp)

[Back to contents](#contents)

## Quick reference

This part keeps what is useful to look up, and what the slides do not cover or explain only in passing.

### Overlap, precision and recall by hand

A label marks 100 lane pixels. The model marks 90 pixels, and 60 of them are correct. So TP = 60 (correct), FP = 30 (extra) and FN = 40 (missed).

| Measure | Question | Calculation |
|---|---|---|
| IoU | How much do label and prediction overlap? | 60 / (60 + 30 + 40) = 46.2% |
| Precision | How many marked pixels are right? | 60 / 90 = 66.7% |
| Recall | How many labeled pixels were found? | 60 / 100 = 60.0% |

Correct background pixels do not count in any of the three. If the model must be more certain before it marks a lane, FP may fall, but FN may rise. That threshold must not be chosen on the test images.

### Rules to remember

- **Class weights change the training, not the score.** The definition of IoU stays the same.
- **Pixels without a label must not silently become background.** Otherwise the model learns that nothing is there.
- **A lane mask is not a lane line.** Some models describe each lane as a curve instead. They need labels in a matching form, so check the data before blaming the network.
- **An empty mask does not mean "no lane".** Later phases must keep this uncertainty.

### Practice questions

1. Why can very high pixel accuracy coexist with poor lane IoU?
2. Recompute the example IoU if TP=70, FP=20, FN=30.
3. What changes when we increase the lane-class loss weight?
4. Why can't a missing lane annotation be treated as proof of no physical lane?
5. Why is a dense semantic mask not yet a metric lane curve?

<details>
<summary><b>Show the answers</b></summary>

1. Background dominates, and pixel accuracy rewards true negatives. IoU excludes true negatives.
2. $70/(70+20+30)=0.5833$.
3. Incorrect lane predictions contribute more to the objective; performance may trade precision against recall. IoU definition stays fixed.
4. The reference can be incomplete; the physical object and the annotation are different.
5. The mask gives pixel labels only. Camera calibration, depth and a coordinate model are required to infer physical geometry.

</details>

### Where to find the evidence

- [Phase 1 report, pp. 5–8](Technical_Report.pdf#page=5): BDD100K, class imbalance, cross-entropy and IoU.
- [Phase 1 report, pp. 10–13](Technical_Report.pdf#page=10): SegFormer and metric interpretation.
- [Phase 1 report, pp. 18–20](Technical_Report.pdf#page=18): lane results and example context.
- [Phase 11 synthesis, pp. 10–11](../phase-11/Technical_Report.pdf#page=10): lane support audit.
- Read [Project Log](Project_Log.md) when studying the experiment chronology and exact checkpoint lineage.

### Image credits

- **BDD100K** (slides 1, 11, 25, 26, 28–30, 34, 35, 51, 52, 53 and 56): © 2018 The Regents of the University of California. See the [license and copyright notice](visuals/BDD100K_DATA_LICENSE.rst). The images were cropped, scaled and combined with DriveScene results.
