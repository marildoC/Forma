![FORMA · Image editing by example. A sunset painted on a vase follows the curve of a wider jug, leaving its handle bare.](figures/forma.svg)

<sub>Task illustration · Source mask omitted for clarity.</sub>

**FORMA** transfers visual edits between subjects without a text prompt. Given one before-and-after pair and a mask marking the source subject, it finds the corresponding subject in a new image and adapts the edit to its shape and appearance.

[Model design](notes/model.md) · [Results](notes/evaluation.md) · [Code](studies/) · [Metrics](evidence/summary.json)

## Checkerboard transfer

The demonstration adds a checkerboard to a cap’s brim. On a second cap, FORMA has to fit the pattern to a different curve while preserving the crown and background.

<p align="center">
  <img src="figures/cap-demonstration.png" width="384" alt="Demonstration. A plain blue cap before and after the addition of a black-and-white checkerboard to its brim.">
  <img src="figures/cap-result.png" width="384" alt="Transfer. A different blue cap and the V3 Analytical prediction, with the checks following the curve of its brim.">
</p>

<sub>Selected development example · Original 256 × 256 inputs and unretouched V3 Analytical prediction.</sub>

The checkerboard follows the curve of the brim and becomes less regular near the left edge. FORMA changed **4,903 pixels** and preserved the other 60,633 exactly.

## What the model learns

FORMA learns to locate subjects using annotated masks and features from frozen vision transformers. The training set contains no edited target images. Each demonstration defines the change to apply.

[Locating the subject and deciding where to edit](notes/model.md#from-correspondence-to-construction) are separate decisions. The checkerboard belongs on just one part of the cap. Adding a handle to a vessel can require changing pixels beyond its original outline.

## Three generations of FORMA

**V3 Analytical** is the final model. The local comparison uses 99 training examples and a reconstructed metric. Five-fold cross-validation keeps every subject family in a single fold.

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

Both V3 variants predicted the same locations. Analytical rendering scored higher on [all six examples](notes/evaluation.md#the-six-substitutions) where V3 Integrated selected a generated edit. One case illustrates the metric’s limits. The generated edit preserved a laughing expression while the higher-scoring analytical result distorted the eyes and mouth.

## Evaluation code

The [Python studies](studies/) examine pixel preservation, edit transfer and family-level comparisons. They include [tests](tests/) on synthetic examples and aggregate results.

The full model, fitted parameters and remaining data stay private. [Scope and credits](NOTICE.md)
