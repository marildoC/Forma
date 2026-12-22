[FORMA](../README.md) / Selected code

# Three ways a good number can mislead

These small Python and NumPy studies isolate measurements from the project. Every example here uses invented values. No predictions or model assets are needed.

### A correct center can belong to empty space

Two handles sit on opposite sides of a pot. Their joint centroid falls between them. A patch at that center can have **zero** overlap with the handles and still give the same point. A separate exterior check compares every RGB pixel outside a declared region, including single-channel changes.

[Geometry and pixel audit](regions.py) · [Synthetic cases](../tests/test_studies.py)

### Doubling a change can leave its score unchanged

For a demonstrated feature change of $(2, 0)$, a realized change of $(1, 0)$ scores **0.5**. Both $(2, 0)$ and $(6, 0)$ score **1.0**. The measurement discounts a weak response and saturates in the other direction. It cannot certify that the intensity of a color is correct.

[Transfer alignment](transfer.py) · [Vector cases](../tests/test_studies.py)

### The unit of analysis can reverse a ranking

Three examples of one subject family each improve by 0.10. A single example of a second family declines by 0.20. The average example gains **0.025**. The average family loses **0.05**.

The study keeps the competition's per-example weighting but resamples entire families together. The distinction matters whenever a subject appears repeatedly.

[Paired comparisons](paired.py) · [Grouped cases](../tests/test_paired.py) · [Results and limitations](../notes/evaluation.md)
