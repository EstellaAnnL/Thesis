# Choosing a methodology for timber–earth fabrication

**Which claim should the thesis support?** Explaining a material response, achieving a target geometry, making expert judgement transferable and demonstrating automatic correction each require different evidence. The four rows in [the workflow map](workflows.png) offer possible combinations. A team can mix methods across rows.

## Scope of the review

This is a focused narrative review. I used the vault’s State of the art, Interactions/Thesis Synthesis, pilot protocol and study records to identify candidate approaches, then searched AEC literature for alternatives in sensing, information modelling, design computation, adaptive robotics and evaluation. I prioritised reviews for breadth and project or dataset records for specific examples. The search used public abstracts, indexed summaries and vault extractions. I treated title-only vault records as leads. This is a selective map without a systematic screening count or a ranking of methods.

The vault’s [research map](../../../State%20of%20the%20art.md) classifies 69 hybrid records, with none coded as closed-loop adaptive. That finding applies to the mapped sample. Timber robotics and building monitoring give useful precedents, but their transfer to wet earth on moving timber remains a research question.

## 46 · Data collection

[Method map](46-data-collection.png)

**What counts as evidence?** Controlled experiments isolate effects. Geometric surveys capture spatial variation. Sensor monitoring captures change over time. Case studies preserve context and decisions that instruments alone cannot explain. A survey can supply a model with geometry, but identifying the cause of deformation still calls for a comparison under controlled conditions.

The [construction monitoring review](https://www.sciencedirect.com/science/article/pii/S0926580521005501) covers sensing across site applications. [Timber bilayer research](https://doi.org/10.1371/journal.pone.0205607) connects experiments and mechanics. A [construction design science case](https://www.iglc.net/papers/details/1161) illustrates how a project can become the unit of inquiry. For knowledge transfer, compare decisions across cases and interview practitioners about why they acted.

## 47 · Data management

[Method map](47-data-management.png)

**What must the information system connect?** A relational schema links recurring records through keys. BIM connects properties to components and geometry. A material ontology defines the meaning of concepts and relations. A knowledge graph can instantiate that ontology with actual specimens and events. A time-series database supports retrieval by time. These approaches can coexist. For example, a component identifier can connect BIM geometry to a sensor history while the ontology explains what each observation describes.

The [AEC ontology review](https://www.sciencedirect.com/science/article/pii/S2452414X23000924) covers semantic representation. [P29 in the vault](https://doi.org/10.18419/DARUS-6131) provides a timber fabrication dataset. A [database comparison](https://www.sciencedirect.com/science/article/pii/S1474034624002301) examines relational and graph approaches, while [federated building monitoring](https://www.mdpi.com/2075-5309/16/1/27) connects building information with time series. Choose the simplest combination that answers the research query.

## 48 · Computational processing

[Method map](48-computational-processing.png)

**What should the computation return?** Statistical models estimate relationships and uncertainty. Rule-based reasoning makes conditions for a decision explicit. Machine learning can predict from examples when representative training data exist. Inverse design starts with a desired outcome and searches for inputs. It can use either a mechanics simulation or a learned predictor as its forward model. The diagram presents different purposes, and these families overlap.

The [building design automation review](https://www.sciencedirect.com/science/article/pii/S2352710224025403) connects generation, learning and optimisation. [P117](https://doi.org/10.1371/journal.pone.0205607) provides a forward mechanics precedent. [P287](https://doi.org/10.1016/j.buildenv.2014.06.018) estimates unknown moisture parameters, a different inverse problem from designing for curvature. [AEC reasoning research](https://ascelibrary.com/doi/10.1061/9780784486962.018) offers a basis for representing rules. Applying those rules to fabrication readiness is a proposed extension.

## 49 · Adaptive fabrication

[Method map](49-adaptive-fabrication.png)

**When can new information change fabrication, and who decides?** Iterative prototyping changes the next specimen. Model-based adaptation revises a plan in light of a prediction. Human supervision gives an operator authority to intervene. Closed-loop control uses feedback to change an ongoing operation. Human supervision and automatic correction can coexist. To claim live adaptation, document the observation, decision and resulting change within the run.

[R21](https://doi.org/10.1007/978-3-032-22607-5_24) illustrates toolpath calibration before printing. [R20](https://doi.org/10.1016/j.autcon.2020.103531) illustrates operator assistance in timber assembly. [Feedback-driven timber construction](https://www.sciencedirect.com/science/article/pii/S0926580524001808) distinguishes pose and topology adjustments. The [AEC robotics overview](https://link.springer.com/article/10.1007/s41693-025-00168-8) places these choices within a wider field.

## 50 · Validation

[Method map](50-validation.png)

**What would support or weaken the claim?** Independent replication tests consistency. Predictive validation uses observations excluded from calibration. Expert evaluation examines practical credibility and usability. Comparative trials estimate whether adaptation improves performance over a fixed plan. Expert agreement alone cannot establish geometric accuracy. A repeatable strip result still leaves component-scale performance open.

[ASHRAE’s modelling guidance](https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch19/F25_Ch19_si.aspx) distinguishes empirical validation, analytical verification and model comparisons. Its domain is building performance. The transferable principle is independent empirical checking. [DiffCheck](https://doi.org/10.1201/9781003658641-83) gives a geometric evaluation precedent. [Construction design science](https://www.sciencedirect.com/science/article/pii/S0926580525003383) and [expert-informed framework development](https://itcon.org/papers/2025_68-ITcon-Farouk.pdf) motivate evaluating practical usefulness separately.

## Four candidate workflows

These combinations are a synthesis for this thesis. The cited studies support individual methods, with no assumption that they tested these complete workflows.

| Route | Question | Evidence needed before choosing it | Main limitation |
|---|---|---|---|
| 01 · Material effect | Does wet earth change timber bending? | Matched controls and independent specimens | Cannot establish the performance of an adaptive controller |
| 02 · Target shape | Can we work backwards from a desired profile? | Geometry plus a calibrated forward model and feasible input ranges | Multiple material combinations may produce the same shape |
| 03 · Expert knowledge | Can another fabricator apply the same judgement? | Documented decisions across cases and independent expert review | Agreement can conceal shared bias |
| 04 · Live adaptation | Can intervention improve the outcome during fabrication? | Timely measurements, a controllable action and a fixed baseline | Slow sensing or actuation can prevent correction |

A hybrid route could combine the ontology and explicit rules of 03 with live observations from 04. This would let the team test whether a transparent decision rule adds value before investing in machine learning. If the core claim is target geometry, route 02 can instead draw calibration data from 01.
