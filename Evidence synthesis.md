# Evidence synthesis

| Thesis question | Closest tested precedent | Evidence boundary | Proposed comparison |
| --- | --- | --- | --- |
| Can patterned clay control shaping time and curvature? | [[Studies/P13 HygroShell\|HygroShell]] monitors moisture and curvature. [[Studies/P17 Hydric performance of timber–earth walls\|Hydric performance]] studies moisture transfer at assembly scale. [[Studies/P19 Controlled shaping through clay shrinkage\|Clay shrinkage]] uses differential drying to form a surface. | The precedents test related mechanisms under different geometries and boundary conditions. | Compare bare timber, timber with moisture-isolated clay of the same mass, and timber with direct-contact clay patterns under matched RH and temperature. Measure contact moisture, curvature and time to target. |
| Does continuous fibre preserve target curvature? | [[Studies/P12 Embraced Wood\|Embraced Wood]] wraps reclaimed-timber composites. [[Studies/P13 HygroShell\|HygroShell]] and [[Studies/P14 Wangen Tower\|Wangen Tower]] stabilize curved timber with locking layers. [[Studies/P18 Bond behaviour of wood reinforcement in a clay matrix\|Bond behaviour]] measures local load transfer. | The fibre wrapping and the locking precedents address different functions. Evidence for fibre retention after cycles in the thesis assembly is open. | Compare unlocked timber, the reference plywood lock, and fibre winding under the same humidity cycles. Report curvature drift, winding-induced deformation, slip and damage. |
| When is the assembly ready for winding? | [[Studies/P13 HygroShell\|HygroShell]] uses sensor observations before locking, and [[Studies/P15 ReSidual\|ReSidual]] links resource variability to production planning. | Timber geometry and clay resistance may become acceptable at different times. | Compare fixed-time winding against a state-based rule using curvature error, rate of change and a clay load-readiness test calibrated to winding pressure. |

The [[State of the art|state-of-the-art map synthesis]] adds two fabrication comparators to the timing experiment. Compare fixed timing, timing calibrated from prior geometry measurements ([[Studies/R21 Toolpath calibration for robotic clay printing|R21]]) and timing updated by measurements on the current specimen. Use the hold and inspection precedent from [[Studies/R20 Robotic Reversible Timber Beam|R20]] when a measured state falls outside its acceptance condition.

```mermaid
flowchart TD
  A["Measure curvature and clay readiness"] --> B{"Both acceptance criteria met?"}
  B -->|Yes| C["Wind and record tension"]
  B -->|No| D["Wait or adjust conditions"]
  D --> A
  C --> E["Check deformation and interface damage"]
```

Use specimen IDs to join material formulation, conditioning history, measured states, fabrication decisions and post-lock outcomes. Store the decision threshold and its version with each run so the same experiment can be interpreted across revisions.

## Research graph preview

![[Research Graph/Research Evidence.base#Research clusters]]
