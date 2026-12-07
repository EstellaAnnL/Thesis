# Clay / Earth

Recipes

- [[Materials/Recipes/Sludge + aggregates|Sludge + aggregates]]
- [[Materials/Recipes/TerraTimber earth|TerraTimber earth]]
- [[Materials/Recipes/Compacted local earth|Compacted local earth]]
- [[Materials/Recipes/Willow–earth infill|Willow–earth infill]]
- [[Materials/Recipes/Willow–earth ceiling|Willow–earth ceiling]]
- [[Materials/Recipes/Site earth + sisal|Site earth + sisal]]
- [[Materials/Recipes/TECLA local earth|TECLA local earth]]
- [[Materials/Recipes/Bodmer B128 clay|Bodmer B128 clay]]
- [[Materials/Recipes/Soil slip + hemp shiv|Soil slip + hemp shiv]]
- [[Materials/Recipes/Clay - sand · 52 - 48|Clay : sand · 52 : 48]]
- [[Materials/Recipes/Claytec - SanReMo · 1 - 1|Claytec : SanReMo · 1 : 1]]
- [[Materials/Recipes/Earthen offcut infill|Earthen offcut infill]]
- [[Materials/Recipes/Compressed-earth blocks|Compressed-earth blocks]]
- [[Materials/Recipes/Earth bricks + joints|Earth bricks + joints]]
- [[Materials/Recipes/Pourable earth · ibac - BC|Pourable earth · ibac / BC]]
- [[Materials/Recipes/Type 209 + water · 100 - 30|Type 209 + water · 100 : 30]]
- [[Materials/Recipes/Picas mortar · E - EL - ELC|Picas mortar · E / EL / ELC]]
- [[Materials/Recipes/Clay-composite plaster series|Clay-composite plaster series]]
- [[Materials/Recipes/Porcelain - stoneware sheets|Porcelain / stoneware sheets]]
- [[Materials/Recipes/Stoneware + corn-flour dough|Stoneware + corn-flour dough]]
- [[Materials/Recipes/Conluto coarse earth|Conluto coarse earth]]
- [[Materials/Recipes/Graded earth · research|Graded earth · research]]
- [[Materials/Recipes/C1 - Type 209 - proposed screen|C1 - Type 209 - proposed screen]]
- [[Materials/Recipes/C2 - FT-A 161 - proposed screen|C2 - FT-A 161 - proposed screen]]
- [[Materials/Recipes/C3 - B128 - proposed screen|C3 - B128 - proposed screen]]
- [[Materials/Recipes/E1 - Adhesive earth mortar - proposed screen|E1 - Adhesive earth mortar - proposed screen]]
- [[Materials/Recipes/E2 - Fine earth plaster - proposed screen|E2 - Fine earth plaster - proposed screen]]
- [[Materials/Recipes/E3 - Local earth - proposed screen|E3 - Local earth - proposed screen]]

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
