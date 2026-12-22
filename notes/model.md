[FORMA](../README.md) / Model design

# Transferring an edit between subjects

The painted vase shows both the landscape and the way it curves around a narrow surface. Copying that patch onto a wider jug would also copy the vase’s curvature. The goal is to preserve the motif while adapting it to the jug.

![Two vessels receiving the same motif across different widths.](../figures/forma.svg)

*Task illustration. The narrow vase and wide jug are drawings.*


## Inputs and outputs

Each problem supplies three RGB images and a source mask. The images are 256 × 256 pixels. The model returns a point in the original receiving image and an edited RGB image of the same size.

| Evidence | What it establishes | What remains uncertain |
| :--- | :--- | :--- |
| Source image and mask | The relevant part before the change | Which properties will change |
| Edited source | One realized transformation | How that transformation should adapt to a new shape |
| Receiving image | Available surfaces, edges, background and context | Which visible region plays the corresponding role |

## What the model learns

Training provides target masks, but no correct edited version of the receiving image. That distinction shapes how FORMA uses its evidence.

- **Across examples**, frozen pretrained networks provide visual correspondence, segmentation and scene completion. FORMA learns how to interpret the spatial evidence by comparing it with annotated training masks.
- **Within an example**, the model estimates the requested change from the before-and-after pair. No text instruction is supplied. The receiving scene constrains the surfaces, boundaries and appearance of the result.

For instance, a training mask can teach the model how much of a bird belongs to the target. It cannot say which markings should pass from one wing to another. That evidence has to come from the demonstration.

## From correspondence to construction

### V1 · Locate a counterpart

V1 compares visual features across images and uses segmentation to identify a likely counterpart. A learned calibration estimates where the target lies. The renderer uses that estimate to constrain the edit.

A point provides a compact localization answer. It loses information about disconnected parts. Two handles and a patch between them can have exactly the same centroid while sharing no pixels. This case is captured in the [geometry tests](../tests/test_studies.py).

### V2 · Reason about what remains visible

A patch that turns pale could be a newly painted surface or an opening through which a pale background has become visible. Those explanations can look alike in the demonstration and require very different outputs on a second subject.

V2 introduces explicit reasoning about material and visibility. A surface edit can preserve the receiving subject's shading and geometry. If something disappears, newly exposed pixels have to agree with the receiving scene. If something arrives, its placement and its contact with existing surfaces matter.

### V3 · Separate evidence about shape from the effects of an edit

V3 considers how several spatial interpretations agree, including alternatives that recover disconnected parts. A wider estimate of the original object, for instance, need not shift where a new handle attaches.

![Location, observation uncertainty and intervention shown separately for a change that adds a handle.](../figures/regions.svg)

*The dashed contour in the last panel represents the original vessel. The orange region includes the new handle and its contact area.*

Two configurations share this spatial interpretation.

- **Integrated** can use a vision-language model and a generative image editor to propose an alternative to the analytical rendering.
- **Analytical** always constructs the edit from estimates of surface appearance and visibility in the new scene. Pretrained visual features and learned calibration still guide localization.

Both configurations refine the proposed appearance and evaluate the delivered pixels. Their [matched comparison](evaluation.md#the-six-substitutions) isolates the effect of the optional substitution with the spatial evidence held fixed.

## What pixel preservation guarantees

Let $T$ be the original receiver, $Y$ the delivered image and $H$ a declared set of editable pixels. A valid delivery satisfies

$$
Y(p) = T(p) \quad \text{for every } p \notin H.
$$

A one-level difference in one color channel violates the invariant. The [exterior audit](../studies/regions.py) checks this on integer pixels.

The semantic question remains separate. If the region includes a strip of background by mistake, the system can change that strip and still satisfy the invariant. The region must therefore be assessed independently of the pixels changed by the renderer. Defining it after the fact from those pixels would make the check circular.

[Evaluation and limitations →](evaluation.md)
