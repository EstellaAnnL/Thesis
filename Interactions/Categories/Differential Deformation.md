# Differential Deformation

[[Interactions/Material Interaction & Temporal Behaviour]]

Differences in shrinkage, swelling, anisotropy or imposed movement that generate incompatible strain, deformation, restraint or loss of contact.

## Classified projects and research

| Record                                                                                                                 | Evidence                 | What it contributes                                                                                                                                                                                                                 |
| ---------------------------------------------------------------------------------------------------------------------- | ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [[Studies/P05 ReGrow Willow\|P05 ReGrow Willow]]                                                                       | Prototype                | Rod geometry and earth drying matter for fit. The interaction needs quantified shrinkage measurements.                                                                                                                              |
| [[Studies/P12 Embraced Wood\|P12 Embraced Wood]]                                                                       | Prototype and slip tests | Mechanical tests on clay-treated timber lamellae with fibre wrapping provide a hybrid beam example for tracking slip.                                                                                                               |
| [[Studies/P19 Controlled shaping through clay shrinkage\|P19 Controlled shaping through clay shrinkage]]               | Direct analogue          | The clay layer changes curvature through drying shrinkage acting against a carrier. **Extraction:** Drying clay changes curvature through adhesion to a carrier.                                                                    |
| [[Studies/P20 Natural cavity filling in timber\|P20 Natural cavity filling in timber]]                                 | Mortar tests             | The mixes shrink by different amounts. The tests give a starting point for restrained shrinkage at timber contact. **Extraction:** Unrestrained mortar shrinkage and vapour resistance in the timber repair study.                  |
| [[Studies/P21 Development of clay-composite plasters\|P21 Development of clay-composite plasters]]                     | Formulation tests        | Plaster shrinkage and fissuring vary with formulation and inform a comparison with moving timber. **Extraction:** Shrinkage and adhesion measurements across plaster formulations.                                                  |
| [[Studies/P26 Structural behaviour of timber and earth\|P26 Structural behaviour of timber and earth]]                 | Direct experiment        | Connector slip and changes in composite action produce different slab deflections under the same load. **Extraction:** Measured small-scale slip modulus and full-scale deflection. Study R11 reuses these mechanical measurements. |
| [[Studies/R02 Decay in Spanish half-timbered walls\|R02 Decay in Spanish half-timbered walls]]                         | Contextual               | Visible frame–infill separation in a mixed-infill survey.                                                                                                                                                                           |
| [[Studies/R10 Organic admixtures in earth plasters\|R10 Organic admixtures in earth plasters]]                         | Analogous                | Fibre-modified drying and crack formation in earth plaster.                                                                                                                                                                         |
| [[Studies/R11 Horizontal Earth\|R11 Horizontal Earth]]                                                                 | Direct                   | Connector shear and a nonlinear slab model. The push-out and prototype evidence is shared with Study P26.                                                                                                                           |
| [[Studies/R12 Connections in timber and earth construction\|R12 Connections in timber and earth construction]]         | Direct                   | Geometric interlocks and residual drying gaps around timber connections.                                                                                                                                                            |
| [[Studies/R13 Cyclic loading of rammed earth and timber joints\|R13 Cyclic loading of rammed earth and timber joints]] | Direct                   | Slip and energy dissipation under imposed mechanical cycles.                                                                                                                                                                        |
| [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]]   | Direct                   | Monotonic shear-compression tests examine stiffness and load-bearing behaviour at the perimeter frame.                                                                                                                              |
| [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]]         | Direct                   | Cyclic shear-compression tests document load distribution and ductile failure at the timber–earth junction.                                                                                                                         |
| [[Studies/R16 Timber inclusions in earth masonry\|R16 Timber inclusions in earth masonry]]                             | Direct                   | Effect of timber reinforcement on deformation and damage in earth masonry.                                                                                                                                                          |
| [[Studies/R18 Fachwerk neu gedacht\|R18 Fachwerk neu gedacht]]                                                         | Direct                   | Shrinkage control and connection geometry in prefabricated wall panels.                                                                                                                                                             |

## What moves at the timber–clay or timber–earth interface?

