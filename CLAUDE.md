# Lab: instructions for Claude Code

This repository is a personal lab of prototypes about land, building and public data, published with GitHub Pages at https://simonorafferty.github.io/lab/. Each prototype is a single, self-contained HTML file. There is no build step for the site.

## Always

- Work on a branch and open a pull request. Never push to `main`.
- Use the lab design system (`DESIGN.md`, `assets/lab.css`) for every lab project, including Alpha and Beta ones. Do not introduce new colours, fonts or component styles; extend the design system instead, and document any addition in `DESIGN.md`.
- Keep pages accessible: 44px touch targets, 16px inputs, visible focus, tables that stack on phones, light and dark themes, no motion under reduced motion.
- Escape any data before it goes into HTML.
- Test changes before opening the PR: load each changed page and check there are no script errors (jsdom works: `npm i jsdom`). For the explorer, check the start page, a dataset link (`#dataset-DS22`), a route line-up (`#link-DS22-DS09`, which opens on the map) and a scenario (`#scenario-res`).
- Keep the lab notice: projects are personal prototypes, not official positions.

## Adding a project

1. New folder named after it, with `index.html`, linking `../assets/lab.css` (or inlining identical values, see below).
2. The shared project page header (see "Project page header" in `DESIGN.md`): a "← Córas" link to `../` at the top, the name with an Alpha or Beta status tag and the lab notice, a short introduction, pill navigation, then a line. Counts, versions and save status go in the footer.
3. One entry in the `P` list in the root `index.html`: slug, title, topic, status (`Alpha` or `Beta`), updated date, one-line summary, trust flags. Cards show only those fields.
4. Follow "Move a project to beta" in `README.md` when changing status. Do not move a project to beta unless the person asks.

## Schema explorer (`schema-explorer/index.html`)

- The same file also runs as a Claude artifact, so it stays one self-contained file with inline CSS. Its style values must match `assets/lab.css`.
- It detects where it runs (`IN_CLAUDE`). Inside Claude it uses `window.claude` for shared storage and downloads. Outside Claude, Contribute prepares suggestions (sent to the repo's issues via the `suggest-url` meta tag), downloads use the browser, and the "← Lab" link shows. Keep both paths working.
- Routes are plain `#name` hashes only (`#dataset-DS22`, `#trace-EIRCODE`, `#map-key-EIRCODE`, `#link-DS22-DS09`, `#scenario-res`). Never `#/path` or `#key=value`.
- **Catalogue data:** `data/catalogue.xlsx` is the master copy. Never edit the JSON inside the page by hand. Change the workbook, then run `python3 tools/build_catalogue.py` (needs `openpyxl`) and commit both. `--check` reports whether the page is out of date.
- When the catalogue changes: bump the version in `README!A1` (for example "version 0.5") and the date in `README!A2`, add a "Changes in v0.N" line to the README sheet, and keep the Linkage matrix sheet in step with the Fields sheet.
- Every fact should carry its source. Mark unverified values "to confirm" and this project's own inferences "inferred"; the explorer shows these as flags.
