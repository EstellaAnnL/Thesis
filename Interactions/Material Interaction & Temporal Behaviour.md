# Material Interaction & Temporal Behaviour

How do timber, earth, clay and fibre change each other’s behaviour during fabrication and in service? The five categories bring the original review (P01–P29) and added research (R01–R19) into one graph. The numbered P records follow the original order. Evidence extracted for a matching project or study appears inside its P record. Open a category to see what was measured and what still needs testing.

## Five ways to read the graph

| Category | Research question | Original review (P) | Added research (R) |
| --- | --- | --- | --- |
| [[Interactions/Categories/Material Interface and Bonding\|Material Interface & Bonding]] | What holds the materials together, and where does the joint start to slip or open? | 17 | 10 |
| [[Interactions/Categories/Differential Deformation\|Differential Deformation]] | How do shrinkage, swelling and loading change curvature, fit and deflection? | 13 | 8 |
| [[Interactions/Categories/Hygrothermal Interaction\|Hygrothermal Interaction]] | Where does moisture move, and how do adjoining materials change wetting and drying? | 7 | 8 |
| [[Interactions/Categories/Ageing and Long-term Behaviour\|Ageing & Long-term Behaviour]] | Which effects persist through repeated exposure or extended service? | 2 | 6 |
| [[Interactions/Categories/Coupled Material Behaviour\|Coupled Material Behaviour]] | How does one constituent drive, restrain or lock the shape of another? | 10 | 4 |

A project or extraction can appear under more than one category. The category notes identify direct experiments, analogues, built examples and models. Related outputs using the same measurements are marked.

The category notes include 230 of the 393 radial records. These topical matches include comparators and can overlap. The original P and R counts above refer to the extraction review. [[Research Graph/Radial Research Index|Browse all radial records and their interaction categories]].

| Category | Radial records |
| --- | ---: |
| [[Interactions/Categories/Material Interface and Bonding\|Material Interface and Bonding]] | 71 |
| [[Interactions/Categories/Differential Deformation\|Differential Deformation]] | 40 |
| [[Interactions/Categories/Hygrothermal Interaction\|Hygrothermal Interaction]] | 109 |
| [[Interactions/Categories/Ageing and Long-term Behaviour\|Ageing and Long-term Behaviour]] | 24 |
| [[Interactions/Categories/Coupled Material Behaviour\|Coupled Material Behaviour]] | 103 |

## Research methods

- [[Studies/P28 InterReas|P28 InterReas]] supports recording constraints and decisions.
- [[Studies/P29 Semantic timber construction dataset|P29 Semantic timber construction dataset]] supplies a model for linking specimen identities, material observations and fabrication outcomes.

## Material families

- [[Materials/Timber]]
- [[Materials/Clay and Earth]]
- [[Materials/Fiber]]

## Compare the evidence

- [[Interactions/Interaction Matrix]] compares the 32 extraction records in detail.
- [[Interactions/Thesis Synthesis]] connects findings to staged clay application and adaptive fabrication.
- [[Interactions/Obsidian Graph Views]] gives the analysis, materials and combined filters.
- [[Interactions/Integration-Audit]] records publication identity and source checks.
- [[Interactions/Validation Report]] records integration checks.

## Material behavior

[[Research Graph/Material Behaviors/Timber Behavior]] · [[Research Graph/Material Behaviors/Clay and Earth Behavior]]

## Evidence graph preview

![[Research Graph/Research Evidence.base#Material interaction evidence]]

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
