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
| `plean/` | Plean (Irish for plan): a governance-aware project planner that takes evidence from any source through business case, PID, work breakdown, plan, RAID log and highlight reports |
| `property-data-exchange/` | Property Data Exchange (Beta): a proposal to tackle vacancy and dereliction with existing registers, read against the barriers to compulsory purchase |
| `exchange-model/` | The exchange model, annotated (Alpha): registers, exchange layer, gateways and consumers on one page, with barrier tags |
| `cistin/` | Cistin (Irish for kitchen): frame challenges with evidence and coaching, find ideas, and take each through a hypothesis, a safe-to-fail test, a plan and a decision |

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

## Property Data Exchange notes

Two pages, both self-contained. `property-data-exchange/` is the main explainer and `exchange-model/` is the annotated model, which links back to the lab home page.

- **Status:** the main page was set to Beta at the owner's request on 17 December 2026, and the model page is Alpha. The Beta criteria above have not all been met. In particular it has not yet been tested with three to five people from its audience, several legal points are marked "To confirm", and the barrier ratings on both pages are the author's judgement ("Inferred").
- **Position date:** 16 December 2026. The Derelict Property Tax was a Bill (Finance (No. 2) Bill 2026) at that date and needs checking against the enacted text.
- **Hidden sections:** the main page keeps four sections in the source with the `hidden` attribute (ownership of the layer, "Every signal is tested", the annotated model and "What changes"). Remove the attribute to restore them.
- The "ratings" tags on the model page use the lab rating dots (`.dot.good`, `.dot.mid`).

## Cistin notes

Cistin also runs as a Claude artifact, from the same single file. It is organised around challenges and ideas:

- **Challenges** (the start page): each challenge as a card with its progress, and “Waiting on you” (tests needing a decision, tests running, shortlisted ideas gone quiet).
- **A challenge page** (`#challenge-registration`): the framing, an **evidence** shelf (upload a file, paste notes, or add a Google Drive or web link), and the ideas, with a Shortlist toggle and Now/Next/Future horizon. Text files (.txt, .md, .csv, .json, .html) are read in the browser; for PDFs, slide decks and Word files you add a summary and key passages. Files themselves aren’t stored.
- **An idea workspace** (`#idea-OPT-084`): one page carries the idea through its hypothesis (usually one), a safe-to-fail test, a plan, and learning, with a stage bar.
- **All ideas** (`#ideas`): a portfolio review: balance by layer of the system × horizon, coverage by challenge, links between ideas, and a filterable list.
- **Learning** (`#learning`): tests waiting for a decision (Scale, Change course, Test again or Compost), the learning log, ideas gone quiet for 90 days, and portfolio reviews.
- **Coach panels** on each page ask questions from an editable bank (`#questions`). Answers and evidence feed the prompts. “✦ … with Claude” asks Claude inside Claude; “Copy prompt for Copilot or another assistant” copies the same prompt anywhere; “Paste its answer back” turns a JSON answer into a suggestion, or keeps plain text as notes.

Saving:

- **Inside Claude:** changes save to the artifact’s shared storage.
- **Outside Claude:** changes save only in the viewer’s browser (`cistin:edits` in local storage), and the ✦ buttons copy the prompt instead. “Copy all data as JSON” in the footer exports everything.

Starting content (challenges, ideas, hypotheses, example tests and the coach questions) lives in the arrays near the top of the page’s script. Edits saved by the earlier version still load: Shortlisted or Pursuing options become shortlisted ideas.

Routes are plain `#name` hashes: `#challenges`, `#challenge-<id>`, `#idea-OPT-084`, `#ideas`, `#learning`, `#questions`. Old links (`#themes`, `#frame-…`, `#opt-…`, `#hyp-…`, `#test-…`, `#hypotheses`, `#tests`) still work and open the matching page.

## Plean notes

Plean runs as a Claude artifact too, from the same single file.

- **Method:** it follows Tailte Éireann's own stages and innovation business case template (sections 3 to 15). Anything added from PRINCE2 (tolerances, highlight reports) or Agile (iterations, the team checkpoint) is marked "From PRINCE2" or "From Agile".
- **Governance:** Project Team > Project Steering Group > Programme Board > Management Board. Who decides each gate is marked "To confirm".
- **Evidence:** files (text, Markdown, CSV, JSON and HTML are read in the browser), pasted notes and chat, links, research and test results. Each item keeps its source and a trust mark.
- **Library:** policies, strategies and plans shared by every project (`#library`). Add them by upload, paste or link, with a summary and key passages. Sections 6 and 7 of a business case choose items from the library ("Choose from library"), and "Draft from library and evidence" drafts the alignment from their summaries, quotes and passages, citing them as L-01 and so on. The starter items are real Irish policies and strategies; their summaries were written for the prototype and are marked "To confirm".
- **Saving and helpers:** inside Claude, changes save to shared storage (collections `projects` and `library`) and the ✦ helpers ask Claude; outside, changes save in the browser (`plean:projects`, `plean:library`) and the helpers copy a prompt and let you paste the answer back.
- **Worked example:** a fictional project. "Reset the example" in its Edit dialog restores it.
- Routes: `#projects`, `#library`, `#p-demo`, `#p-demo-evidence`, `#p-demo-case`, `#p-demo-pid`, `#p-demo-plan`, `#p-demo-raid`, `#p-demo-reports`.
- **Alpha 2:** stage-gate and decision packs for the Programme Board, resource demand, baseline against actual.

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
