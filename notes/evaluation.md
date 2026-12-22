[FORMA](../README.md) / Evaluation

# Evaluating edit transfer

The local comparison asks how accurately each model locates the subject, transfers the demonstrated change and preserves the surrounding scene. A separate audit checks the delivered images for unintended changes outside the selected edit regions.

## Where the gain came from

The local reconstruction gives 30% weight to point localization, 50% to the transfer of the demonstrated change and 20% to background preservation. Transfer compares changes in masked CLIP embeddings. Preservation uses a perceptual distance based on LPIPS.

| Model | Location | Transfer | Preservation | Overall |
| :--- | ---: | ---: | ---: | ---: |
| V1 | 0.82557 | 0.50449 | 0.92510 | 0.68494 |
| V2 | 0.86836 | 0.61581 | **0.94966** | 0.75834 |
| V3 Integrated | **0.87623** | 0.61765 | 0.94559 | 0.76081 |
| V3 Analytical | **0.87623** | **0.62592** | 0.94744 | **0.76532** |

The largest step came with V2. Transfer alone accounted for about 0.056 of the 0.073 gain over V1. V3 Analytical made a smaller trade. Relative to V2, localization added 0.00236 and transfer added 0.00506. Preservation cost 0.00044. Values are rounded independently.

These are five-fold results on 99 training examples grouped into 55 approximate subject families. Each fold used parameters fitted on the other four. Design decisions drew on these examples over time, so fitting exclusions alone cannot give an independent estimate of generalization.

## How stable was the difference?

![V3 Analytical minus V2. The pooled mean is positive, but the resampling range crosses zero. The later folds have the widest range.](../figures/comparison.svg)

*Dots show paired means. Bars span the middle 95% of 10,000 resamples of whole subject families. Each example in a sampled family retains equal weight.*

V3 Analytical beat V2 on **53 of 99** examples and lost on **46**. The median gain was **0.00101**. Omitting any single family left a positive average gain, between 0.00506 and 0.00909. Resampling all 55 families with replacement gave a wider range, from −0.00086 to +0.01404. No single family explains the lead, but a different mix could change the ranking.

| Folds | Examples | Families | Weighted location change | Weighted image change | Total change |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Earlier three | 60 | 33 | +0.00554 | +0.00441 | +0.00995 |
| Later two | 39 | 22 | −0.00252 | +0.00492 | +0.00240 |

The image contribution combines transfer and preservation. Its sign held across both groups. The localization advantage reversed. With center cropping in the reconstructed evaluator, the later group's overall difference also reversed to −0.00145. Both groups belong to the same 99-example comparison.

## The six substitutions

V3 Integrated selected a generated edit on six examples. A matched comparison rendered those same examples analytically with the same target point, region estimates, fitted parameters and adjustment budget. Two unchanged controls reproduced the original results. The other 93 examples already used analytical rendering.

| Mean image contribution on the six cases | Analytical | Integrated |
| :--- | ---: | ---: |
| Before adjustment | 0.34930 | 0.30605 |
| As delivered | **0.53487** | 0.46054 |

The image contribution has a maximum of 0.70. Generated edits started ahead twice. After adjustment, analytical construction led on all six under the primary local metric, worth **+0.00451** across all 99 examples. The comparison measures the effect of replacing the construction and carrying it through delivery. The six cases were selected by the integrated model's own decision rule.

There is an important counterexample. In an unblinded visual review, a generated laughing face retained coherent eyes and mouth where the analytical version distorted them. The score still favored the analytical result. Agreement between feature changes can miss a broken relationship between parts.

## What the delivery checks establish

The separate deployment audit verified 99 encoded predictions and replayed all 99 final choices. Across **5,538,526** pixels outside the declared edit regions, **zero** changed. This check compares the delivered image with its input outside a region the model selected. The local perceptual metric uses an annotated region. The two boundaries can disagree.

The [aggregate record](../evidence/summary.json) separates the local comparison from the delivery audit. [Arithmetic tests](../tests/test_evidence.py) check the published totals. The [paired analysis](../studies/paired.py) implements the family resampling calculation on supplied measurements.

The [cap example](../README.md#checkerboard-transfer) comes from a separate 60-example development run. The cap family was excluded from the fit for that fold. V3 used the analytical renderer without invoking the optional generative editor. This example was selected for illustration and contributes no additional evidence to the 99-example comparison.
