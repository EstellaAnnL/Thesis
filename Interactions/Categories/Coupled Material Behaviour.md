# Coupled Material Behaviour

[[Interactions/Material Interaction & Temporal Behaviour]]

How the response of one constituent changes or constrains another, including self-shaping, reinforcement, regional compliance and shape locking.

## Classified projects and research

| Record | Evidence | What it contributes |
| --- | --- | --- |
| [[Studies/P05 ReGrow Willow\|P05 ReGrow Willow]] | Prototype | The basket and earth fill depend on the fit between flexible willow rods and deposited earth. |
| [[Studies/P12 Embraced Wood\|P12 Embraced Wood]] | Prototype and slip tests | Winding and clay application combine with reclaimed wood. The beam experiments help distinguish restraint and slip. **Extraction:** Fibre winding and clay application with slip investigated in the hybrid beam. |
| [[Studies/P19 Controlled shaping through clay shrinkage\|P19 Controlled shaping through clay shrinkage]] | Direct analogue | Shrinkage in one material bends the attached carrier. **Extraction:** Drying clay changes curvature through adhesion to a carrier. |
| [[Studies/P24 Programming material compliance and actuation\|P24 Programming material compliance and actuation]] | Direct analogue | The actuator and regions of different stiffness together determine where the component bends. **Extraction:** Changing humidity activates wood in a hybrid component with spatially varied stiffness. |
| [[Studies/P26 Structural behaviour of timber and earth\|P26 Structural behaviour of timber and earth]] | Related evidence | Compare composite action through slab connectors with load sharing between timber frames and earth panels. Track slip, stiffness and damage by loading mode. |
| [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] | Direct | Frame confinement and load transfer under monotonic in-plane loading. |
| [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Direct | Confinement and damage redistribution under cyclic in-plane loading. |
| [[Studies/R16 Timber inclusions in earth masonry\|R16 Timber inclusions in earth masonry]] | Direct | Effect of timber reinforcement on deformation and damage in earth masonry. |

## How do the materials work together?

| Project or study | Related research | What to compare |
| --- | --- | --- |
| [[Studies/P05 ReGrow Willow\|P05 ReGrow Willow]] | [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] and [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Compare how a willow network retains earth with how a timber perimeter restrains earth panels under shear. Compare the role of restraint at each scale. |
| [[Studies/P12 Embraced Wood\|P12 Embraced Wood]] | [[Studies/R16 Timber inclusions in earth masonry\|R16 Timber inclusions in earth masonry]] | Compare how timber and fibre contribute to the behaviour of hybrid beams with how timber inclusions change deformation and damage in earth masonry. |
| [[Studies/P26 Structural behaviour of timber and earth\|P26 Structural behaviour of timber and earth]] | [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] and [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Compare composite action through slab connectors with load sharing between timber frames and earth panels. Track slip, stiffness and damage by loading mode. |

## Evidence graph preview

```base
filters:
  and:
    - file.inFolder("Studies")
    - '!file.name.endsWith(" 2")'
    - or:
        - file.hasLink(this.file)
        - this.file.hasLink(file)
formulas:
  timberHigh: file.hasTag("graph/timber-only") && file.hasTag("graph/high-digitalization")
  earthHigh: file.hasTag("graph/earth-only") && file.hasTag("graph/high-digitalization")
  hybridLow: file.hasTag("graph/timber-earth") && file.hasTag("graph/low-digitalization")
  hybridHigh: file.hasTag("graph/timber-earth") && file.hasTag("graph/high-digitalization")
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
    nodeSize: 1.5

```
