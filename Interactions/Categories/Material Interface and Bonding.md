# Material Interface & Bonding

[[Interactions/Material Interaction & Temporal Behaviour]]

Adhesion, friction, interlocking, bond, shear transfer, slip, cracking and delamination at or near an interface. Contextual structural benchmarks are identified by their evidence scope.

## Classified projects and research

| Record | Evidence | What it contributes |
| --- | --- | --- |
| [[Studies/P03 TerraTimber\|P03 TerraTimber]] | Prototype | Geometric interlocking and friction organise load transfer and disassembly in the reclaimed assembly. **Extraction:** Friction and geometric interlocking in the reclaimed assembly. |
| [[Studies/P04 HORTUS\|P04 HORTUS]] | Built project | The floor transfers load through bearing between earth arches and timber. The technical account does not isolate bond strength. **Extraction:** Drying history and bearing of the earthen arches in the built project. |
| [[Studies/P05 ReGrow Willow\|P05 ReGrow Willow]] | Prototype | The willow network retains earth infill. Fit depends on how irregular rods meet the deposited earth. |
| [[Studies/P12 Embraced Wood\|P12 Embraced Wood]] | Prototype and slip tests | Continuous fibre, reclaimed timber and clay contribute different parts of the beam assembly and slip response. **Extraction:** Fibre winding and clay application with slip investigated in the hybrid beam. |
| [[Studies/P16 Timber × Earth Capsule Floor\|P16 Timber × Earth Capsule Floor]] | Prototype | Dry joints and geometry retain the infill and allow demounting. |
| [[Studies/P18 Bond behaviour of wood reinforcement in a clay matrix\|P18 Bond behaviour of wood reinforcement in a clay matrix]] | Direct experiment | Pull-out in profiled wood rods separates rod slip and matrix cracking. **Extraction:** Profiled wood rod pull-out, slip and matrix splitting. |
| [[Studies/P19 Controlled shaping through clay shrinkage\|P19 Controlled shaping through clay shrinkage]] | Analogue | Clay adhesion to a carrier helps convert shrinkage into curvature. **Extraction:** Drying clay changes curvature through adhesion to a carrier. |
| [[Studies/P20 Natural cavity filling in timber\|P20 Natural cavity filling in timber]] | Repair tests | Filler selection and dimensional compatibility inform timber cavity repair. The mortar coupons do not measure timber adhesion. **Extraction:** Unrestrained mortar shrinkage and vapour resistance in the timber repair study. |
| [[Studies/P21 Development of clay-composite plasters\|P21 Development of clay-composite plasters]] | Formulation tests | Adhesion and shrinkage help screen clay plasters on the reported substrates. **Extraction:** Shrinkage and adhesion measurements across plaster formulations. |
| [[Studies/P26 Structural behaviour of timber and earth\|P26 Structural behaviour of timber and earth]] | Direct experiment | Push-out and floor tests compare connector stiffness, connection slip and composite load transfer. **Extraction:** Measured small-scale slip modulus and full-scale deflection. Study R11 reuses these mechanical measurements. |
| [[Studies/R02 Decay in Spanish half-timbered walls\|R02 Decay in Spanish half-timbered walls]] | Contextual | Visible frame–infill separation in a mixed-infill survey. |
| [[Studies/R11 Horizontal Earth\|R11 Horizontal Earth]] | Direct | Connector shear and a nonlinear slab model. The push-out and prototype evidence is shared with Study P26. |
| [[Studies/R12 Connections in timber and earth construction\|R12 Connections in timber and earth construction]] | Direct | Geometric interlocks and residual drying gaps around timber connections. |
| [[Studies/R13 Cyclic loading of rammed earth and timber joints\|R13 Cyclic loading of rammed earth and timber joints]] | Direct | Slip and energy dissipation under imposed mechanical cycles. |
| [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] | Direct | Frame confinement and load transfer under monotonic in-plane loading. |
| [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Direct | Confinement and damage redistribution under cyclic in-plane loading. |
| [[Studies/R18 Fachwerk neu gedacht\|R18 Fachwerk neu gedacht]] | Direct | Shrinkage control and connection geometry in prefabricated wall panels. |

## How is force transferred across the interface?

| Project or study | Related research | What to compare |
| --- | --- | --- |
| [[Studies/P03 TerraTimber\|P03 TerraTimber]] and [[Studies/P16 Timber × Earth Capsule Floor\|P16 Timber × Earth Capsule Floor]] | [[Studies/R11 Horizontal Earth\|R11 Horizontal Earth]] and [[Studies/R13 Cyclic loading of rammed earth and timber joints\|R13 Cyclic loading of rammed earth and timber joints]] | Compare interlocking and demountable details with measured connector slip. Record connection stiffness and residual slip separately. |
| [[Studies/P12 Embraced Wood\|P12 Embraced Wood]] | [[Studies/R12 Connections in timber and earth construction\|R12 Connections in timber and earth construction]] | Compare slip in fibre-wrapped timber–clay beams with gaps after drying around geometric timber connectors. Record the location and mechanism of movement. |
| [[Studies/P18 Bond behaviour of wood reinforcement in a clay matrix\|P18 Bond behaviour of wood reinforcement in a clay matrix]] | [[Studies/R12 Connections in timber and earth construction\|R12 Connections in timber and earth construction]] and [[Studies/R18 Fachwerk neu gedacht\|R18 Fachwerk neu gedacht]] | Use profiled rod pull-out tests to frame questions about interlock geometry and loss of contact in timber–earth joints. Record pull-out, splitting and gaps separately. |
| [[Studies/P04 HORTUS\|P04 HORTUS]] and [[Studies/P26 Structural behaviour of timber and earth\|P26 Structural behaviour of timber and earth]] | [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] and [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Compare bearing in HORTUS, connector slip in slab tests and load transfer through panel perimeter frames. Follow the load path for each assembly. |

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