| Project or study | Related research | What to compare |
| --- | --- | --- |
| [[Studies/P05 ReGrow Willow\|P05 ReGrow Willow]] | [[Studies/R12 Connections in timber and earth construction\|R12 Connections in timber and earth construction]] and [[Studies/R18 Fachwerk neu gedacht\|R18 Fachwerk neu gedacht]] | Check where gaps open as earth dries around rods and grooved timber joints. Record the initial fit and the gap after drying. ReGrow Willow gives a prototype for this comparison. |
| [[Studies/P12 Embraced Wood\|P12 Embraced Wood]] | [[Studies/R13 Cyclic loading of rammed earth and timber joints\|R13 Cyclic loading of rammed earth and timber joints]] | Compare how slip is measured in fibre-wrapped timber–clay beams and in cyclic tests on timber–rammed-earth joints. Record where slip occurs and the corresponding load. |
| [[Studies/P26 Structural behaviour of timber and earth\|P26 Structural behaviour of timber and earth]] | [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] and [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Follow connector slip and slab deflection in P26, and frame restraint and deformation under monotonic and cyclic shear in the panel studies. Keep the results tied to each test geometry and loading history. |
| [[Studies/P20 Natural cavity filling in timber\|P20 Natural cavity filling in timber]] and [[Studies/P19 Controlled shaping through clay shrinkage\|P19 Controlled shaping through clay shrinkage]] | [[Studies/R10 Organic admixtures in earth plasters\|R10 Organic admixtures in earth plasters]] | Use free shrinkage measurements as a baseline for tests with a timber substrate. Record whether restrained drying leads to curvature, cracking or loss of contact. P19 provides a comparison for shrinkage-driven curvature on a carrier. |

## Evidence graph preview

```base
filters:
  and:
    - file.inFolder("Studies")
    - '!file.name.endsWith(" 2")'
    - or:
        - file.hasLink(this.file)
        - this.file.hasLink(file)
views:
  - type: base-graph
    name: Linked evidence
    depth: 0
    height: 480
    showUnresolved: false
    includeAttachments: false
    showOrphans: true
    customGroups:
      - name: Timber only · High digitalization
        property: formula.timberHigh
        value: ""
        color: "#f09a45"
      - name: Clay and earth only · High digitalization
        property: formula.earthHigh
        value: ""
        color: "#e66ca0"
      - name: Timber and earth · Low digitalization
        property: formula.hybridLow
        value: ""
        color: "#62c2ab"
      - name: Timber and earth · High digitalization
        property: formula.hybridHigh
        value: ""
        color: "#a78bfa"
formulas:
  timberHigh: 'file.hasTag("graph/timber-only") && file.hasTag("graph/high-digitalization")'
  earthHigh: 'file.hasTag("graph/earth-only") && file.hasTag("graph/high-digitalization")'
  hybridLow: 'file.hasTag("graph/timber-earth") && file.hasTag("graph/low-digitalization")'
  hybridHigh: 'file.hasTag("graph/timber-earth") && file.hasTag("graph/high-digitalization")'
```

## Questions from the animated deck

The animated deck pairs these cases with questions for the thesis.

- [[Studies/P05 ReGrow Willow#Animated deck case match|ReGrow Willow]]. How could fabrication adapt to uncertain bio-based materials while drawing on the craft knowledge that guides their fabrication?
- [[Studies/R21 Toolpath calibration for robotic clay printing#Animated deck case match|Toolpath calibration for robotic clay printing]]. How could adaptive deposition respond to a substrate that changes shape during fabrication?

## Radial literature and project records

These links are topic matches based on the deck’s titles and annotations, including methodological and single-material comparators. See the study for the material system and evidence scope. The four highlighted cases are listed in the preceding section. A record can appear in several categories.

### Hygromorphic curvature and bilayer actuation

- [[Studies/P116 4D Printing of Hygroscopic Wood Based Actuators for Climate Responsive Skin|4D Printing of Hygroscopic Wood Based Actuators for Climate Responsive Skin]]
- [[Studies/P37 4D Printing Wood Fibre Biocomposites|4D Printing Wood Fibre Biocomposites]]
- [[Studies/P110 Bending responses of self-shaping wood bilayers comparison between adsorption and desorption processes|Bending responses of self-shaping wood bilayers: comparison between adsorption and desorption processes]]
- [[Studies/P113 Biological, physical and morphological factors for the programming of a novel microbial hygromorphic material|Biological, physical and morphological factors for the programming of a novel microbial hygromorphic material]]
- [[Studies/P109 Controllable Deformation A 4D-Printing Simulation Framework for Porosity-Driven Hygromorphic Bilayer Structure|Controllable Deformation: A 4D-Printing Simulation Framework for Porosity-Driven Hygromorphic Bilayer Structure]]
- [[Studies/P118 Fast and Reversible Bistable Hygroscopic Actuators for Architectural Applications Based on Plant Movement Strategies|Fast and Reversible Bistable Hygroscopic Actuators for Architectural Applications Based on Plant Movement Strategies]]
- [[Studies/P120 Four-Dimensional Multistep Vertical Printing for Hygroresponsive Shape Change with Nonplanar Rest-State Geometries|Four-Dimensional Multistep Vertical Printing for Hygroresponsive Shape Change with Nonplanar Rest-State Geometries]]
- [[Studies/P32 Handcrafted Compliant Wood Models|Handcrafted Compliant Wood Models]]
- [[Studies/P108 Hygromorphic Response Dynamics of 3D-Printed Wood-PLA Composite Bilayer Actuators|Hygromorphic Response Dynamics of 3D-Printed Wood-PLA Composite Bilayer Actuators]]
- [[Studies/P122 Hygroscopy and adaptive architectural façades an overview|Hygroscopy and adaptive architectural façades: an overview]]
- [[Studies/P43 HygroShape Flat-Pack Self-Shaping|HygroShape Flat-Pack Self-Shaping]]
- [[Studies/P13 HygroShell|HygroShell In-Situ Self-Shaping]]
- [[Studies/P14 Wangen Tower|Large-Scale Self-Shaping Wood (Grönquist)]]
- [[Studies/P115 Mechanics of a Biomimetic Moisture Sensitive Actuator Based on Compression Wood|Mechanics of a Biomimetic Moisture Sensitive Actuator Based on Compression Wood]]
- [[Studies/P49 ML Self-Shaping Wood Bilayer Prediction|ML Self-Shaping Wood Bilayer Prediction]]
- [[Studies/P117 Modeling and design of thin bending wooden bilayers|Modeling and design of thin bending wooden bilayers]]
- [[Studies/P24 Programming material compliance and actuation|Programming material compliance and actuation: hybrid additive fabrication of biocomposite structures for large-scale self-shaping]]
- [[Studies/P40 Self-Shaping Wood Gridshell Analysis|Self-Shaping Wood Gridshell Analysis]]
- [[Studies/P128 The Design of 4D‐Printed Hygromorphs State‐of‐the‐Art and Future Challenges|The Design of 4D‐Printed Hygromorphs: State‐of‐the‐Art and Future Challenges]]
- [[Studies/P39 Upscaled Hygromorphic Wood Actuators|Upscaled Hygromorphic Wood Actuators]]
- [[Studies/P112 Upscaling of wood bilayers design principles for controlling shape change and increasing moisture change rate|Upscaling of wood bilayers: design principles for controlling shape change and increasing moisture change rate]]
- [[Studies/P121 Use of wood-plastic composites in 4D printing technology|Use of wood-plastic composites in 4D printing technology]]
- [[Studies/P119 Wood Warping Composite by 3D Printing|Wood Warping Composite by 3D Printing]]
- [[Studies/P124 Wood Embedded Responsiveness|Wood: Embedded Responsiveness]]

### Incompatible strains, moisture-induced stresses and joint fit

- [[Studies/P151 A three-dimensional numerical analysis of moisture flow in wood and of the wood’s hygro-mechanical and visco-elastic behaviour|A three-dimensional numerical analysis of moisture flow in wood and of the wood’s hygro-mechanical and visco-elastic behaviour]]
- [[Studies/P33 Constitutive Rheological Model for Wood|Constitutive Rheological Model for Wood]]
- [[Studies/P134 Finite-element-based prediction of moisture-induced crack patterns for cross sections of solid wood and glued laminated timber exposed to a realistic climate condition|Finite-element-based prediction of moisture-induced crack patterns for cross sections of solid wood and glued laminated timber exposed to a realistic climate condition]]
- [[Studies/P44 Hygroscopic Swelling Timber Joinery|Hygroscopic Swelling Timber Joinery]]
- [[Studies/P140 Moisture Induced Deformations in Glulam Members - Experiments and 3-D Finite Element Model|Moisture Induced Deformations in Glulam Members - Experiments and 3-D Finite Element Model]]
- [[Studies/P38 Moisture-Dependent CZM Fracture in Wood|Moisture-Dependent CZM Fracture in Wood]]
- [[Studies/P138 Moisture-Induced Strains and Stresses in Wood|Moisture-Induced Strains and Stresses in Wood]]
- [[Studies/P146 Numerical analysis of moisture-induced strains and stresses in glued-laminated timber|Numerical analysis of moisture-induced strains and stresses in glued-laminated timber]]
- [[Studies/P144 Numerical tools for moisture-stress and fracture analysis of timber structures|Numerical tools for moisture-stress and fracture analysis of timber structures]]

### Restraint, imposed movement and instability

- [[Studies/P253 Bhutanese Ornamental Windows and Its Contribution to Inter-story Drift In Rammed Earth Structure- A Case Study|Bhutanese Ornamental Windows and Its Contribution to Inter-story Drift In Rammed Earth Structure- A Case Study]]
- [[Studies/P57 Historic Andean Quincha Hybrid Walls|Historic Andean Quincha Hybrid Walls]]
- [[Studies/P192 Integrating R-funicularity, local stability and inter-panel constraint assessment for discrete timber shell construction design|Integrating R-funicularity, local stability and inter-panel constraint assessment for discrete timber shell construction design]]
- [[Studies/P71 Rheological Requirements for 3D Printing|Rheological Requirements for 3D Printing]]
- [[Studies/P70 Thixotropic Buildability Limit Criterion|Thixotropic Buildability Limit Criterion]]
