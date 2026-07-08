# Instagram Content Pipelines — Creative Agency Stage 3 Integration

> **Added:** 3 Jul 2026  
> **Source:** Research + live Paper MCP test  
> **Status:** Research complete — ready for implementation

Three distinct pipelines for generating Instagram content, each suited to a different quality/cost tier:

| Pipeline | Format | Cost | Best for |
|----------|--------|------|----------|
| **carousels-mcp** | SVG→PNG carousel | **Free** (MIT) | Fast production: content → slides in one shot |
| **Paper MCP** | Editable artboards | Free/ $20/mo Pro | Premium campaigns needing manual human polish |
| **NotebookLM Video** | 60s vertical Reel | Google AI Ultra/Pro | Turning research/sources into snackable video |

---

## Pipeline 1: carousels-mcp (Free, Automated)

**Install:** `npx @houtini/carousels-mcp`  
**License:** MIT  
**Source:** https://github.com/houtini-ai/carousels-mcp  
**Requires:** Puppeteer for PDF/PNG (SVG-only works without it)

### 5 MCP Tools

| Tool | What it does |
|------|-------------|
| `list_templates` | Shows 6 built-in templates + any custom brand kits |
| `preview_slides` | Content → structured slide plan, editable before render |
| `render_slides` | Slide plan → SVGs + PDF/PNG output |
| `create_carousel` | Full pipeline: content in, carousel out |
| `create_template` | Build custom brand kit from a base template |

### 11 Slide Types
cover · content · code · quote · list · cta · stat · comparison · steps · takeaway · dataviz

### Integration into Stage 3
Route through creative-agency when user wants a carousel from article/transcript/copy. Use `create_template` with brand colors for consistency. Run `preview_slides` first for human review, then `render_slides` on approval.

---

## Pipeline 2: Paper MCP (Editable Canvas, Premium)

**Vendor:** paper.design  
**Pricing:** Free (100 calls/wk) / Pro $20/mo  
**Requires:** Paper Desktop app running locally

### Key Insight
> "A lot of design quality comes from tiny human edits — these are not always prompt problems, they're taste problems."

AI gets you to 90%, you polish the last 10% by hand. Currently if a carousel is off, you re-prompt. With Paper, you just drag.

### Paper MCP Tools
- `create_artboard` (1080×1350), `write_html`, `duplicate_nodes`
- `set_text_content`, `update_styles`, `get_screenshot`
- `get_font_family_info`, `get_fill_image`

### 9 Templates: brutalist-mono, data-card, terminal-readme, sticky-notes, etc.

### Live Test (3 Jul 2026)
7 parallel Sonnet 4.6 agents, 7-slide Instagram carousel, completed in 1m45s. Per-slide: ~25K tokens, ~1m13s, <1s variance across all agents.

### Caveats
- Paper Desktop must be running; 100 calls/wk free cap; $20/mo for sustained use

---

## Pipeline 3: NotebookLM Short Video Overviews

**Vendor:** Google (NotebookLM) — Nano Banana 2 Lite  
**Availability:** Google AI Ultra/Pro subscribers (free users coming)

Turns any source document (research, notes, PDFs) into a ~60-second vertical video for Reels/Shorts/TikTok. Not a Hermes tool — user operates in NotebookLM. Agent suggests as companion format in Stage 5 delivery.

---

## Format Decision Tree

| Source material | Recommended pipeline |
|----------------|---------------------|
| Blog post / Article | carousels-mcp (one-shot, free) |
| Premium brand campaign | Paper MCP (human polish) |
| Research paper / Complex doc | NotebookLM (60s video) |
| High-volume content calendar | carousels-mcp (fast, automated) |

---

## Integration Priority

| Pipeline | Creative Agency hook | Effort | Priority |
|----------|---------------------|--------|----------|
| carousels-mcp | Register as MCP server → Stage 3 tool | Low | P1 |
| Paper MCP | Premium Stage 3 option + manual polish gate | Medium | P2 |
| NotebookLM | Document in Stage 5 delivery options | Minimal | P2 |
