# Timber–Earth Interaction and Fabrication Timing

What changes when unfired clay is applied before, during or after the moisture-driven shaping of a thin timber bilayer?

## Established evidence

- **Moisture movement and storage.** [[Interactions/Extractions/Moisture buffering in timber–earth walls|Fouchal et al.]] quantify hygric response at material and wall scales. [[Interactions/Extractions/Rain wetting at timber–infill junctions|Initial monitoring]] resolves depth and junction differences through resistance-based measurements. Oak readings at other locations serve as proxies. [[Interactions/Extractions/Borate migration across wood and clay|Brisebois et al.]] show borate transfer and retention gradients across treated wood and clay in sealed moulds. Chemical concentration and moisture content are separate measurements.
- **Load transfer and failure.** [[Interactions/Extractions/Wood reinforcement pull-out in clay|Wood rod pull-out]] provides axial slip and cracking evidence, while [[Interactions/Extractions/Timber–earth connector slip and slab deflection|Timber–earth connector and component tests]] compare connector response. Keep load capacity, slip stiffness and residual slip separate. [[Interactions/Extractions/Drying gaps at timber–earth connections|Prototype connection observations]] document residual gaps even where some profiles or fasteners restrain separation.
- **Cyclic and long-term observations.** [[Interactions/Extractions/Cyclic slip in timber–rammed-earth joints|Cyclic joint tests]] and [[Interactions/Extractions/Timber confinement under cyclic shear|Cyclic panel tests]] characterize mechanical response. [[Interactions/Extractions/Seasonal moisture in timber infill panels|Six-year monitoring]] provides evidence of environmental exposure. These datasets address different failure mechanisms.

## Transferable mechanisms

- **Moisture regulation.** Wet clay can alter the available water and the drying boundary at the face it covers. [[Interactions/Extractions/Moisture buffering of exposed timber|Timber–air buffering]] provides a boundary-condition comparator. Wet contact requires its own measurements of the direction and timescale of transfer.
- **Deformation drive and mechanical restraint.** [[Interactions/Extractions/Clay shrinkage on a carrier|Clay shrinkage on a carrier]] and [[Interactions/Extractions/Curvature from incompatible strains|Programmed material incompatibility]] suggest mechanisms for interpreting asymmetric strain. [[Interactions/Extractions/Humidity-driven wood actuation|Wood actuators and graded compliance]] suggests separating actuation from resistance. Each uses its own materials and processing conditions.
- **Shape locking.** [[Interactions/Extractions/Fibre slip in timber–clay beams — Embraced Wood|Embraced Wood]] distinguishes the roles of the timber, continuous fibre and clay during assembly and in the slip investigation. [[Interactions/Extractions/HORTUS|HORTUS]] documents forming and drying in a built floor. [[Structural monitoring of HORTUS|The HORTUS-inspired model]] treats structural and fire requirements numerically. Shape retention during moisture re-equilibration is a separate outcome to measure.

## Contradictory or incomplete evidence

- [[Interactions/Extractions/Rain wetting at timber–infill junctions|The initial Historic England publication]] reported no evidence of interstitial condensation in the early window. [[Interactions/Extractions/Condensation risk in timber-frame retrofits|The four-year publication]] and [[Interactions/Extractions/Seasonal moisture in timber infill panels|the extended report]] describe later indications in wattle and daub and wood fibre/wood wool. The observations share a test programme and the later interpretation remains conditional.
- [[Interactions/Extractions/Shrinkage of timber repair mortars|The repair-mortar study]] shows why multiple responses matter. The lime-modified mix reduces reported linear shrinkage, and the lime–casein mix has higher vapour resistance and volumetric shrinkage. Component-scale results do not resolve restrained timber contact.
- [[Interactions/Extractions/Timber–earth connector slip and slab deflection|The structural component extraction]] separates small-scale push-out modulus from measured full-scale deflection and the calculated timber-only reference. Study R11 reuses the tests and extends the modelling. [[Interactions/Extractions/HORTUS|The HORTUS extraction]] has production figures whose measurement stage and basis need confirmation.

