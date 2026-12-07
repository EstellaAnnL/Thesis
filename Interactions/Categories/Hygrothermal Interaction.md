# Hygrothermal Interaction

[[Interactions/Material Interaction & Temporal Behaviour]]

Moisture uptake, release, transfer and buffering, vapour transport, drying and thermal boundary conditions in coupled assemblies or relevant comparators.

## Classified projects and research

| Record | Evidence | What it contributes |
| --- | --- | --- |
| [[Studies/P17 Hydric performance of timber–earth walls\|P17 Hydric performance of timber–earth walls]] | Direct experiment | Material tests and a climatic chamber separate constituent hygric properties from wall-scale response. **Extraction:** Moisture buffering and transport measured in a timber-framed earth-brick wall. |
| [[Studies/P20 Natural cavity filling in timber\|P20 Natural cavity filling in timber]] | Mortar tests | Vapour resistance and drying indices distinguish earth repair mortar formulations. **Extraction:** Unrestrained mortar shrinkage and vapour resistance in the timber repair study. |
| [[Studies/R05 Long-term monitoring of timber frame infill\|R05 Long-term monitoring of timber frame infill]] | Direct | Six years of monitoring across replacement infills and finishes. Shares the Historic England programme with Studies R07 and R08. |
| [[Studies/R07 Initial monitoring of timber frame infill\|R07 Initial monitoring of timber frame infill]] | Direct | Wind-driven rain, junction orientation and relative drying in the initial monitoring period. |
| [[Studies/R08 Moisture in timber frame retrofits\|R08 Moisture in timber frame retrofits]] | Direct | Later observations of possible condensation in the same programme as Studies R05 and R07. |
| [[Studies/R09 Hygrothermal performance of wood fibre and clay\|R09 Hygrothermal performance of wood fibre and clay]] | Analogous | Moisture and mould risk in a wood-fibre and clay envelope. |

## How does moisture move through the assembly?

| Project or study | Related research | What to compare |
| --- | --- | --- |
| [[Studies/P17 Hydric performance of timber–earth walls\|P17 Hydric performance of timber–earth walls]] | [[Studies/R05 Long-term monitoring of timber frame infill\|R05 Long-term monitoring of timber frame infill]] and [[Studies/R07 Initial monitoring of timber frame infill\|R07 Initial monitoring of timber frame infill]] and [[Studies/R08 Moisture in timber frame retrofits\|R08 Moisture in timber frame retrofits]] | Compare chamber tests with wall monitoring under rain and seasonal exposure. Track moisture at the junction, drying time and possible condensation. |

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
