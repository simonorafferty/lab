# lab

Experiments, prototypes and propositions for exploring how land, building and public data fit together. Personal projects, not official positions.

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | The lab's home page: a list of prototypes |
| `assets/lab.css` | The shared lab design system (see `DESIGN.md`) |
| `data/catalogue.xlsx` | Master copy of the schema explorer's catalogue |
| `tools/build_catalogue.py` | Rebuilds the explorer's built-in data from the workbook |
| `CLAUDE.md` | Rules for Claude Code sessions in this repository |
| `schema-explorer/` | Building and land schema explorer: a catalogue of Irish building and land datasets, their identifiers, joins and data-sharing agreements |
| `cistin/` | Cistin (Irish for kitchen): frame challenges, compare options, write testable hypotheses, design experiments and pilots, and record what was learned |

Every prototype is a single, self-contained HTML file, so the site needs no build step.

## Add a prototype

1. Make a folder named after it, such as `my-prototype/`, with an `index.html` inside that uses the lab design system (`DESIGN.md`).
2. Add one entry to the `P` list near the bottom of the root `index.html` (slug, title, topic, status, date, one-line summary, trust flags).
3. Use the shared project page header: a "← Córas" link to `../` at the top, then the name with its Alpha or Beta tag (see "Project page header" in `DESIGN.md`).

## Move a project to beta

A project stays in **Alpha** while its shape and contents are still being worked out. Move it to **Beta** when all of these are true:

1. **Tested with real users.** At least three to five people from its intended audience have used it for their own tasks, and the main problems they hit are fixed.
2. **Main tasks work end to end.** For the schema explorer: find a dataset, join two datasets, and test a scenario, with no known errors.
3. **Contents checked.** Key facts marked "To confirm" have been checked with the source or custodian, or are clearly flagged as still unconfirmed. Nothing "Inferred" is presented as fact.
4. **Someone owns it.** There is a named owner, a working feedback route (issues), and a plan for keeping its data up to date.

To make the change:

1. In the root `index.html`, change the project's entry in the `P` list to `status:'Beta'`, update `updated`, and update its `flags` (remove a flag once nothing in the project carries it).
2. Note what changed and why in the project's own changelog or README section.
3. Open a pull request, check the card on the branch preview, and merge.

Beta projects keep the lab design system. A project leaves the lab when it graduates to an owner with its own design system and hosting.

## Publish with GitHub Pages

1. Settings → Pages → Build and deployment → Deploy from a branch → `main`, folder `/ (root)`.
2. Optional custom domain: add a CNAME record at your DNS provider pointing `lab` at `simonorafferty.github.io`, then enter the domain in the Pages settings.

GitHub Pages on a private repository needs a paid GitHub plan. On a free plan, make the repository public, or use Cloudflare Pages or Netlify, which can deploy from a private repository.

## Cistin notes

Cistin also runs as a Claude artifact, from the same single file.

- **Inside Claude:** changes save to the artifact's shared storage, and the ✦ helpers (Suggest options, Draft framing, Suggest hypotheses, Sharpen, What would make this fail?, Design with Claude) ask Claude, after the viewer agrees.
- **Outside Claude:** changes save only in the viewer's browser (`cistin:edits` in local storage), and the ✦ helpers copy a prompt to paste into Claude instead. "Copy all data as JSON" in the footer exports everything.
- **Starting content** (themes, options, hypotheses and example tests) lives in the arrays near the top of the page's script. Scores are starting judgements, and notes on the Irish context are marked "To check".
- **Tests have a plan step.** Each experiment or pilot can carry a plan (phases, tasks, owners, weeks and go/stop checkpoints), drafted by Claude or built by hand. A test with a plan moves from Designed to Planned.
- Routes are plain `#name` hashes: `#themes`, `#frame-citizen`, `#opt-OPT-074`, `#hypotheses`, `#hyp-H-89`, `#tests`, `#test-T-03`, `#learning`.

## Schema explorer notes

The explorer also runs as a Claude artifact. Outside Claude:

- **Contribute** prepares a suggestion instead of saving it. Set the `suggest-url` meta tag near the top of `schema-explorer/index.html` to this repository's new-issue address (`https://github.com/simonorafferty/lab/issues/new`) to open suggestions as pre-filled issues. It is set to this repository, which is public. Leave it empty to copy suggestions to the clipboard instead.
- **Downloads** (catalogue CSV, scenario brief) use ordinary browser downloads.
- **Copy link** uses the page's own address, with plain `#name` routes such as `#dataset-DS22`, `#map-key-EIRCODE` or `#scenario-res`. `#link-A-B` (from the removed Link two datasets page) still works and lines up that route on the map.

### Update the catalogue

`data/catalogue.xlsx` is the master copy. The explorer page carries a built-in copy of its data, so after changing the workbook:

```
pip install openpyxl
python3 tools/build_catalogue.py
```

Commit the workbook and the updated page together. `python3 tools/build_catalogue.py --check` tells you whether the page is out of date. Bump the version (README sheet, cell A1) and date (A2) for each new catalogue version.