## Research gaps in this collection

- No matched before/during/after experiment that records wood moisture on both faces, clay moisture loss, signed curvature and interface damage on the same specimen.
- Sparse evidence for restrained shrinkage across and along the timber grain under controlled wetting and drying, including changes in contact area or sliding during single-edge curvature.
- No verified service-life comparison of the proposed curved timber–clay geometry under moisture cycles and sustained loads. Wall monitoring and short cyclic loads motivate separate durability and creep protocols.
- Limited evidence of a fabrication sequence that uses measured material state, uncertainty and recovery to select the next robotic action.

## Thesis hypotheses

1. **Before shaping.** Wet clay applied to an equilibrated flat blank will change through-thickness moisture gradients. The coated face, layup and fibre direction will determine the resulting sign and magnitude of curvature.
2. **During shaping.** Applying clay at a measured curvature rate will change the trajectory through moisture exchange, evolving adhesion and shrinkage restraint. Contact isolation will help distinguish these effects.
3. **After shaping.** A stable curved blank with set clay or a separate mechanical lock will retain more curvature after moisture re-equilibration than an uncoated blank under the same exposure. Debonding and cracking may reverse that benefit.

## Proposed physical experiments

| Experiment | Controlled comparison | Readout |
| --- | --- | --- |
| Moisture exchange | Uncoated wood, water-only contact, direct wet clay and identical wet clay separated by a moisture barrier. Include a barrier-only control and account for differences in adhesion and added mass. | Face-specific wood MC, clay mass loss, ambient RH and temperature, signed curvature and response delay. |
| Application timing | Same timber layup, grain direction, paste and coverage before curvature, during measurable curvature change and after stability. Use matched uncoated specimens and independent replicates. | Peak curvature, curvature rate, grain-aligned displacement, slip, crack onset and residual curvature after equilibration. |
| Shape locking and durability | Compare bonded clay and separate mechanical locking under documented RH cycles. Apply sustained load in a separate series. | Residual curvature, interface stiffness, crack growth, cumulative slip and creep. |

## Sensing and monitoring

Synchronize wood moisture near both faces, chamber RH and temperature, specimen mass and multi-view geometry. Track curvature along/across grain and at the curved and restrained edges. Use DIC or tracked markers for interface slip and crack opening. Calibrate moisture estimates to material and temperature. Record the face, depth and location with each reading. Use witness clay samples to distinguish drying from redistribution when a mass measurement alone cannot identify the pathway.

## Adaptive fabrication

The [[State of the art|radial map synthesis]] identifies a gap within the mapped timber–earth literature. [[Studies/R20 Robotic Reversible Timber Beam|R20]] provides a precedent for a measured assembly check and operator intervention. [[Studies/R21 Toolpath calibration for robotic clay printing|R21]] provides a precedent for calibrating toolpaths from measured geometry before a run. Include a pre-calibrated schedule alongside fixed timing and current-specimen feedback so the trials can isolate the benefit of updating the decision during fabrication.

Start each trial with a recorded initial wood MC spread and paste water content. Share curvature, curvature rate, local moisture and interface condition with the controller as timestamped observations with confidence bounds. Permit deposition, hold, or inspection when observations meet the stage condition. Evaluate success after material re-equilibration and an unloaded geometry check. Compare state-based decisions to a fixed-time baseline. Derive decision thresholds from replicated trials.

## Research graph preview

![[Research Graph/Research Evidence.base#Research clusters]]

## Animated deck synthesis

The reviewed cases leave open how material feedback can guide fabrication of timber–earth hybrids as they change shape.

**Research question** · How can adaptive fabrication use timber–earth interactions to form and retain a target shape?

1. **Shape formation and retention.** Test how clay placement and moisture exchange affect shape through humidity cycles.
2. **Adaptive fabrication.** Use a semantic model to turn material feedback into fabrication decisions.

[[Research Graph/Radial Research Index|Browse the research and project records]]
