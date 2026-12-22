![FORMA. A narrow vase acquires a painted landscape. A round jug receives the motif while keeping its own profile and handle.](figures/forma.svg)

<sub>Concept illustration · Original drawings of the task, with the source mask omitted for clarity.</sub>

# Visual transformation by demonstration

**FORMA** is a computer vision model that transfers an edit from one subject to another. Given a single before-and-after example and a source mask, it locates the corresponding subject in a new image and constructs the edit in that scene.

In the illustration, the hills should wrap around the jug. The jug should keep its own shape, and its handle should stay bare. Copying the painted region from the narrow vase would bring the wrong outline with it.

Our final model, **V3 Analytical**, placed **6th** on the CH2 private leaderboard with a score of **0.68854** for Team FM.

[Model design](notes/model.md) · [Evaluation](notes/evaluation.md) · [Selected code](studies/) · [Aggregate results](evidence/summary.json)

## Three spatial questions

![A location on the original vessel, plausible contours, and an edit domain for adding a handle.](figures/regions.svg)

*Concept illustration.* Consider a different edit that adds a handle. The predicted point still belongs on the original vessel. Several outlines may plausibly describe it. The new handle needs room beyond all of them.

FORMA keeps these decisions separate. Each proposed image carries its own permitted edit region. Every pixel outside it must match the receiving image exactly. An incorrect region can still pass that check.

## Three generations

| Model | Main contribution | Local score |
| :--- | :--- | ---: |
| V1 | Dense visual correspondence and constrained editing | 0.68494 |
| V2 | Reasoning about visible material, occlusion and exposed background | 0.75834 |
| V3 Integrated | Stronger region estimates with optional generative editing | 0.76081 |
| **V3 Analytical** | **The same region estimates with analytical construction throughout** | **0.76532** |

These are reconstructed scores on 99 training examples with subject families held out of fitting. The private leaderboard used different examples. [How to read these numbers](notes/evaluation.md)

## Why the analytical model

In a matched comparison, the integrated model substituted a generated edit six times. Both alternatives used the same target point and region estimates. Analytical construction scored higher after final processing on all six under the primary local metric. Some generated images still looked more coherent. [The trade-off in detail](notes/evaluation.md#the-six-substitutions)

## Research materials

[Three short code studies](studies/) examine pixel preservation, edit transfer and family-level comparisons. Each includes synthetic examples where a plausible measurement can give the wrong impression.

This is a selective research release. The full inference system, training pipeline, fitted parameters, pretrained weights and competition data remain outside the repository.

[Project scope and credits](NOTICE.md)
