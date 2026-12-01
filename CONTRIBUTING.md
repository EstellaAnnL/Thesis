# Contributing

Open the cloned folder in Obsidian. Make changes on a branch and submit a pull request. Add a primary source link and a methods section, figure, table or page locator for each quantitative claim. Describe which specimen, stage and test each result applies to. For absent values, distinguish figures pending full-text extraction from values confirmed absent in the accessible source.

Use one case per note. Keep the five headings and editable Mermaid blocks when adding or updating a case. Link source figures and credit the rights holder. Store local copies in Git only when the source license or rights holder permits redistribution.

## Study note checklist

Give each project, study or dataset its own note. Keep these five headings in order.

1. **Aim and research question** describes the problem and the intended contribution.
2. **Experimental and material methods** records material types, recipes and their reporting basis, preparation, sample dimensions, humidity, material moisture content, and temperature where applicable.
3. **Design implications** explains how the findings or methods inform design.
4. **Fabrication workflow** explains the sequence, equipment, conditions, and fabrication decisions.
5. **Conclusions and outlook** distinguishes demonstrated results, limitations, and proposed next steps.

Include one editable Mermaid diagram per section. Embed one or two relevant images per section wherever the original project team, research group, or publication provides a suitable figure. Place each image beside the text it explains and include its caption, credit, and original source link. Prefer full-size source files to gallery thumbnails. For local images, verify the file exists and inspect the crop at reading size. For remote images, open the direct URL and check legibility. If a figure is only in a paper, use a legible crop from the original when available and link to its exact figure or PDF page. If an original visual is unavailable, record that in the relevant section.

Finish with **Research publications** and link directly to the original paper, project report, or dataset. Add the note to the vault index.

## GitHub collaboration

The repository is intended to be private. Keep accepted work on main. Invite teammates as collaborators after GitHub access is set up. Each teammate can open their clone as an Obsidian vault, create a branch in GitHub Desktop, and work from that branch. A branch can remain open indefinitely. Publish it and open a pull request to main when the work is ready for review.

Suggested branch names include study/revisions-to-hygroshell and study/new-clay-study. Sync main and update your branch before the final regeneration. In a conflict limited to the generated feed, resolve the study notes first, then regenerate the feed from the resolved notes.

### Owner review and repository setup

The remote is [EstellaAnnL/Thesis](https://github.com/EstellaAnnL/Thesis). For the initial publication, authenticate as the owner, verify that the repository is private, and fetch origin to check for an existing default branch. If the remote is empty, push main. If it already has commits, preserve that history and integrate it before pushing. Add teammates from repository Settings using their GitHub usernames.

If the plan supports protection for private repositories, protect main with required pull requests, required code-owner approval, and up-to-date branches. This repository names @EstellaAnnL as code owner. A repository rule must enable the approval requirement. CODEOWNERS alone requests review. On a private GitHub Free repository, branch-and-PR collaboration relies on team agreement, since private branch protection is unavailable on that plan.

The workflow checks that the evidence feed is current on pull requests. Add **Study evidence feed is current** as a required status check after its first successful run, if branch protection is available. Keep the automation/material-review branch reserved for the workflow. It is regenerated from main.

### Keep the material review current

1. Copy [the study template](templates/Study.md) into Studies and give it a unique filename. Fill in the methods fields and source locator. Use explicit values like “not reported” or “not applicable” where appropriate. Keep the full written context and visual evidence in the study.
2. From the vault root run `node scripts/update-material-review.mjs` before committing. Commit the study and generated feed together. During an Obsidian editing session, `node scripts/update-material-review.mjs --watch` can regenerate the feed when a study file is saved, added or deleted. This runs while the terminal stays open.
3. Open [the generated evidence feed](material%20literature%20review/Study-Evidence-Feed.md) in Obsidian to inspect the result. The generator copies the structured fields as entered, or uses the existing methods section for older studies. Review any evidence that changes conclusions in [the material review](material%20literature%20review/README.md).

After a study lands on main, GitHub Actions regenerates the feed if needed. It opens or updates one PR from automation/material-review for the owner to review. This workflow does not merge the PR. Enable **Allow GitHub Actions to create and approve pull requests** in Settings → Actions → General so the repository token can open it. An automated PR can ask a collaborator to select **Approve workflows to run** before its validation check starts. With the recommended study-and-feed PR workflow, the feed merges with the study and no separate automation PR is needed.

## Miro to Obsidian

Use Miro for visual discussion and discovery. Use Obsidian for the canonical study record, evidence extraction and review history. Put new items in a Miro intake frame with a title, DOI or original URL, and the reason the study matters. Copy qualified items into Studies using the template. Save the Miro item URL in the note's miro_item property, and put the Obsidian filename or GitHub note link on the card so the team can find the accepted record.

For batches, export the selected intake frame to CSV and use it to reconcile titles and URLs before editing the vault. Use PDF for a visual snapshot. Deduplicate by DOI or original project URL before creating new notes. Once a study is in Obsidian, correct recipes, dimensions, citations and conclusions there. Review study PRs before marking Miro cards as incorporated. This process works without a live board integration. A later read-only Miro API importer would need board access and stable item IDs, and should create drafts for review.


## Material graph

Obsidian's native graph reads the generated `Materials/` notes and their internal links. The saved graph filter is `path:Materials -path:Materials/Research`. Folder names alone do not create graph edges. Provenance notes in `Materials/Research/` are excluded from the material graph filter, keeping project/research nodes hidden while source links remain available inside notes. Each source node links to its documented materials/recipes and original study note. Native Graph view does not label edges, so these are source nodes, not edge labels. Proposed trials link to the conclusion rather than acquiring a false published-study source. Graph node size follows note connectivity and cannot be fixed per material.

`data/material-graph.json` maps curated published material relationships. Update it alongside the relevant study evidence; do not infer species or recipes from project titles. Each recipe links only its documented constituents, without creating links between alternative fibres. Proposed screening recipes must say **proposed** and link to the conclusion rather than presenting untested combinations as project findings.

Run `node scripts/update-material-review.mjs` to refresh both the evidence feed and the native material notes; `--check` verifies both. `--watch` responds to changes in Studies. After changing graph JSON, rerun the command manually. When renaming or deleting material nodes in the mapping, remove the corresponding obsolete generated note before regenerating. Commit generated `Materials/` notes with the mapping. New study prose is not automatically classified into materials: review the mapping explicitly.


## Maintenance scripts

Obsidian reads the notes and links directly. Run scripts only to refresh generated content:

- `node scripts/update-material-review.mjs` updates the evidence feed and material notes; `--check` verifies them, and `--watch` follows study changes.
- `python3 scripts/plot-material-criteria.py` rebuilds the criterion SVG figures and register.
- `python3 scripts/plot-material-spiderweb.py` rebuilds the spiderweb SVG figures and register.

Graph relationships are curated in `data/material-graph.json`; chart inputs are in the other `data/` files. Commit source data and generated outputs together. The plotting scripts use Python's standard library and produce SVGs directly.
