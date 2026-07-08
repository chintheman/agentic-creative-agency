# Pipeline Routing Reference (v2.1 — vendor-neutral)

**Task-size routing principle:** Engagement tier determines the tool.
- **Express / single image:** route to `image_draft`→`image_hero` (FLUX). Generate, deliver, done. No Figma.
- **Standard+ / multi-asset / brand-level:** route concept via `image_draft` (FLUX, Stage 2), then build scaffold via `brand_design` (Figma MCP, Stage 3) for human refinement. The user's words: "sometimes I just want the generated image for a social post, sometimes it's a bigger design task and the generated image gives me a head start and I do the rest on Figma."

Capability is referenced by **role**, never by hardcoded model name. Roles resolve through `~/.hermes/config/routing.json`. When the frontier moves, update that one file — nothing here or in the pipeline logic hardcodes a vendor.

## Format → Role Map

| Format | Primary skill | Role(s) | Notes |
|---|---|---|---|
| Social post — image | api-image-generation / image-prompt-guide | `image_draft` → `image_hero` | draft first, render approved |
| Social post — copy | humanizer | `reasoning_copy` | |
| Carousel (multi-slide) — Express/Quick | image-prompt-guide + humanizer | `image_draft`→`image_hero` + `reasoning_copy` | Use for photographic/abstract carousels or rapid prototyping | consistency rules — see flux-prompt-guide §narrative-fit |
| Carousel (multi-slide) — Standard+ Premium | brand-dna + humanizer | `brand_design` (Figma MCP) + `reasoning_copy` | Use for brand-level carousels, any client-facing multi-slide work. Figma MCP produces editable design-system output with token-bound colors, typography, and component reuse. See note: AI builds Figma scaffold + FLUX fills, human refines craft layer. | See creative-agency Stage 3 §Figma MCP scaffold and handoff workflow |
| Landing page / site | claude-design | `web_build` | wireframe → build |
| Video — text-to-video | ai-video-generation | `video` | storyboard → generate |
| Video — HTML composite | hyperframes | `web_build` → `video` | cheaper/faster fallback path |
| Deck / slides | claude-design | `web_build` | |
| Logo / brand asset | api-image-generation | `image_hero` | |
| Diagram (system) | architecture-diagram | `fast_bulk` | |
| Diagram (hand-drawn) | excalidraw | `fast_bulk` | |
| Long-form copy / article | humanizer | `reasoning_copy` | |
| Market research | delegate_task (web) | `fast_bulk` | |
| Report (HTML) | html-comparison-report | `fast_bulk` | |

## Role Resolution

Every stage handler that needs a model looks up its role in `~/.hermes/config/routing.json`, e.g.:

```
role = "reasoning_copy"
config = read ~/.hermes/config/routing.json
provider, model = config["roles"][role]["provider"], config["roles"][role]["model"]
```

If the primary is unavailable, fall through to `config["roles"][role]["fallback"]` before hard-failing.

## Delegate_task Patterns

### Parallel generation (recommended — Stage 2/2.5)
```
Copy track    ──→ delegate_task (humanizer, role=reasoning_copy)
Visual draft  ──→ delegate_task (image-prompt-guide, role=image_draft)
Research      ──→ delegate_task (web/search, role=fast_bulk)   [if needed]
                       ↓
                Reconvene → Strategy gate (2.5) → Production (Stage 3)
```

### Sequential review gate (Stage 4)
```
1. Load creative-review skill
2. For each output type, run the appropriate gate:
   - Image → image-critique (role=vision_review — Gemini)
   - Web   → design-lint (terminal-based, no model role needed)
   - Copy  → inline brand voice check (role=reasoning_copy — Sonnet 4.6)
3. Always run brand-dna check
4. Always run critic-handbook 5-dimension review (role=creative_judgment — Sonnet 4.6)
5. GATE VERDICT: SHIP / FIX / REVISE / BLOCK
```

**Judgment routing (autonomous-first, Jul 8 2026):** Subjective quality/tone/direction calls run on `creative_judgment` (Claude Sonnet 4.6 via Anthropic API). This covers the creative-director orchestration seat, the `reviewer` 5-axis review, and the `content-stylist` voice check. Since human-in-loop craft polish is optional (the operator may not have Figma skills), autonomous output quality leans on strong reasoning at these seats + the reflexion review loop — not on a human taste layer. Visual QA stays on `vision_review` (Gemini). Bulk/mechanical work (diagrams, reports, market research) stays on `fast_bulk` (deepseek-v4-flash) — this role IS in active use (see Format→Role map above), not orphaned.

## Error Recovery

| Failure | Action |
|---|---|
| Image generation fails | Retry with simpler prompt. If still fails, fall back to claude-design HTML composite. |
| Video times out | Fall back to hyperframes (HTML→MP4, faster, cheaper). |
| Model/tool unavailable | Route to the fallback declared in `routing.json` for that role. Never hard-fail on one vendor. |
| Gate returns BLOCK | Present to client with structured report + recommended fix. Never auto-retry a BLOCK. |
| Subtask stalls | Spin a diagnostic subagent on `fast_bulk`; keep other parallel tracks moving. |

## Brand Lifecycle

1. Check if brand exists: `ls ~/.hermes/skills/creative/brand-dna/brands/`
2. If not found: ask user to create one (`/agency dna create <name>`)
3. Load brand before Stage 0
4. Validate output against brand at Stage 4
5. Never create output without a brand context

## Changelog

- **v2.1 (2026-07-08):** Added task-size routing principle at top. Split carousel routing into Express/Quick (FLUX) and Standard+ Premium (Figma MCP scaffold + handoff). Updated Figma workflow reference to match SKILL.md 2.9.0 rename. Added `brand_design` role to routing.json.
- **v2.0 (2026-07-03):** Rebuilt from hardcoded model names (DS V4 Pro, Claude Sonnet 4.6, FLUX) to role-based indirection via `routing.json`. Renamed `flux-prompt-guide`→conceptually `image-prompt-guide` role mapping (skill file itself not yet renamed — see checklist item 8). `hyperframes` retained as vendor name since it's a specific open-source tool, not a swappable model.
