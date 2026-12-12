# lab

Experiments, prototypes and propositions for exploring how land, building and public data fit together. Personal projects, not official positions.

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | The lab's home page: a list of prototypes |
| `assets/lab.css` | The shared lab design system (see `DESIGN.md`) |
| `schema-explorer/` | Building and land schema explorer: a catalogue of Irish building and land datasets, their identifiers, joins and data-sharing agreements |

Every prototype is a single, self-contained HTML file, so the site needs no build step.

## Add a prototype

1. Make a folder named after it, such as `my-prototype/`, with an `index.html` inside that uses the lab design system (`DESIGN.md`).
2. Add one entry to the `P` list near the bottom of the root `index.html` (slug, title, status, date, one-line text).

## Publish with GitHub Pages

1. Settings → Pages → Build and deployment → Deploy from a branch → `main`, folder `/ (root)`.
2. Optional custom domain: add a CNAME record at your DNS provider pointing `lab` at `simonorafferty.github.io`, then enter the domain in the Pages settings.

GitHub Pages on a private repository needs a paid GitHub plan. On a free plan, make the repository public, or use Cloudflare Pages or Netlify, which can deploy from a private repository.

## Schema explorer notes

The explorer also runs as a Claude artifact. Outside Claude:

- **Contribute** prepares a suggestion instead of saving it. Set the `suggest-url` meta tag near the top of `schema-explorer/index.html` to this repository's new-issue address (`https://github.com/simonorafferty/lab/issues/new`) to open suggestions as pre-filled issues. Leave it empty to copy them to the clipboard. Issue links only work for visitors if the repository is public.
- **Downloads** (catalogue CSV, scenario brief) use ordinary browser downloads.
- **Copy link** uses the page's own address, with plain `#name` routes such as `#dataset-DS22`, `#link-DS22-DS09` or `#scenario-res`.

The catalogue data is embedded in the page. The source workbook is versioned separately (currently v0.4).
