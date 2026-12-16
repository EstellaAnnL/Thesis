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

## Questions from the animated deck

The animated deck pairs these cases with questions for the thesis.

- [[Studies/P05 ReGrow Willow#Animated deck case match|ReGrow Willow]]. How could fabrication adapt to uncertain bio-based materials while drawing on the craft knowledge that guides their fabrication?

## Radial literature and project records

These links are topic matches based on the deck’s titles and annotations, including methodological and single-material comparators. See the study for the material system and evidence scope. The four highlighted cases are listed in the preceding section. A record can appear in several categories.

### Creep and time-dependent response

- [[Studies/P141 An applicable orthotropic creep model for wood materials and composites|An applicable orthotropic creep model for wood materials and composites]]
- [[Studies/P33 Constitutive Rheological Model for Wood|Constitutive Rheological Model for Wood]]
- [[Studies/P139 Coupled two-dimensional modeling of viscoelastic creep of wood|Coupled two-dimensional modeling of viscoelastic creep of wood]]
- [[Studies/P137 Creep in timber research overview and comparison between code provisions|Creep in timber: research overview and comparison between code provisions]]
- [[Studies/P135 Creep Investigation Model for Timber A Review|Creep Investigation Model for Timber: A Review]]
- [[Studies/P148 Effect of Cyclic Humidity Exposure On Moisture Diffusion In Wood|Effect of Cyclic Humidity Exposure On Moisture Diffusion In Wood]]
- [[Studies/P142 Flexural Creep Effects On Permanent Wood Foundation Made Of Structural Insulated Foam-Timber Panels|Flexural Creep Effects On Permanent Wood Foundation Made Of Structural Insulated Foam-Timber Panels]]
- [[Studies/P150 From elasticity to creep orthotropic moisture-dependent rheology of Norway spruce|From elasticity to creep: orthotropic moisture-dependent rheology of Norway spruce]]
- [[Studies/P149 Hygro-mechanically coupled modelling of creep in wooden structures, Part I Mechanics|Hygro-mechanically coupled modelling of creep in wooden structures, Part I: Mechanics]]
- [[Studies/P143 Hygro-mechanically coupled modelling of creep in wooden structures, Part II Influence of moisture content|Hygro-mechanically coupled modelling of creep in wooden structures, Part II: Influence of moisture content]]
- [[Studies/P147 Longitudinal Mechano-Sorptive Creep Behavior of Chinese Fir in Tension during Moisture Adsorption Processes|Longitudinal Mechano-Sorptive Creep Behavior of Chinese Fir in Tension during Moisture Adsorption Processes]]
- [[Studies/P132 Mechanosorptive creep of Norway spruce on the tissue scale perpendicular to grain|Mechanosorptive creep of Norway spruce on the tissue scale perpendicular to grain]]
- [[Studies/P136 Modelling the hygro-mechanical creep behaviour of FRP reinforced timber elements|Modelling the hygro-mechanical creep behaviour of FRP reinforced timber elements]]
- [[Studies/P131 Modelling the viscoelastic mechanosorptive behaviour of Norway spruce under long-term compression perpendicular to the grain|Modelling the viscoelastic mechanosorptive behaviour of Norway spruce under long-term compression perpendicular to the grain]]
- [[Studies/P133 Moisture-dependent, viscoelastic creep of European beech wood in longitudinal direction|Moisture-dependent, viscoelastic creep of European beech wood in longitudinal direction]]
- [[Studies/P42 Time-Dependent Wood Humidity Creep Model|Time-Dependent Wood Humidity Creep Model]]
- [[Studies/P145 Wood creep data collection and unbiased parameter identification of compliance functions|Wood creep data collection and unbiased parameter identification of compliance functions]]

### Weathering, moisture cycling and material durability

- [[Studies/P288 Bio-Based Stabilization of Natural Soil for Rammed Earth Construction A Review on Mechanical and Water Durability Performance|Bio-Based Stabilization of Natural Soil for Rammed Earth Construction: A Review on Mechanical and Water Durability Performance]]
- [[Studies/P65 Clay-Tannin Geomaterial Ageing|Clay-Tannin Geomaterial Ageing]]
- [[Studies/P340 Effect of neem (Azadirachta Indica) fibers on mechanical, thermal and durability properties of adobe bricks|Effect of neem (Azadirachta Indica) fibers on mechanical, thermal and durability properties of adobe bricks]]
- [[Studies/P225 Selected Aspects Regarding the Restoration Conservation of Traditional Wood and Masonry Building Materials A Short Overview of the Last Decade Findings|Selected Aspects Regarding the Restoration/Conservation of Traditional Wood and Masonry Building Materials: A Short Overview of the Last Decade Findings]]
- [[Studies/P94 The effect of natural and extreme weathering on the mechanical properties of structural timber mortise and tenon joints|The effect of natural and extreme weathering on the mechanical properties of structural timber mortise and tenon joints]]
- [[Studies/R04 Wattle and daub review|Wattle & Daub Mechanics & Durability]]
