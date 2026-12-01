# Material selection criteria and evidence plots

**Current format:** [All-material spiderweb plots and definitions](Material-Spiderweb-Plots.md). Research relevance has been removed from the timber and fibre axes; source metadata remains separate.

Updated 1 December 2026. **28 criteria: 8 timber, 12 clay/earth and 8 fibre.** The current order is a proposed test sequence, not a fully measured performance ranking. This register makes both the reasons already used and the unresolved validation criteria explicit.

[Selection conclusion](Material-Review-Conclusion.md) · [Experimental evidence](Experimental-Evidence.md) · [Plot data](../data/material-criteria.json) · [CSV observations](../Figures/material-criteria/observations.csv)

## How to read the plots

Numeric plots reproduce reported values with units and source IDs. Categorical plots distinguish measurements, observations, related context/preparation and missing comparable evidence. These categories are **evidence types, not ordinal material scores**. In categorical plots, hollow markers mean missing evidence, never zero performance. In endpoint plots, hollow/filled markers indicate initial/final values. No smooth curves are inferred from endpoint data. “Missing” refers to the current reviewed extraction, not all scientific literature.

Immediate gates: establish wood water uptake, measurable actuation and donor-to-wood transfer. Screening criteria decide whether that behaviour is repeatable and mechanically usable. Later gates concern cycling and locking. Evidence and feasibility guide experimental sequencing when performance is unresolved. No numerical weights or radar scores are assigned.

## What changes in the interpretation

Beech → spruce → pine remains the initial stock-testing sequence, but no paste-wetting speed ranking is established. Type 209 → FT-A 161 → B128 remains provisional; the supplier shrinkage figures apply to unmodified bodies, **not our sanded recipes**. ClayTec adhesive mortar → Fein 06 → local earth remains a structural screening order; a dry compression ranking is not a combined-actuator ranking. Jute → flax → sisal is a winding-test sequence; the preliminary wrapped-beam strengths differ from intrinsic strand tensile strengths.

Procurement and preparation burden includes availability, delivered cost, lead time and laboratory effort. These practical subcriteria have no matched dataset here and therefore do not justify a numerical ranking. Environmental performance and fire performance have not been used to rank this immediate shortlist; evaluating them would require a separately defined scope and evidence.

## Source register

