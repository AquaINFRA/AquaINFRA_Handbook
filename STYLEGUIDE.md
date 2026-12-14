# AquaINFRA Handbook Style Guide

This guide codifies the writing conventions used across the handbook so that new chapters feel consistent with what's already there. Apply it whenever you author or review content. Pair it with [CONTRIBUTING.md](CONTRIBUTING.md) and the [Template Guideline](docs/trainings/_TEMPLATE/Template_Guideline.md).

---

## 1. Voice & tone

**Tone: Engaging Academic.** Substantively rigorous, accessible in delivery. Imagine writing for a marine biologist who has never used Galaxy.

- **Write to "you"**, not "the user" or "researchers" (third person feels distant).
- **Active voice over passive.** *"The workflow assigns each point to a unit"*, not *"each point is assigned to a unit by the workflow"*.
- **Short paragraphs.** 2-4 sentences. Break long blocks with subheads, bullets, or callouts.
- **Concrete over abstract.** Prefer *"click Import to Galaxy"* over *"initiate the import process"*.

### Avoid AI tics

These words and phrases are flags that the prose drifted into generic AI tone. Rewrite if they appear:

- *delve, tapestry, journey, navigate the landscape, in the realm of, harness*
- *Let's dive in / Let's explore / In this chapter we will explore*
- *It's worth noting that, It is important to note*
- *Comprehensive solution, robust framework, cutting-edge*
- Em dashes (`—`) and en dashes (`–`) — use a regular hyphen (`-`), comma, parentheses, or rephrase
- Triple-bullet padding ("First, ... Second, ... Third, ...") when two ideas would do

---

## 2. Capitalisation & brand naming

Be strict and consistent:

| Correct | Wrong |
|---|---|
| AquaINFRA | Aqua-INFRA, aquainfra, AquaInfra |
| FAIR | Fair, fair |
| EOSC, AIP, VRE, D2KP, DDAS, DGA | mixed-case variants |
| Aqua Galaxy | AquaGalaxy, aqua galaxy |
| Mann-Kendall | Mann Kendall, mann-kendall |
| Zenodo | ZENODO |
| Galaxy | (when referring to the platform) galaxy |
| OGC API | ogc api |
| GitHub, GeoJSON, MyBinder | github, geojson, mybinder |

### First-mention convention

On first mention of an acronym, spell it out and link to the [Glossary](docs/reference/glossary.md):

