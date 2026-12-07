# Clay and Earth Behavior

[[Materials/Clay and Earth]] · [[Interactions/Material Interaction & Temporal Behaviour]]

- **Moisture exchange and buffering.** [[Interactions/Extractions/Moisture buffering in timber–earth walls]] and [[Studies/P17 Hydric performance of timber–earth walls]] bound assembly-scale response.
- **Drying shrinkage and cracking.** [[Interactions/Extractions/Clay shrinkage on a carrier]] and [[Interactions/Extractions/Drying cracks in fibre-modified earth plasters]] connect formulation and restraint with geometry.
- **Flow and green-state stability.** [[Studies/P11 SEAM]], [[Studies/P09 Impact Printing]] and [[Studies/R21 Toolpath calibration for robotic clay printing]] provide deposition and deformation precedents.
- **Adhesion and separation.** [[Interactions/Extractions/Clay plaster shrinkage and adhesion]] and [[Interactions/Extractions/Drying gaps at timber–earth connections]] connect material preparation, drying and interface condition.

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