- **S1** — [Grönquist et al. 2018 — thin beech bilayers](https://doi.org/10.1371/journal.pone.0205607). Research; Methods; Table 1; Fig. 3; results.

- **S2** — [Grönquist et al. 2019 — large-scale beech/spruce bilayers](https://pmc.ncbi.nlm.nih.gov/articles/PMC6744262/). Research; Fig. 2; Results; experimental methods.

- **S3** — [Trummer et al. 2022 — Timber Earth Slab](https://www.researchgate.net/publication/363553084_Digital_Design_and_Fabrication_Strategy_of_a_Hybrid_Timber-Earth_Floor_Slab). Research; Section 3.3.2; 28-day moisture observations.

- **S4** — [Asa et al. 2024 — Embraced Wood](https://www.researchgate.net/publication/377934398_Embraced_Wood_Circular_construction_method_for_composite_long-span_beams_from_unprocessed_reclaimed_timber_fibers_and_clay). Research; Sections 3.1–3.1.3; Tables 1–2; preliminary unreplicated screening.

- **S5** — [Gosch et al. 2022 — controlled clay-shrinkage shaping](https://www.researchgate.net/publication/363925739_A_controlled_shaping_method_through_the_shrinkage_of_clay). Research; Sections 2.1.1–2.3.

- **S6** — [Goerg & Schneider — Type 209 sheet](https://www.goerg-schneider.de/fileadmin/goergschneider/downloads/giessmasse/209%20D.pdf). Manufacturer; Drying shrinkage; not fired absorption.

- **S7** — [Wolbring — FT-A 161 product specification](https://shop.keramikbedarf-online.de/Tonmehl-weiss-fett-FT-A-161/1-FTA). Supplier; Drying shrinkage; supplier preparation description.

- **S8** — [Bodmer — B128 fine](https://www.bodmer-ton.ch/en/product/b128-fine). Manufacturer; Wet-prepared unchamotted body; drying shrinkage.

- **S9** — [ClayTec — adhesive mortar 13.555](https://claytec-lehm-in-bestform.px.media/plk/dB/Lehmklebe-undArmiermrtelProduktblatt.pdf). Manufacturer; September 2026 sheet, page 2.

- **S10** — [ClayTec — Fein 06](https://claytec-lehm-in-bestform.px.media/plk/W1/Lehm-Oberputzfein06Poduktblatt.pdf). Manufacturer; September 2026 sheet, page 2.

- **S11** — [Takahashi et al. 2024 — HygroShell structural design and construction](https://app.iass2024.org/files/IASS_2024_Paper_440.pdf). Research; 20 mm spruce actuation; five-day monitored deployment; existing vault extraction.

- **S12** — [Co-design of a natural fibre–timber hybrid structural system](https://pubmed.ncbi.nlm.nih.gov/41776253/). Research; Flax composite benchmark in existing evidence matrix; not a new dry-lock result.

- **S13** — [Ming et al. — Impact Printing](https://doi.org/10.1089/3dp.2021.0068). Research; Materials and Methods — Material characterization: B128 plus reported 25% fine grog (0–0.2 mm).

## Timber

| Plot | Criterion | Role |
| --- | --- | --- |
| [T01](../Figures/material-criteria/T01.svg) | Moisture uptake from the donor | Immediate gate |
| [T02](../Figures/material-criteria/T02.svg) | Response speed | Immediate gate |
| [T03](../Figures/material-criteria/T03.svg) | Actuation magnitude and sensitivity | Immediate gate |
| [T04](../Figures/material-criteria/T04.svg) | Repeatability and stock variability | Screening |
| [T05](../Figures/material-criteria/T05.svg) | Wood and glue-line integrity | Screening |
| [T06](../Figures/material-criteria/T06.svg) | Reversibility and moisture-cycle drift | Later gate |
| [T07](../Figures/material-criteria/T07.svg) | Specimen preparation and comparability | Feasibility |
| [T09](../Figures/material-criteria/T09.svg) | Procurement and preparation burden | Feasibility |

### T01 — Moisture uptake from the donor

**Measure:** Wood MC gain; measured independently of paste. **Role:** Immediate gate.

![[Figures/material-criteria/T01.svg]]

**Finding for selection:** Wet earth can supply water to wood; species ordering remains untested.

**Limits:** Endpoints over 28 days; covered/humidified slab. Not veneer kinetics. No interpolated time series.

**Sources:** S3.

### T02 — Response speed

**Measure:** Time to a declared curvature threshold under paste wetting. **Role:** Immediate gate.

![[Figures/material-criteria/T02.svg]]

**Finding for selection:** The fastest species cannot yet be identified.

**Limits:** Observation windows are not response-time measurements; thickness and exposure differ.

**Sources:** S1, S11.

### T03 — Actuation magnitude and sensitivity

**Measure:** Curvature at reported 48 h endpoint. **Role:** Immediate gate.

![[Figures/material-criteria/T03.svg]]

**Finding for selection:** Bilayer geometry changes curvature markedly within one species.

**Limits:** Drying at 35% RH, 20 °C; r = passive / total thickness. Not the proposed veneer layup.

**Sources:** S1.

### T04 — Repeatability and stock variability

**Measure:** Replicated curvature / uptake variance at matched conditions. **Role:** Screening.

![[Figures/material-criteria/T04.svg]]

**Finding for selection:** Rank stocks after replicated wetting tests, not by species name alone.

**Limits:** Replication exists in related tests; no common species-level coefficient of variation is available.

**Sources:** S1, S2.

### T05 — Wood and glue-line integrity

**Measure:** Cracking or delamination during actuation. **Role:** Screening.

![[Figures/material-criteria/T05.svg]]

**Finding for selection:** Both tested species passed that drying regime; verify the wet-contact layup.

**Limits:** 15–45 mm total bilayers. Does not validate 0.6 + 0.6 mm plies under paste wetting.

**Sources:** S2.

### T06 — Reversibility and moisture-cycle drift

**Measure:** Residual curvature and bond damage across wet–dry cycles. **Role:** Later gate.

![[Figures/material-criteria/T06.svg]]

**Finding for selection:** No durability ordering is supported for this assembly.

**Limits:** Missing in the reviewed extraction does not mean absent from all wood literature.

**Sources:** S1, S2, S4.

### T07 — Specimen preparation and comparability

**Measure:** Documented grain, layer ratio, thickness and adhesive. **Role:** Feasibility.

![[Figures/material-criteria/T07.svg]]

**Finding for selection:** Beech has the most directly reusable thin-bilayer protocol.

**Limits:** Preparation evidence, not a strength or speed score. Match geometry and growth-ring orientation.

**Sources:** S1, S2, S4.

### T09 — Procurement and preparation burden

**Measure:** Matched raw veneer: thickness, stock, price and lead time. **Role:** Feasibility.

![[Figures/material-criteria/T09.svg]]

**Finding for selection:** Availability can reorder the pilot only after stock is confirmed.

**Limits:** Existing buying links are not verified comparative prices, stock or laboratory preparation times.

**Sources:** S1, S2, S4.

## Clay and Earth

| Plot | Criterion | Role |
| --- | --- | --- |
| [P01](../Figures/material-criteria/P01.svg) | Actual water delivery into timber | Immediate gate |
| [P02](../Figures/material-criteria/P02.svg) | Delivery rate and usable wet-contact duration | Immediate gate |
| [P03](../Figures/material-criteria/P03.svg) | Water inventory and reporting basis | Screening |
| [P04](../Figures/material-criteria/P04.svg) | Workability and deposition compatibility | Screening |
| [P05](../Figures/material-criteria/P05.svg) | Wet shape retention and indentation resistance | Screening |
| [P06](../Figures/material-criteria/P06.svg) | Dry mechanical performance | Screening |
| [P07](../Figures/material-criteria/P07.svg) | Drying shrinkage and cracking risk | Screening |
| [P08](../Figures/material-criteria/P08.svg) | Adhesion and interface reliability | Screening |
| [P09](../Figures/material-criteria/P09.svg) | Compatibility with timber actuation | Immediate gate |
| [P10](../Figures/material-criteria/P10.svg) | Wet–dry durability and rewetting stability | Later gate |
| [P11](../Figures/material-criteria/P11.svg) | Composition control and reproducibility | Evidence |
| [P12](../Figures/material-criteria/P12.svg) | Procurement and preparation burden | Feasibility |

### P01 — Actual water delivery into timber

**Measure:** Wood and earth moisture endpoints in one slab study. **Role:** Immediate gate.

![[Figures/material-criteria/P01.svg]]

**Finding for selection:** Transfer is plausible; none of C1–C3 / E1–E3 is yet validated on veneer.

**Limits:** Different material moisture bases; arrows show within-material change only. Do not equate the percentages.

**Sources:** S3.

### P02 — Delivery rate and usable wet-contact duration

**Measure:** Uptake flux / time-resolved donor-to-wood transport. **Role:** Immediate gate.

![[Figures/material-criteria/P02.svg]]

**Finding for selection:** Water release speed must be measured; high water storage is insufficient.

**Limits:** The slab endpoints do not establish early-time release rates for these recipes.

**Sources:** S3, S5, S7, S8, S9, S10.

### P03 — Water inventory and reporting basis

**Measure:** Published preparation water / dry solids. **Role:** Screening.

![[Figures/material-criteria/P03.svg]]

**Finding for selection:** Higher preparation water is not evidence of faster delivery or better strength.

**Limits:** Ranges refer to different bodies and applications; proposed 25/30/35 g ladders are not published results.

**Sources:** S5, S9, S10.

### P04 — Workability and deposition compatibility

**Measure:** Extrusion or thin-layer preparation demonstrated. **Role:** Screening.

![[Figures/material-criteria/P04.svg]]

**Finding for selection:** Qualify deposition on the intended apparatus; process precedents differ.

**Limits:** Impact Printing used modified B128, not the current unchamotted B128 body. Deposition remains to be calibrated on veneer.

**Sources:** S5, S7, S8, S9, S10, S13.

### P05 — Wet shape retention and indentation resistance

**Measure:** Slump and line-load indentation before drying. **Role:** Screening.

![[Figures/material-criteria/P05.svg]]

**Finding for selection:** Keep a wet-load gate alongside the moisture-transfer gate.

**Limits:** Do not substitute dry compressive strength for wet shape retention or winding readiness.

**Sources:** S5, S7, S8, S9, S10.

### P06 — Dry mechanical performance

**Measure:** Manufacturer dry compressive strength. **Role:** Screening.

![[Figures/material-criteria/P06.svg]]

**Finding for selection:** 13.555 is the stronger reported compression comparator; assembly performance is open.

**Limits:** Supplier tests / intended substrates; not wet values or flexural performance of the combined actuator.

**Sources:** S9, S10.

### P07 — Drying shrinkage and cracking risk

**Measure:** Supplier drying shrinkage of unmodified products. **Role:** Screening.

![[Figures/material-criteria/P07.svg]]

**Finding for selection:** B128 merits a shrinkage check; these numbers do not rank the sanded recipes.

**Limits:** Different supplier procedures. Shrinkage is not crack density, and fired absorption is excluded.

**Sources:** S6, S7, S8, S10.

### P08 — Adhesion and interface reliability

**Measure:** Manufacturer adhesion strength. **Role:** Screening.

![[Figures/material-criteria/P08.svg]]

**Finding for selection:** Use 13.555 as an adhesion comparator; test on the actual bending wood.

**Limits:** No transfer of supplier substrate values to wet, moving veneer. Strong adhesion can also restrain motion.

**Sources:** S9, S10.

### P09 — Compatibility with timber actuation

**Measure:** Curvature caused by wood uptake versus paste restraint. **Role:** Immediate gate.

![[Figures/material-criteria/P09.svg]]

**Finding for selection:** Curvature alone cannot prove moisture-triggered wood actuation.

**Limits:** Use wood-MC measurement and water-only / isolated-paste controls; quantify load, adhesion and shrinkage.

**Sources:** S3, S5.

### P10 — Wet–dry durability and rewetting stability

**Measure:** Retained bond / strength / geometry after RH cycling. **Role:** Later gate.

![[Figures/material-criteria/P10.svg]]

**Finding for selection:** No candidate wins on cycling durability from the current extraction.

**Limits:** Supplier application guidance does not establish a permanent lock after repeated rewetting.

**Sources:** S5, S9, S10.

### P11 — Composition control and reproducibility

**Measure:** Known water basis, dry constituents, lot and grading. **Role:** Evidence.

![[Figures/material-criteria/P11.svg]]

**Finding for selection:** Named products improve reproducibility without revealing every mineral fraction.

**Limits:** Impact Printing added 25% fine grog to B128. Its material is not identical to the neat retail body or our sanded trial.

**Sources:** S5, S7, S8, S9, S10, S13.

### P12 — Procurement and preparation burden

**Measure:** Dry batching, wet-stock correction and soil characterization. **Role:** Feasibility.

![[Figures/material-criteria/P12.svg]]

**Finding for selection:** Dry named products simplify batching; no delivered-cost ranking is established.

**Limits:** Preparation steps differ; a current quote, delivery date and actual lab time must decide procurement.

**Sources:** S5, S7, S8, S9, S10.

## Fiber

| Plot | Criterion | Role |
| --- | --- | --- |
| [F01](../Figures/material-criteria/F01.svg) | Load-carrying capacity | Later gate |
| [F02](../Figures/material-criteria/F02.svg) | Corner and abrasion tolerance | Later gate |
| [F03](../Figures/material-criteria/F03.svg) | Slip and anchor efficiency | Later gate |
| [F04](../Figures/material-criteria/F04.svg) | Creep and tension retention | Later gate |
| [F05](../Figures/material-criteria/F05.svg) | Moisture-cycle robustness | Later gate |
| [F06](../Figures/material-criteria/F06.svg) | Lock stiffness and curvature retention | Later gate |
| [F07](../Figures/material-criteria/F07.svg) | Handling, winding and reuse | Feasibility |
| [F09](../Figures/material-criteria/F09.svg) | Procurement and preparation burden | Feasibility |

### F01 — Load-carrying capacity

**Measure:** Wrapped-beam bending strength — indirect strand evidence. **Role:** Later gate.

![[Figures/material-criteria/F01.svg]]

**Finding for selection:** Flax led this exploratory beam test; intrinsic strand breaking loads remain open.

**Limits:** Preliminary unreplicated screening. Species and strand format differ; no error bars or general ranking.

**Sources:** S4.

### F02 — Corner and abrasion tolerance

**Measure:** Observed fibre damage at beam corners. **Role:** Later gate.

![[Figures/material-criteria/F02.svg]]

**Finding for selection:** Jute-first is a handling choice; test actual strands on radiused anchors.

**Limits:** Corner observation is not a quantified abrasion-life test; twist and species are confounded.

**Sources:** S4.

### F03 — Slip and anchor efficiency

**Measure:** Relative slip / strand load retained at the anchor. **Role:** Later gate.

![[Figures/material-criteria/F03.svg]]

**Finding for selection:** Anchor and path must be tested with the fibre; species alone cannot decide.

**Limits:** Qualitative assembly observation, not a measured percentage of strand strength retained.

**Sources:** S4.

### F04 — Creep and tension retention

**Measure:** Pretension loss over time at fixed anchor geometry. **Role:** Later gate.

![[Figures/material-criteria/F04.svg]]

**Finding for selection:** No long-term dry-lock ranking is supported.

**Limits:** Immediate wrapping success is not a creep measurement; report preload and humidity.

**Sources:** S4.

### F05 — Moisture-cycle robustness

**Measure:** Wet / redried breaking load and retained pretension. **Role:** Later gate.

![[Figures/material-criteria/F05.svg]]

**Finding for selection:** Test strength and anchor retention after the intended moisture cycle.

**Limits:** Do not import generic natural-fibre ranges into this strand / clay / anchor system.

**Sources:** S4, S12.

### F06 — Lock stiffness and curvature retention

**Measure:** Curvature drift in dry versus cured winding systems. **Role:** Later gate.

![[Figures/material-criteria/F06.svg]]

**Finding for selection:** A strong strand is not automatically a stiff permanent shape lock.

**Limits:** Binder, anchor and pretension define the system; compare cured and dry locks separately.

**Sources:** S4, S12.

### F07 — Handling, winding and reuse

**Measure:** Reported behaviour during unwrapping. **Role:** Feasibility.

![[Figures/material-criteria/F07.svg]]

**Finding for selection:** Strand construction affects handling; quantify reuse for the chosen product.

**Limits:** This observation does not establish all flax or sisal twines as unsuitable for reuse.

**Sources:** S4.

### F09 — Procurement and preparation burden

**Measure:** Specified tex / twist / sizing / cost / lead time. **Role:** Feasibility.

![[Figures/material-criteria/F09.svg]]

**Finding for selection:** Confirm the actual product; nominal diameter alone does not match fibre amount.

**Limits:** Historical accessibility is not current German stock or delivered cost. No price ranking is asserted.

**Sources:** S4, S12.
