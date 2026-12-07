# Obsidian Graph Views

The right-hand Local Graph is the overview. It shows the five behaviour categories and three material families around Material Interaction & Temporal Behaviour. Use the left-hand Graph view to read one behaviour at a time.

## Focus on one behaviour

The left graph starts on **Differential Deformation**. To switch topics, copy the corresponding query into **Graph view → Filters → Search files**. Turn on **Existing files only** if missing image links appear. Open a category note to see the reason for each link and the comparisons between records.

### Ageing & Long-term Behaviour

8 linked P/R records.

```text
(path:"Interactions/Categories/Ageing and Long-term Behaviour.md" OR path:/^Studies\/(P01|P20|R01|R02|R04|R05|R06|R08) /) -file:/\.[jJ][pP]([eE])?[gG]$/
```

### Coupled Material Behaviour

8 linked P/R records.

```text
(path:"Interactions/Categories/Coupled Material Behaviour.md" OR path:/^Studies\/(P05|P12|P19|P24|P26|R14|R15|R16) /) -file:/\.[jJ][pP]([eE])?[gG]$/
```

### Differential Deformation

15 linked P/R records.

```text
(path:"Interactions/Categories/Differential Deformation.md" OR path:/^Studies\/(P05|P12|P19|P20|P21|P26|R02|R10|R11|R12|R13|R14|R15|R16|R18) /) -file:/\.[jJ][pP]([eE])?[gG]$/
```

### Hygrothermal Interaction

6 linked P/R records.

```text
(path:"Interactions/Categories/Hygrothermal Interaction.md" OR path:/^Studies\/(P17|P20|R05|R07|R08|R09) /) -file:/\.[jJ][pP]([eE])?[gG]$/
```

### Material Interface & Bonding

17 linked P/R records.

```text
(path:"Interactions/Categories/Material Interface and Bonding.md" OR path:/^Studies\/(P03|P04|P05|P12|P16|P18|P19|P20|P21|P26|R02|R11|R12|R13|R14|R15|R18) /) -file:/\.[jJ][pP]([eE])?[gG]$/
```

## All studies and material families

```text
((path:"Interactions/Categories/" OR file:"Material Interaction & Temporal Behaviour") OR path:/^Studies\/[PR][0-9][0-9] / OR (path:"Materials/Timber.md" OR path:"Materials/Clay and Earth.md" OR path:"Materials/Fiber.md")) -file:/\.[jJ][pP]([eE])?[gG]$/
```

P01–P29 retain the original review order. R01–R19 index the added research. Each numbered node opens the corresponding project or publication and its extraction where one is available.

## Original material graph

```text
(path:Materials -path:Materials/Research) -file:/\.[jJ][pP]([eE])?[gG]$/
```

## Complete graph with material species and recipes

```text
((path:Materials -path:Materials/Research) OR (path:"Interactions/Categories/" OR file:"Material Interaction & Temporal Behaviour") OR path:/^Studies\/[PR][0-9][0-9] /) -file:/\.[jJ][pP]([eE])?[gG]$/
```
