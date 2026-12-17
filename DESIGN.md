# Lab design system

Every lab project uses this look while it is a lab project, so people can tell at a glance that it is an early prototype. The schema explorer is where the system came from; `assets/lab.css` holds the shared version.

## Use it in a new project

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/lab.css">
```

A project that must also run as a single file elsewhere (for example as a Claude artifact, like the schema explorer) can copy the tokens and the components it uses inline. Keep the values identical to `assets/lab.css`.

## Principles

- **Plain and quiet.** White page, near-black ink, grey for secondary text. One accent: highlighter yellow (`--hi`), used for the selected or "look here" state, never decoration.
- **Say how far to trust it.** Show status (Alpha, Beta) and trust marks (To confirm, Inferred) wherever a claim appears.
- **Light and dark.** Every colour is a `light-dark()` pair, and the viewer's theme choice (`data-theme`) is respected.
- **Usable everywhere.** 44px touch targets, 16px inputs, visible yellow focus ring, tables that stack on phones, no motion when reduced motion is set.

## Tokens

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| `--bg` | #ffffff | #1a1a19 | Page |
| `--ink` | #111111 | #ededeb | Text |
| `--quiet` | #5c5c58 | #a8a8a3 | Secondary text |
| `--plane` | #d8d8d4 | #2c2c2a | Side panels, hover |
| `--card` | #ffffff | #222220 | Cards, inputs |
| `--line` | #b9b9b4 | #4a4a46 | Borders, rules |
| `--soft` | #fbfaf7 | #232321 | Unselected pills, boxes |
| `--hi` / `--hi-ink` | #ffe600 / #111111 | same | Accent, selection, focus |
| `--hi-soft` | #fffbd6 | #2b2814 | Pale yellow ground for coach panels and empty “gap” cells |
| `--res` | #8a8a85 | #77776f | Restricted or secondary status |
| `--good` `--mid` `--low` | #2e7d4f #b7791f #b3261e | #5fbf86 #e0a84a #ff8a80 | Ratings |
| `--warn` / `--err` | #8a5a00 / #a1260d | #e0b060 / #ff9b85 | "To confirm" / "Inferred" and errors |
| `--beta` / `--beta-ink` | #ff8081 / #111111 | same | Beta status tag only. Coral with dark text (about 7.8 to 1 contrast). Do not use it for ratings or errors, which use `--low` and `--err` |

Type: Hanken Grotesk 400 to 700. Page title 26 to 40px, weight 600, line-height 1.05. Body 16px. Labels 13px. Nothing smaller than 11px, and only for badges.

## Components

| Class | What it is |
| --- | --- |
| `header`, `h1`, `header p` | Page title with a one-line context below |
| `.tabs` | Pill navigation; mark the current one with `aria-selected="true"` or `aria-current`. Add a count with a `<small>` inside the pill |
| `button`, `button.on` | Standard button; `.on` is the primary (yellow) action |
| `.chips` | Small toggle buttons, with an optional `<small>` count |
| `.badge.open`, `.badge.res` | Status: solid ink or muted |
| `.flag`, `.flag.inf` | Trust marks: "To confirm" (dashed amber), "Inferred" (dashed red) |
| `.tag` | Small yellow label such as "Suggested" or "Added" |
| `.key` | An identifier or code, such as Eircode |
| `.dot.good/.mid/.low` | Rating dot |
| `.panel` | Bordered content box |
| `.card` with `.domain`, `h3`, `.meta` | Item card, as on the explorer map and the lab home page |
| `.banner` | Yellow full-width notice |
| `.nums` | Large key figures with labels |
| `table.stack` in `.scroll` | Tables that stack on phones; add this script once in `<head>` to label cells: |

```html
<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script>
```

## Project page header

Every page follows the same order: a back link to the home page, the name with its status tag and the lab notice, a short introduction, pill navigation, a line, then the content. Meta information (versions, counts, save status, last updated) goes in the footer.

| Class | What it is |
| --- | --- |
| `.backlab` | "← Córas" link to `../` above the name. Hidden when the page runs as a Claude artifact |
| `.titlerow` | The name (`h1`), a `.status` tag and a `.notice`, on one line that wraps |
| `.status.alpha` | Yellow pill (`--hi`) for Alpha |
| `.status.beta` | Coral pill (`--beta` with `--beta-ink` text) for Beta |
| `.status.sm` | Smaller tag, for cards and legends |
| `.notice` | The lab notice beside the tag: "Personal prototype, not an official position" |

## Additions from Cistin

Cistin needed a few components the explorer didn't. They use only the existing tokens and are in `assets/lab.css`; Cistin inlines identical values so it can also run as a Claude artifact.

| Class | What it is |
| --- | --- |
| `header .lede` | A short plain-language introduction under the page title, in full ink at 16–18px |
| `.item`, `.item .top`, `.item .body`, `.item.sel` | Expandable list row: ID, title and meta on top; detail below when selected. The selected row gets a yellow inner edge |
| `.sugg` | A dashed box holding something suggested (for example by Claude), paired with a `.tag` reading "Suggested" and an accept button. Nothing in it is saved until accepted |
| `.matrix`, `.matrix .cell`, `.cell.hot` | A small grid (for example importance × evidence). `.hot` marks the cell to act on first, in `--hi` |
| `.steps` | A row of numbered steps in one bordered strip, explaining a flow |
| `.pipe` | Four counts along the bottom of a `.card` |
| `.links` | A list of outside links on an item |
| `.choices`, `.choice` | Radio choices as bordered cards, each with a bold name and a one-line explanation. The chosen card gets the yellow inner edge |
| `.gantt`, `.g-head`, `.g-phase`, `.g-row`, `.g-task`, `.g-track`, `.g-bar`, `.g-bar.ms` | A simple plan timeline: tasks grouped by phase, each with a tick box, owner and weeks, and a bar across a week grid (`--n` weeks). Checkpoints are yellow diamonds. On phones the bars hide and the weeks show as text |
| `dialog` with `form` | Edit forms. Bordered like `.panel`. The backdrop is black at 35% opacity, the only colour outside the tokens |

Added in the Cistin redesign (December 2026):

| Class | What it is |
| --- | --- |
| `.layout`, `.col`, `.side` | Main column plus a 280–360px side column (used for the coach). One column below 960px, with the side column after the main one |
| `.head`, `h2.title`, `p.q`, `.crumbs` | Page heading for a record: breadcrumbs, title, the question or summary, and counts (`.nums`) on the right |
| `.coach`, `.qs` | Coach panel: `--hi` border on `--hi-soft`, question groups in `details`, numbered questions as full-width 44px buttons (the chosen one gets the yellow inner edge), an answer box, and buttons for Claude, copying the prompt for another assistant, and pasting an answer back |
| `.stagebar` | Five steps in one bordered strip; done steps in ink with a tick, the current step in `--hi` |
| `.stage`, `.stage.go` | Small pill for an idea’s stage or a decision; yellow once there’s a hypothesis or more |
| `.tog`, `.tog.on` | Pill toggle (for example Shortlist); ink when on, with `aria-pressed` |
| `.decide` | A grid of decision buttons, each with a bold name and one-line explanation |
| `.balance`, `.br`, `.cell`, `.cell.gap` | Layer × horizon grid of counts as buttons; empty cells are dashed in `--warn` on `--hi-soft` |
| `ul.cover`, `.meter` | Name, bar and counts per row; stacks on phones |
| `ul.plain`, `ul.ideas`, `.grow` | Ruled lists; idea rows wrap so the stage and toggle drop under the title on phones |
| `button.dark`, `button.linkish`, `button.small`, `.btnlike`, `.vh` | Ink button for the main assistant action, a button that looks like a link, a compact button, a label styled as a button (for file inputs), visually hidden |

## Additions from Plean

Plean (the project planner) reuses shared components from `assets/lab.css`, including `.gantt`, `.matrix`, `.stagebar`, `.decide`, `.coach` and `.sugg`. It adds only these, all built from existing tokens and inlined in `plean/index.html`:

| Class | What it is |
| --- | --- |
| `.prose` | A block of user-written text that keeps its line breaks, at reading width |
| `.todo` | A gap still to fill, such as "[TO BE COMPLETED]", in `--warn` |
| `.g-head .g-track span.now` | The current week on a `.gantt` header, in full ink and bold |
| `.sheet` | A document-width column (860px) for business cases, PIDs and reports |
| `@media print` | Prints the current document on A4: hides navigation, buttons, suggestions and side panels, and shows tables as tables |

The policy and strategy library adds no new styles: it reuses `.item`, `.chips`, `.flag` (also for "Superseded") and the `.choices` checklist.

Method marks reuse `.badge.res` with the words "From PRINCE2" or "From Agile", for anything that is not part of Tailte Éireann's own method.

## Additions from Property Data Exchange

The two Property Data Exchange pages add only layout components built from existing tokens, inlined in each page.

| Class | What it is |
| --- | --- |
| `.rts`, `.rt` | A row of small pills, each with a `.dot` rating and a short label such as a barrier code. Used to tag which barriers a part of the model could help with |
| `.reg3`, `.what`, `.what.no` | A three-column grid of cards that each have a "what it holds" part and a "what it does not show" part on `--hi-soft` |
| `.flow`, `.stk`, `.colnote` | A four-column flow (registers, exchange, gateways, consumers) that drops to two and one columns on narrower screens |
| `.cascade`, `.bar`, `.state-tab`, `.state-panel`, `.fnode`, `.cpo-step` | Main page only. Expandable bar rows, pill tabs, a selectable flow diagram and an eight-step stepper. Selected states use `--ink` on `--bg`, and ratings use `--good`, `--hi` and `--low` |
| `.status.beta`, `.status.alpha` | As in "Project page header" |

## Leaving the lab

When a project graduates, it can take on its own or its organisation's design system. Until then, keep it on this one.
