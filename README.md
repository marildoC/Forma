![FORMA · Image editing by example. A sunset painted on a vase follows the curve of a wider jug, leaving its handle bare.](figures/forma.svg)

<sub>Concept illustration of the task. The source mask is omitted for clarity.</sub>

**FORMA** transfers visual edits between subjects without a text prompt. Given a single before-and-after pair and a source mask, it locates the corresponding subject in a new image and adapts the edit to its shape and appearance.

**V3 Analytical** placed **6th** on the CH2 private leaderboard with a score of **0.68854**.

[Model design](notes/model.md) · [Results](notes/evaluation.md) · [Code](studies/) · [Metrics](evidence/summary.json)


## What the model learns

FORMA learns to locate subjects using annotated masks and features from frozen vision transformers. The training set contains no edited target images. The model must infer the requested change from each demonstration.

The model treats [locating the subject and deciding where to edit](notes/model.md#from-correspondence-to-construction) as separate problems. The sunset should wrap around the jug and leave its handle bare. Adding a handle to a vessel would require changing pixels beyond its original outline.

## Three generations of FORMA

The scores below use a local reconstruction of the CH2 metric on 99 training examples. Five-fold cross-validation kept each subject family in a single fold.

| Model | Approach | Local score |
| :--- | :--- | ---: |
| V1 | Dense visual correspondence | 0.68494 |
| V2 | Material and visibility modeling | 0.75834 |
| V3 Integrated | Refined localization with optional generative editing | 0.76081 |
| **V3 Analytical** | **V3 localization with analytical rendering** | **0.76532** |

![Weighted score changes for V3 Analytical relative to V2. Transfer gained 0.005056, localization gained 0.002362 and preservation lost 0.000444.](figures/score-change.svg)

**Edit transfer accounted for most of the gain over V2.** V3 Analytical led on 53 of 99 examples. [Resampling subject families](notes/evaluation.md#how-stable-was-the-difference) showed that a different mix of subjects could reverse the ranking.

Background preservation declined slightly. In a [separate audit of 99 delivered images](notes/evaluation.md#what-the-delivery-checks-establish), all 5,538,526 pixels outside the model’s chosen edit regions stayed unchanged. That check cannot detect a region that includes too much background.

### Why analytical rendering?

Both V3 variants predicted the same locations. In the [six cases](notes/evaluation.md#the-six-substitutions) where V3 Integrated selected a generated edit, analytical rendering scored higher each time. Visual review revealed a limitation of the metric. In one case, the generated edit preserved a laughing expression while the higher-scoring analytical result distorted the eyes and mouth.

## Evaluation code

The [Python studies](studies/) examine pixel preservation, edit transfer and family-level comparisons. They include [tests](tests/) on synthetic examples and aggregate results.

The full model, fitted parameters and competition data remain private. [Scope and credits](NOTICE.md)
