# Interaction Integration Validation

## Baseline

- Repository root: the opened local Thesis working tree. Active branch: **Tuğçe**. The baseline had 29 numbered studies, a blank duplicate study template under `Studies/`, 35 interaction inputs and five category notes.
- `node scripts/update-material-review.mjs --check` exited 1 in the material-graph subprocess. The graph generator compares literal text and the Windows checkout used CRLF. Regenerating in an isolated baseline copy showed zero substantive changes to the material notes. The next comparison identified the blank duplicate `Studies/Study.md` as a spurious 30th evidence-feed entry.
- The evidence generator reads every Markdown file directly under `Studies/`. The graph generator reads `data/material-graph.json` and resolves the explicitly mapped study IDs. The existing GitHub Actions workflow runs the same check. The original interaction draft linked to placeholder study names and informal category names.

## Final checks

| Check | Result |
| --- | --- |
| `node scripts/update-material-review.mjs` | Regenerated the study evidence feed. Material-note regeneration normalized working-copy line endings. Generated material provenance links follow the renamed study files. |
| `node scripts/update-material-review.mjs --check` | Passed. Feed includes 48 study records. |
| `node scripts/update-material-graph.mjs --check` | Passed. 3 families, 42 secondary nodes and 28 recipe records. The mapping retains all five explicit connection records. |
| Original studies and templates | All 29 original study IDs and their source content are preserved. Displayed study filenames use spaces between words. Study links resolve to the current filenames. Both templates are preserved. The duplicate blank study file matched the original template by SHA-256. |
| Study format | 19 new records use the original heading sequence and all six automation method fields. IDs 01–48 are unique. |
| Publication identity and consolidation | All 35 inputs map to 32 canonical extraction notes. Checked mapped DOIs for collisions and matching study metadata. Verified that all 12 input criterion values and every supplied source locator survived consolidation. |
| Note links | All extraction, category, matrix and study links introduced by the integration resolve. Extraction–category links are reciprocal. |
| Scope of tracked diff | The vault index, study filenames, links, generated study evidence feed and material provenance notes reflect the rename. The combined Obsidian graph settings remain active. Graph records retain the same materials and relationships. The graph mapping changes only stored study paths. Scripts and workflows are preserved. |
| Proposed graph filters | Both configuration examples parse as JSON, include the full numbered interaction set and retain the three original colour groups. The separate interaction group uses blue. |
| Graph rendering | Combined view inspected in Obsidian. Existing material families and the blue evidence layer appear together. The original material filter is documented in Obsidian Graph Views. |

## Existing incomplete links

The static check counted 138 unresolved wikilink references before integration and 33 after it, counted once per source note and destination. The remaining items are 28 material-criteria SVG targets, four material-spiderweb SVG targets and the intentional study placeholder in the interaction template. The same 14 pre-existing Markdown image paths in original study notes point to missing local figures. These links are outside the interaction change.

## Evidence still to verify

- Study R02 denominators for the two secondary degradation percentages, and possible shared observations across Studies R01–R03.
- HORTUS production moisture basis and module count, the Embraced Wood corrigendum, and full test details for abstract-only or partially accessible sources.
- Shared evidence is documented for Studies P26/40, 34/36/37 and 43/44. The published full-scale and small-scale data for Study P26 and the reused tests in Study R11 were checked in primary full texts.

See [[Interactions/Integration-Audit]] for the complete file mapping and claim-specific follow-up.

## Category links

The category pages connect 27 original projects and studies to the extraction notes by material behaviour. The two remaining original studies, 28 and 29, are linked from the analysis index as research methods. The analysis view includes the original review and all 32 populated extractions. The bibliography notes for the 19 added publications are available from the extractions and included in the complete graph.

## Unified graph records

The active graph displays P01–P29 and R01–R19 through the same category links. Thirteen original records include their matching extraction. Each R record includes its extraction. The source notes retain full publication titles and evidence locators. The material graph mapping now uses the new note paths with the original relationships intact.
