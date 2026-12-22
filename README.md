![FORMA · Image editing by example. A sunset painted on a vase follows the curve of a wider jug, leaving its handle bare.](figures/forma.svg)

<sub>Task illustration · Source mask omitted for clarity.</sub>

We built **FORMA** to transfer visual edits between subjects without a text prompt. Given one before-and-after pair and a mask marking the source subject, FORMA finds its counterpart in a new image and applies the edit.

Team FM placed **6th** on the CH2 private leaderboard with **V3 Analytical**, scoring **0.68854**.

[Model](notes/model.md) · [Evaluation](notes/evaluation.md) · [Code](studies/) · [Metrics](evidence/summary.json)

## What the model learns

We trained FORMA to locate subjects using annotated masks and features from frozen vision transformers. The training set contains no edited target images. Each demonstration supplies the evidence for what should change.

Even a perfect mask leaves a decision open. In the illustration, the sunset should wrap around the jug and leave the handle bare. An edit that adds a handle would need to reach beyond the original silhouette. [How FORMA handles shape and visibility](notes/model.md#from-correspondence-to-construction)

## Three generations of FORMA

We compared four configurations on 99 training examples using a local reconstruction of the CH2 metric. Each of five folds held out entire subject families from fitting.

| Model | Approach | Local score |
| :--- | :--- | ---: |
| V1 | Dense visual correspondence | 0.68494 |
| V2 | Material and visibility modeling | 0.75834 |
| V3 Integrated | Refined localization with optional generative editing | 0.76081 |
| **V3 Analytical** | **V3 localization with analytical rendering** | **0.76532** |

![Weighted score changes for V3 Analytical relative to V2. Transfer gained 0.005056, localization gained 0.002362 and preservation lost 0.000444.](figures/score-change.svg)

**Edit transfer accounted for most of the gain over V2.** Background preservation declined slightly. V3 Analytical led on 53 of 99 examples. [Resampling subject families](notes/evaluation.md#how-stable-was-the-difference) showed that a different mix of subjects could reverse the ranking.

### Why we chose analytical rendering

Both V3 variants predicted the same locations. V3 Integrated chose a generated edit in [six cases](notes/evaluation.md#the-six-substitutions). The analytical result scored higher in all six, even when the metric missed a visible flaw. In one case, the generated edit preserved a laughing face while the analytical version distorted the eyes and mouth.

## Research code

The [Python studies](studies/) examine pixel preservation, edit transfer and family-level comparisons. They include [tests](tests/) on synthetic examples and aggregate results.

The full model, fitted parameters and competition data remain private. [Scope and credits](NOTICE.md)
