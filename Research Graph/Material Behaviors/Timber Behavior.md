# Timber Behavior

[[Materials/Timber]] · [[Interactions/Material Interaction & Temporal Behaviour]]

- **Moisture uptake and release.** [[Interactions/Extractions/Moisture buffering of exposed timber]] links moisture response to exposure and time.
- **Anisotropic movement and actuation.** [[Interactions/Extractions/Humidity-driven wood actuation]] and [[Studies/P13 HygroShell]] relate grain and layup to bending under moisture changes.
- **Restraint and load transfer.** [[Interactions/Extractions/Timber confinement under cyclic shear]] and [[Interactions/Extractions/Wood reinforcement pull-out in clay]] separate frame response from interface slip.
- **Long-term exposure.** [[Interactions/Extractions/Seasonal moisture in timber infill panels]] supplies measured exposure context. Curvature drift, creep and service life require separate evidence.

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