> the **[AquaINFRA VRE]({{ relative_root }}reference/glossary#vre)** (Virtual Research Environment, powered by [Aqua Galaxy]({{ relative_root }}reference/glossary#aqua-galaxy) at `aqua.usegalaxy.eu`)

Then plain "VRE" is fine. Every glossary anchor linked from any training chapter **must** have a matching `<tr id>` entry in `docs/reference/glossary.md`. Check for broken anchors before committing.

---

## 3. Headings

- **Sentence case**, not Title Case. *"Workflow concept"*, not *"Workflow Concept"*.
- One `H1` per page (used by the chapter title). H2 for top-level sections. Avoid jumping H2 → H4.
- The first H1 on every page gets a blue accent bar automatically via CSS - **do not wrap it in any custom container or class**.
- No trailing punctuation in headings.
- Anchors are auto-generated from heading text by Kramdown. To set an explicit ID for cross-linking, append `{#anchor-name}`.

---

## 4. Punctuation & formatting

- **No emoji or icon glyphs, anywhere.** They don't match the aquainfra.eu style; keep the UI minimal. This includes headings, callouts, and list bullets. Plain navigation arrows (`←` `→`) and the `·` separator are fine.
- **No em or en dashes.** Use `-` or rephrase.
- **No double spaces** after periods.
- **Smart quotes off** — use straight quotes (`"..."`, `'...'`) for code compatibility.
- **`code spans`** for filenames, parameter names, UI labels you click (*Run*, *Import*), short URLs, and CLI snippets.
- **Bold** for terminology emphasis on first use only. Stop bolding after that.
- *Italic* sparingly, mostly for emphasis or paper titles.
- **Bullet lists** for 3+ parallel items. For 2 items, use prose.

---

## 5. Page anatomy (chapter pages)

Every chapter follows the same structure - see [Template Guideline](docs/trainings/_TEMPLATE/Template_Guideline.md):

1. Chapter title H1 (`# Title`, no numeric prefix) - blue accent bar is auto-applied by CSS
2. Meta line (`<p class="chapter-meta">Chapter X of N</p>` - position only)
3. **"About this chapter" box** (`<div class="chapter-intro">`) - one short paragraph framing the video
4. **Video** - the pre-clipped iframe
5. **Then nothing**, except: a diagram/chart for workflow chapters, or the research question / result + future where they apply

The video does the teaching; the page is a brief, visual-first frame. Do **not** add Key points, Key takeaways, appendices, or any re-narration of the video.

---

## 6. Linking

- **Internal links** use the site's relative-root Liquid pattern:
  - `{{ relative_root }}reference/glossary#fair`
  - `{{ relative_root }}06_use_cases`
  - **Never** use `{{ '/path' | relative_url }}` - it breaks under the GitHub Pages subpath.
- **External links** open in a new tab automatically via `external-links.js` - no need to add `target="_blank"` yourself.
- **YouTube deep links** use the `&t=Xs` form so they jump to the exact second.

---

## 7. Code blocks

Always specify a language for syntax highlighting:

```markdown
    ```r
    library(specleaner)
    result <- m_detect(data, "MeanAnnualTemperature")
    ```
```

Languages used in this handbook: `r`, `python`, `bash`, `yaml`, `json`, `html`, `mermaid`, plain (no language for output traces).

---

## 8. Tables

Wrap tables in `<div class="table-wrapper">` so they get responsive overflow:

```html
<div class="table-wrapper">
    <table>...</table>
</div>
```

Use HTML tables (not markdown pipes) when you need spans, alignment, or HTML inside cells.

---

## 9. Callouts

Two flavours are supported:

**GitHub-style** (auto-styled by the alert transformer in `default.html`):

```markdown
> [!NOTE] Title here
> Body content.
```

Types: `NOTE`, `TIP`, `IMPORTANT`, `WARNING`, `CAUTION`.

**Custom callout block** (use for "At a glance" and other structured callouts):

```html
<div class="callout">
    <strong>At a glance</strong>
    <ul>...</ul>
</div>
```

Variants: `.callout--info`, `.callout--warning`.

---

## 10. Images & media

- Place screenshots under `docs/assets/images/`.
- Use `.webp` when possible, `.png` as fallback.
- Every `<img>` needs meaningful `alt` text (not "screenshot").
- Maximum image width 1200px (file size matters for slow connections).
- YouTube embeds use the `<div class="video-container">` wrapper for responsive sizing.

---

## 11. Inclusivity

- Don't assume the reader's gender (use "they" or rewrite).
- Don't assume the reader's geography ("everyone in Europe" is fine; "every reader" is better).
- Don't assume the reader's background ("if you've used Galaxy before…" is OK as a flag, not a gate).

---

## 12. Rendering on aquainfra.eu

The main home of this handbook is [aquainfra.eu/training](https://aquainfra.eu/training). That site reads the Markdown files in `docs/` from the `main` branch and renders them with its **own** styles. It does not load our CSS, JavaScript or layouts. GitHub Pages is a preview. Write every page so that it reads correctly on aquainfra.eu, and never try to override the main site's look.

What aquainfra.eu does with our files:

- Converts the Markdown to HTML and keeps raw HTML as written.
- Rewrites relative links and `{{ relative_root }}` to `/training/...`, and loads images from `raw.githubusercontent.com`.
- Renders ```` ```mermaid ```` blocks.
- Builds its own sidebar and Use Cases page from front matter and `docs/_data/use_cases.yml`. It does not show our previous/next buttons, glossary tooltips or use case map.

Rules:

- **Only these classes are styled there:** `video-container`, `table-wrapper`, `callout` (with `callout--tip` and `callout--important`), `badge`, and the homepage hero and step classes. Other classes, such as `chapter-intro`, `chapter-meta`, `diagram`, `figure-pair`, `flow-step` and `knowledge-check`, are allowed only because their content still reads correctly without styling. Check any new class on aquainfra.eu first.
- **No inline `style="..."`.** The main site keeps inline styles, so they override its look. Add a class to `docs/assets/css/theme.css` instead.
- **No blank lines inside a `<figure>` or `<svg>`.** A blank line ends the HTML block in Markdown, and on aquainfra.eu everything after it disappears from the figure.
- **Inline SVG diagrams must carry their own colours.** Give every `<text>` its `fill`, `font-size` and `font-weight` as attributes, and start the drawing with a background `<rect class="fig-canvas">`. Our CSS still wins on GitHub Pages, so mobile sizes keep working there.
- **Diagrams:** Mermaid, inline SVG written as above, or a PNG image all work on both sites.
- **No Liquid** (`{% ... %}`) in chapter pages. `{{ relative_root }}` is the only Liquid output that aquainfra.eu understands.

Run `python3 tools/check_aquainfra.py` from the repository root before you push. It checks these rules, together with the no em dashes, no emoji and no inline styles rules above.

---

## When in doubt

Read three existing chapters and match their voice. If something feels off, it usually is - trust the instinct and rewrite.
