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
