# Ageing & Long-term Behaviour

[[Interactions/Material Interaction & Temporal Behaviour]]

Degradation, multi-season monitoring, cyclic exposure, creep and service stability. Historical surveys, durability tests and multi-month chemical exposure answer different questions. Short-term mortar conditioning and mechanical load cycles do not establish service-life ageing.

## Classified projects and research

| Record | Evidence | What it contributes |
| --- | --- | --- |
| [[Studies/P01 Vernacular timber and earth systems\|P01 Vernacular timber and earth systems]] | Historic cases | Service history gives context for protective detailing, repair and maintenance. Exposure histories vary across cases. |
| [[Studies/P20 Natural cavity filling in timber\|P20 Natural cavity filling in timber]] | Historic repair cases | The case evidence concerns existing decay and repair. The 100-day mortar conditioning period is a preparation stage. |
| [[Studies/R01 Decay of earth infill in Spain\|R01 Decay of earth infill in Spain]] | Contextual | Observed timber decay in earth-infilled historic walls. Exposure duration is not controlled. |
| [[Studies/R02 Decay in Spanish half-timbered walls\|R02 Decay in Spanish half-timbered walls]] | Contextual | Visible frame–infill separation in a mixed-infill survey. |
| [[Studies/R04 Wattle and daub review\|R04 Wattle and daub review]] | Contextual | Review of deterioration and restoration mechanisms in wattle and daub. |
| [[Studies/R05 Long-term monitoring of timber frame infill\|R05 Long-term monitoring of timber frame infill]] | Direct | Six years of monitoring across replacement infills and finishes. Shares the Historic England programme with Studies R07 and R08. |
| [[Studies/R06 Borate adsorption at the wood and clay interface\|R06 Borate adsorption at the wood and clay interface]] | Direct | Borate migration in sealed wood–clay contact. The multi-month results concern chemical retention. |
| [[Studies/R08 Moisture in timber frame retrofits\|R08 Moisture in timber frame retrofits]] | Direct | Later observations of possible condensation in the same programme as Studies R05 and R07. |

## What changes after repeated exposure?

| Project or study | Related research | What to compare |
| --- | --- | --- |
| [[Studies/P01 Vernacular timber and earth systems\|P01 Vernacular timber and earth systems]] | [[Studies/R01 Decay of earth infill in Spain\|R01 Decay of earth infill in Spain]] and [[Studies/R02 Decay in Spanish half-timbered walls\|R02 Decay in Spanish half-timbered walls]] and [[Studies/R04 Wattle and daub review\|R04 Wattle and daub review]] | Compare where decay and frame–infill separation appear in historic walls. Record exposure, junction detail and repair history. |
| [[Studies/P01 Vernacular timber and earth systems\|P01 Vernacular timber and earth systems]] | [[Studies/R05 Long-term monitoring of timber frame infill\|R05 Long-term monitoring of timber frame infill]] and [[Studies/R08 Moisture in timber frame retrofits\|R08 Moisture in timber frame retrofits]] | Use the monitored infills to track seasonal moisture and possible condensation alongside observations from historic walls. R05 and R08 share a monitoring programme. |
| [[Studies/P20 Natural cavity filling in timber\|P20 Natural cavity filling in timber]] | [[Studies/R06 Borate adsorption at the wood and clay interface\|R06 Borate adsorption at the wood and clay interface]] | Compare repair compatibility with the separate question of preservative retention in wood–clay contact. Track changes over time under the reported conditions. |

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
