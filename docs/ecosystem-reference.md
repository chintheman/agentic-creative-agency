# Creative Agency Ecosystem — Complete Reference

> **Doc version:** v1.3
> **Compiled:** 2026-07-08 · **Last revised:** 2026-07-08
> **Source:** Live sessions — Figma MCP integration test, autonomous-first pivot, FAL pricing verification, FLUX→Figma unlock proven
> **Status:** Living document — bump the version and changelog on every substantive edit.

---

## Table of Contents

1. [Architecture Overview](#1-architecture-overview)
2. [Tools Breakdown](#2-tools-breakdown)
3. [Profiles Breakdown](#3-profiles-breakdown)
4. [Skills Breakdown](#4-skills-breakdown)
5. [Workflows](#5-workflows)
6. [The Figma MCP Assessment (autonomous-first)](#6-the-figma-mcp-assessment)
7. [Quality & Review Systems](#7-quality--review-systems)
8. [Visual Design System](#8-visual-design-system)
9. [Cost & Routing](#9-cost--routing)
10. [File Map](#10-file-map)
11. [Open Items & Next Experiments](#11-open-items--next-experiments)

---

## 1. Architecture Overview

**Operating thesis (v1.3, Jul 8 2026): AUTONOMOUS-FIRST.** The agency delivers finished work end-to-end without a mandatory human craft layer. Quality comes from strong-reasoning judgment seats (Claude Sonnet 4.6) + the reflexion review loop, not a human taste pass. FLUX is the default premium path. Figma MCP is an **optional** scaffold+handoff layer, used only when the operator has the Figma craft skills to finish it — which the current operator does not, so the default path skips Figma.

```
                    Creative Agency Architecture (autonomous-first)
┌─────────────────────────────────────────────────────────────────┐
│                    ENGAGEMENT LIFECYCLE                          │
│  INTAKE → SCOPE → PRODUCTION → PRESENTATION → CLOSE              │
└─────────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                   7-STAGE PIPELINE                               │
│  Stage 0: BRIEF ──→ brand DNA + account doc + present            │
│  Stage 1: PLAN  ──→ skill/role assignment, scope statement       │
│  Stage 2: CONCEPT ──→ visual draft + copy (parallel)             │
│  Stage 2.5: STRATEGY GATE ──→ 🟡 BLOCKING approval               │
│  Stage 3: PRODUCTION ──→ FLUX render (default) · Figma optional  │
│  Stage 4: REVIEW ──→ reflexion loop (Sonnet judge) + video gate  │
│  Stage 5: PRESENTATION ──→ deliver with framing                  │
│  Stage 6: CLOSE ──→ archive + account memory + brain deposit     │
└─────────────────────────────────────────────────────────────────┘
                           │
          ┌────────────────┼────────────────┐
          ▼                ▼                ▼
┌─────────────────┐ ┌────────────┐ ┌────────────────┐
│  image_generate  │ │ Figma MCP  │ │ claude-design   │
│  (FLUX — DEFAULT)│ │ (OPTIONAL) │ │ (HTML artifacts)│
│  ~15-30s         │ │ scaffold + │ │ ~2min           │
│  $0.008–$0.06/img│ │ loadImage  │ │ Claude.ai h/off │
└─────────────────┘ └────────────┘ └────────────────┘
```

### Engagement Tiers

| Tier | Trigger | Human Gates | Figma? |
|------|---------|-------------|--------|
| **Express** | Single asset, low ambiguity | Optional final only | No — FLUX direct |
| **Standard** | One deliverable, creative choices | Strategy gate + final present | Optional |
| **Project** | Multi-asset / multi-format | Scope + strategy + milestones + final | Optional |
| **Retainer/Campaign** | Ongoing body of work | All gates + per-deliverable sign-off | Optional |

### Routing Principle (v1.3)

**Task-size routing:** engagement tier sets the tool.

- **Express / single image:** `image_draft`→`image_hero` (FLUX). Generate, deliver, done.
- **Standard+ / multi-asset / brand-level:** default is still FLUX-autonomous. Figma is invoked **only when the operator commits to finishing the craft layer**. When they don't (current default), stay on FLUX + reflexion loop.
- **Project / Retainer tiers (resolves old item #15):** these compose the Standard+ path **once per deliverable** — there is no distinct routing logic, just repetition of the Standard+ tool path with the extra scope/milestone gates from the tiers table.

---

## 2. Tools Breakdown

> **⚠️ All cost figures are point-in-time (verified Jul 8, 2026 against FAL via pricepertoken.com) and are variable market pricing — re-verify periodically, do not treat as constants.**

### 2.1 Image Generation — Primary (FAL, via `image_generate`)

Active backend: **FLUX 2 Klein 9B** (per Hermes tool config). Verified FAL per-image pricing (1024×1024 normalized):

| Model | Real FAL $ / img | Speed | Best For |
|------|------------------|-------|----------|
| **FLUX.2 Dev** | ~$0.0084 | ~15s | Cheap hero / draft-quality |
| **FLUX.2 Klein 4B** | ~$0.012 | ~15s | Standard hero visual, concept art |
| **Flux 1.1 Pro Ultra** (`image_hero`) | ~$0.060 | ~30s | Premium client-facing final |
| **FLUX.2 Pro** | ~$0.073 | ~30s | Top-tier photographic |

**Pricing correction (resolves old items #2, #9, #14):** earlier doc versions claimed "~$0.002" for Klein and "~$0.003" for Schnell. **Both were wrong.** FAL's cheapest FLUX tier is ~$0.008–$0.012; there is **no FLUX Schnell or Klein-9B row on FAL** in the verified table (Schnell is a Replicate model). The draft→hero split is **retained** because it is genuinely economical: ~$0.01 draft vs ~$0.06 hero is a real ~6x gap. FAL median across 61 models is ~$0.037/img.

**Known limitations:**
- Text rendering unreliable — garbled pseudo-text (use Flux+PIL hybrid §2.3 for text-critical work).
- Each image is a flat PNG — no editability until embedded in Figma (§2.4, `loadImage`).
- Style consistency across multiple generations needs careful prompting (why per-slide carousel quality drops, §5.3).

### 2.2 Image Generation — Fallback (Replicate API)

Trigger (resolves old ambiguity): switch to Replicate when a FAL `image_generate` call **errors or times out twice consecutively** — not manual eyeballing. See SKILL.md Stage 4 "Provider-down detection".

| Model | Quality | Cost | When |
|-------|---------|------|------|
| `flux-schnell` | ⭐ 6/10 | ~$0.003 | Quick drafts, concept validation |
| `flux-dev` (Pro) | ⭐ 9/10 | ~$0.05 | Client-facing delivery |

API key at `REPLICATE_API_TOKEN` in `.env`.

### 2.3 Flux + PIL Hybrid (Text-Critical Work)

For visuals needing accurate text (framework lists, chat mockups, data labels):

| Layer | Tool | Job | Cost |
|-------|------|-----|------|
| **Background** | Flux Pro (Replicate) | Atmospheric lighting, textures, depth | ~$0.05 |
| **Foreground** | Python PIL | UI elements, pixel-perfect text, brand fonts | Free |

Proven on the sg-governance LinkedIn visual (3 Flux-only text attempts failed; hybrid succeeded in one pass).

### 2.4 Figma MCP — OPTIONAL Scaffold + Embed Layer

**Status:** ✅ Connected · **Role: OPTIONAL** (autonomous-first demoted it from "premium" to "optional").

| Aspect | Detail |
|--------|--------|
| **MCP server** | `mcp-figma-ui` (figma-ui-mcp) |
| **Plugin** | Figma UI MCP Bridge (re-run limitation tests on any plugin bump) |
| **Tools** | `figma_read`, `figma_write`, `figma_docs`, `figma_rules` |
| **Marginal cost** | $0 per call (plugin/bridge) — human/Figma-seat time is the only cost |

**✅ FLUX→Figma image embedding — SOLVED (old item #1, the unlock).** Proven Jul 8, 2026 and screenshot-verified. The working call is:

```js
await figma.loadImage("<flux_png_url>", {
  parentId, x, y, width, height, cornerRadius, scaleMode: "FILL"
});
```

`loadImage` fetches on the bridge's **networked main thread** and renders correctly. Two dead ends (do not use):
- ❌ `figma.create({ fill:{ type:"IMAGE", url } })` → returns `"OK"` but renders **BLANK** (silent false positive).
- ❌ `figma.createImageAsync(url)` → `not a function` (not exposed; the write sandbox has no `fetch`).

This closes the loop: FLUX generates a 9/10 hero → `loadImage` drops it into a token-bound Figma frame with **zero manual steps** → editable infrastructure + beautiful pixels. **Always screenshot + vision-verify after embedding — the API "OK" is not proof the pixels rendered.**

**Autonomous-output ceiling (unchanged, still true):** when the agent *designs a layout from scratch* in Figma, visual polish is ~4/10 ("programmer art") — structurally correct, aesthetically flat. So Figma's value is (a) embedding FLUX images via `loadImage`, (b) token/component structure, (c) reading & fixing an existing human-made design — NOT generating layouts. Under autonomous-first, if the operator won't finish the craft layer, **skip Figma and deliver FLUX + reflexion output directly.**

### 2.5 carousels-mcp — SVG Template Engine

| Aspect | Detail |
|--------|--------|
| **Status** | ⚠️ Deprecated for client-facing work ("horrible" — sterile SVG templates) |
| **Use** | Internal prototyping / rapid drafts only |
| **Brand kit** | `~/.hermes/carousels-templates/0xsteamboat.json` (corrected path — NOT under `config/`) |

Duplicate-source-of-truth note (old item #8): this kit encodes brand constants that overlap `brand-dna` (§8.1) with no auto-sync. Since the tool is deprecated for client work, treat `brand-dna` as canonical and this file as archived — do not edit it for live work.

### 2.6 claude-design — HTML Artifact Designer

Role `web_build`. Output: self-contained HTML (landing pages, decks, prototypes).

**Cost model (HARD RULE):** never direct Anthropic API for web builds. DeepSeek Flash for functional iteration; escalate to Claude only when client-facing AND functionally correct, routed through the **Claude.ai handoff** (subscription, $0 API). (The one authorized Anthropic-API exception is the creative-judgment seats — see §3/§9.)

### 2.7 Video Production

| Tool | Speed | Marginal Cost | Best For |
|------|-------|---------------|----------|
| **ai-video-generation** | ~2-5 min | ~$0.10–$0.50 | Text-to-video, cinematic |
| **hyperframes** | ~1 min | Cheap | HTML composites, rapid video |
| **NotebookLM** | ~1 min | $0 (Google sub) | Research → 60s Reel |

**Video quality gate (resolves old item #10):** video now has a dedicated pre-delivery gate — Motion Clarity Test (muted, message readable in 3s), first+last frame `vision_review`, duration/platform fit, brand check. See SKILL.md Stage 4.

---

## 3. Profiles Breakdown

**Actual creative profiles on disk** (`~/.hermes/profiles/`, verified Jul 8): creative-director, content-stylist, reviewer, preflight, web-developer, graphics-designer, social-media-manager, account-manager, **copywriter, researcher** (both exist — earlier doc wrongly called them "undocumented"), web-designer, meta-researcher.

| Profile | Model | Role | When |
|---------|-------|------|------|
| **creative-director** | **Claude Sonnet 4.6** (via `creative_judgment`) | Orchestrator — owns pipeline, gate decisions | Every Standard+ engagement |
| **reviewer** | **Claude Sonnet 4.6** (via `creative_judgment`) | 5-axis quality review | Stage 4 |
| **content-stylist** | **Claude Sonnet 4.6** (via `creative_judgment`) | Brand voice, tone, format alignment | After copy drafted |
| **copywriter** | Claude Sonnet 4.6 (via `reasoning_copy`) | Copy, headlines, scripts, CTAs | Stage 2 |
| **researcher** | DeepSeek V4 Flash (via `fast_bulk`) | Market research, fact-checking | Stage -1/0 |
| **preflight** | Gemini vision (via `vision_review`) | Final visual QA | Pre-delivery |
| **graphics-designer** | DeepSeek V4 Flash | Design systems, color, type | Foundation work |
| **web-developer** | DeepSeek V4 Flash (+ Claude.ai handoff) | Frontend/UI builds | HTML/design builds |
| **social-media-manager** | DeepSeek V4 Flash | Scheduling, platform formatting | Stage 5-6 |
| **account-manager** | DeepSeek V4 Flash | Client relationship, feedback, history | Stage 0 + Stage 6 |

**Judgment-seat upgrade (resolves old items #3, #7):** the three subjective-judgment seats — creative-director (orchestration), reviewer (quality), content-stylist (voice) — now route to **Claude Sonnet 4.6 via Anthropic API** (`creative_judgment` role). This is a **scoped exception** to the "no Anthropic API" hard rule, authorized Jul 8 2026 for low-volume creative-judgment only (not crons, not web builds). Rationale: autonomous-first means quality must come from reasoning depth at these seats, since there is no human taste pass.

**Note:** in practice the operator often IS the creative-director via `/goal` — the pipeline is scaffolding for when the agent drives autonomously.

---

## 4. Skills Breakdown

| Skill | Path | Version | Purpose |
|-------|------|---------|---------|
| `creative-agency` | `creative/creative-agency` | **3.0.0** | Master orchestrator — autonomous-first pipeline + lifecycle |
| `brand-dna` | `creative/brand-dna` | 1.0.0 | Brand system of record (canonical) |
| `critic-handbook` | `creative/critic-handbook` | 2.1.0 | 5-dimension PASS/FAIL/WARN review |
| `creative-ideation` | `creative-ideation` | 2.1.0 | Named ideation methods |
| `claude-design` | `creative/claude-design` | 1.1.0 | HTML artifacts |
| `image-critique` | `creative/image-critique` | 1.0.0 | Multi-pass image QA |
| `reflexion-loop` | `ai-ml/reflexion-loop` | — | Generator→Critic→Adjudicator (Stage 4 primary) |
| `humanizer` | Various | 1.0.0 | AI text → natural voice |
| `flux-prompt-guide` | Creative | 1.0.0 | FLUX prompt templates + safety |
| `html-comparison-report` | Various | 1.0.0 | Dark comparison reports |

**Reference libraries (not standalone skills):** Visual Design Catalog (`~/wiki/creative/visual-design-catalog/INDEX.md`, 13 styles), Videography Reference (`~/wiki/references/videography/INDEX.md`, 166 videos), Universal Reference Library, Social Visual Production + LinkedIn Post Copy guides (in `creative-agency/references/`).

---

## 5. Workflows

### 5.1 Quick Social Post (Express Tier) — THE DEFAULT

```
1. "make a post about X" → Express tier
2. Pre-Production Research Gate (§7.4)
3. Generate hero via image_generate (FLUX) — ~$0.008–$0.06
4. QA on vision_review (Gemini), target 8.5+/10
5. Write copy (140-200 words LinkedIn, visual first) — reasoning_copy (Sonnet 4.6)
6. Deliver visual + copy
```
Total ~2-3 min. **Cost note:** image ~$0.01–$0.06 + copy on Sonnet ~$0.03–$0.05. Earlier "~$0.005 total" was generation-only and understated — the copy/reasoning token cost is real and now labelled (resolves old item #9).

### 5.2 Bigger Design Task (Standard+ Tier) — autonomous-first

```
1. Concept (Stage 2): FLUX beautiful concept + copy → strategy gate approval
2. Production (Stage 3): DEFAULT = final FLUX render, delivered as-is
   OPTIONAL (only if operator finishes craft in Figma):
     - setupDesignTokens from brand DNA
     - create frames → figma.loadImage() the FLUX hero into fills
     - hand off; operator polishes spacing/hierarchy/taste
3. Stage 4 reflexion loop (Sonnet judge) iterates until ≥8.5 or 3-iter cap
```
The Figma branch is now optional and only taken on explicit operator commitment.

### 5.3 Carousel Production

| Path | Tool | Quality | When |
|------|------|---------|------|
| **Express/Quick** | FLUX × N slides | ~7.5/10 per slide* | Default, content not needing brand system |
| **Standard+ (optional Figma)** | Figma scaffold + `loadImage` FLUX fills | 9/10 with human polish, ~7/10 autonomous | Only if operator finishes craft |

\* per-slide drops from single-image 9.5/10 due to multi-image style-consistency drift, not model quality.

**6-slide template:** Cover → Problem → Insight → Build → Result → CTA.

### 5.4 FLUX → Figma Hybrid (NOW WORKING — old item #1 solved)

```
image_generate → FLUX 9/10 hero (PNG URL)
    ↓
figma.loadImage(url, { parentId, width, height, scaleMode:"FILL" })  ← PROVEN
    ↓
FLUX pixels render inside token-bound Figma frame — zero manual step
    ↓
screenshot + vision-verify (API "OK" ≠ rendered)
    ↓
[optional] operator refines craft layer in Figma
```

---

## 6. The Figma MCP Assessment

**Autonomous-first reframe (Jul 8, 2026).** The old thesis — "AI does structure, human polishes taste in Figma" — is retired for this operator, who does not have the Figma craft skills. The new default: **the agent delivers finished work autonomously via FLUX + reflexion + Sonnet judgment.**

Figma MCP remains genuinely good at three things and is used *optionally* for them:
- ✅ Embedding FLUX images via `loadImage` (the unlock — beautiful + editable).
- ✅ Token/component structure and global rebrand.
- ✅ Reading a human-made design and fixing token/alignment/brand hygiene.

Figma MCP is still NOT good at: generating layouts from scratch (programmer art, ~4/10), aesthetic judgment, client-ready visuals without human polish.

**Decision tree:**
```
Quick social post        → FLUX, deliver. No Figma.
Bigger task, no operator  → FLUX + reflexion loop until ≥8.5. Deliver. No Figma.
craft time
Bigger task, operator will → FLUX concept → loadImage into Figma scaffold → hand off.
finish in Figma
Maintain a human design    → figma_read → fix tokens/alignment → operator keeps.
system
```

---

## 7. Quality & Review Systems

### 7.1 Reflexion Loop (Primary — Stage 4)

Generator→Critic→Adjudicator. Under autonomous-first this replaces the human taste pass, so Critic+Adjudicator run on `creative_judgment` (Sonnet 4.6). **Quantified stop conditions (resolves old item #12):**
- Ship at **≥ 8.5/10**.
- **Hard cap 3 iterations.**
- Stop if score gain between iterations **< 0.5** (diminishing returns).
- **< 6.0 after 3 iterations** → reconceptualize from scratch, don't keep polishing.

### 7.2 Critic Handbook (Fallback — Express)
5-dimension PASS/FAIL/WARN: Craft, Coherence, Brand Alignment, Emotional Resonance, Creative Ambition.

### 7.3 Image Critique (Visual)
Multi-pass Technical → Color → Composition → Intent, scored 1-10, via `vision_review` (Gemini).

### 7.4 Pre-Production Research Gate
Before any final visual: platform ref → Visual Design Catalog style pick → (video) Videography Catalog → 3-5 live examples → extract pattern → brand DNA filter → generate.

### 7.5 Visual Clarity Test
"Can someone who hasn't read the post understand the visual in 0.5s?" If not → too abstract → reconceptualize.

### 7.6 Video Quality Gate (NEW — resolves old item #10)
Motion Clarity Test (muted, 3s) → first+last frame `vision_review` → duration/platform fit → brand check → SHIP/FIX/REVISE/BLOCK.

### 7.7 Provider-down + Escalation triggers (resolves old item #12)
- FAL down = 2 consecutive errors/timeouts → Replicate fallback.
- Web-build model escalation: DeepSeek Flash → Claude.ai handoff (never direct Anthropic).

---

## 8. Visual Design System

### 8.1 Brand DNA Constants (Invariant)
- Background dark-first `#0A0A0A`; off-white `#F5F1E8` light variant.
- Summer palette: Powder Blue `#B4D4EE`, Lavender `#D6C6E8`, Mint `#98D8C8`, Navy `#1B2A4A`.
- Coral pop `#FF6B6B` — max 1 instance per carousel.
- Typography: Inter (700 headings, 400 body, 600 accent caps).
- Clean grids, generous breathing room, high contrast, no ornament.

### 8.2 13 Visual Styles
Editorial Minimal, Swiss/International, Neo-Brutalism, Glassmorphism, Data Infographic, Bold Typographic, Retro/Vintage Tech, Dark Editorial, Split/Diptych, Mono-Artistic, Aurora/Liquid*, Cyberpunk/Synthwave*, Bauhaus/Constructivist*. (*experimental — 20% cadence.) Full details: `~/wiki/creative/visual-design-catalog/`.

**Enforcement decision (resolves old item #13):** the "max 1 coral" and "20% experimental cadence" rules are **self-policed guidelines**, not machine-checked. A usage log was judged not worth building for current volume — the Cross-Visual Consistency check (SKILL.md pitfall 24) catches drift at delivery. Revisit if output volume scales.

---

## 9. Cost & Routing

### 9.1 Routing JSON — `~/.hermes/config/routing.json` (current)

```json
{
  "roles": {
    "reasoning_copy":    { "provider": "anthropic", "model": "claude-sonnet-4-6", "fallback": {"provider":"deepseek","model":"deepseek-v4-pro"} },
    "creative_judgment": { "provider": "anthropic", "model": "claude-sonnet-4-6", "fallback": {"provider":"deepseek","model":"deepseek-v4-pro"} },
    "fast_bulk":         { "provider": "deepseek",  "model": "deepseek-v4-flash", "fallback": {"provider":"deepseek","model":"deepseek-v4-pro"} },
    "image_draft":       { "tool": "flux-schnell",        "fallback": "flux-2-klein-4b" },
    "image_hero":        { "tool": "flux-1.1-pro-ultra",  "fallback": "flux-2-max" },
    "video":             { "tool": "ai-video-generation", "fallback": "html_composite" },
    "vision_review":     { "provider": "nous", "model": "google/gemini-3.5-flash", "fallback": {"provider":"google","model":"gemini-3.5-flash"} },
    "brand_design":      { "tool": "figma-mcp",     "fallback": "flux-2-max" },
    "web_build":         { "tool": "claude-design", "fallback": "hand_html" }
  }
}
```

**Roles ↔ profiles map (resolves old items #11):**
| Role | Model/Tool | Profiles / callers |
|------|-----------|--------------------|
| `creative_judgment` | Sonnet 4.6 (Anthropic) | creative-director, reviewer, content-stylist |
| `reasoning_copy` | Sonnet 4.6 (Anthropic) | copywriter, long-form copy |
| `fast_bulk` | DeepSeek Flash | researcher, diagrams, reports, market research (**active — not orphaned**) |
| `vision_review` | Gemini (Nous→Google API) | preflight, image-critique visual QA |
| `image_draft`/`image_hero` | FLUX | all image generation |
| `brand_design` | Figma MCP | optional Figma scaffold |
| `web_build` | claude-design | web-developer |

**Fallback variants (resolves old item #14):** `flux-2-klein-4b` (~$0.012, §2.1) and `flux-2-max` are FAL FLUX.2 family fallbacks; `flux-2-max` ≈ FLUX.2 Pro tier (~$0.073). Documented here so a fired fallback has a cost reference.

### 9.2 Cost Per Output (point-in-time, Jul 8 2026)

| Asset | Tool | Cost |
|-------|------|------|
| LinkedIn hero visual | FLUX Klein/Dev | ~$0.008–$0.012 |
| Premium hero | Flux 1.1 Pro Ultra | ~$0.060 |
| Instagram carousel (6) | FLUX × 6 | ~$0.05–$0.07 |
| Copy edit + polish | reasoning_copy (Sonnet) | ~$0.03–$0.05 |
| Reflexion review (per asset) | creative_judgment (Sonnet) | ~$0.05–$0.15 |
| HTML landing page | claude-design (via Claude.ai handoff) | $0 API (subscription) |
| Video short | ai-video-generation | ~$0.10–$0.50 |

### 9.3 Image Gen Provider Stack
Primary: FAL (FLUX 2 Klein 9B) via `image_generate`. Fallback: Replicate (schnell→dev) on 2 consecutive FAL failures. Future: Nous Portal / Gemini 3 Pro Image (configured, not preferred for quality).

---

## 10. File Map

| File | Purpose |
|------|---------|
| `~/.hermes/config/routing.json` | Role → model/tool mapping |
| `~/.hermes/config.yaml` | MCP enable, image_gen provider |
| `~/.hermes/skills/creative/creative-agency/SKILL.md` | Master orchestrator (v3.0.0) |
| `.../references/pipeline-routing.md` | Format → role map (v2.1) |
| `.../references/engagement-lifecycle.md` | Client-service layer |
| `.../references/social-visual-production.md` | Direct image_generate workflow |
| `.../references/linkedin-post-copy.md` | LinkedIn constraints |
| `.../scripts/state_manager.py` | Project state |
| `~/agency_workspace/account/0xsteamboat.md` | Account doc |
| `~/agency_workspace/projects/<id>/state.json` | Per-project state |
| `~/.hermes/carousels-templates/0xsteamboat.json` | Carousel brand kit (corrected path) |
| `~/wiki/creative/visual-design-catalog/INDEX.md` | 13 styles |
| `~/wiki/references/videography/INDEX.md` | 166 launch videos |
| `~/wiki/creative/creative-agency-ecosystem.md` | This file |

### Topic Map (example — replace with your own chat/thread IDs)
| Topic | Thread ID | For |
|-------|-----------|-----|
| **Creative** | `<YOUR_GROUP_ID>:<thread>` | Full creative production |
| **Ideas Scoping** | `<YOUR_GROUP_ID>:<thread>` | Raw idea capture (L1) |
| **Interior Designer** | `<YOUR_GROUP_ID>:<thread>` | Home design (separate persona) |

---

## 11. Open Items & Next Experiments

Resolved items graduate out with a changelog note. Remaining open:

| # | Item | Status | Next Step |
|---|------|--------|-----------|
| A | **Monitor Anthropic API spend** on creative_judgment seats | 🟡 watch | Track cost over first 2 weeks; if it spikes, evaluate DeepSeek V4 Pro for reviewer/content-stylist and keep Sonnet only for creative-director |
| B | **Batch Figma builds** chunk to ≤25-30 elements/call | ✅ known | Use `figma.batch()` (≤50 ops) or chunk sequentially for large scaffolds |
| C | **Plugin version drift** | 🟡 watch | On any Figma UI MCP Bridge bump, re-run §2.4 limitation tests (loadImage, batch cap) |
| D | **Video gate real-world tuning** | 🟡 new | Validate the Motion Clarity Test on the first few real videos; adjust thresholds |
| E | **Carousel brand-kit vs brand-dna sync** | 🟢 low | carousels-mcp deprecated; brand-dna is canonical. Archive the kit if carousels-mcp is removed |

**Resolved in v1.3:** #1 (FLUX→Figma `loadImage` proven), #2 (pricing verified, split retained), #3+#7 (judgment seats → Sonnet 4.6), #4 (vision_analyze is a tool not a stale role — no rename), #5 (carousel path corrected), #6 (roster reconciled — researcher/copywriter exist), #9 (cost figures labelled + corrected), #10 (video gate added), #11 (roles↔profiles map + fast_bulk confirmed active), #12 (thresholds quantified), #13 (style rules = self-policed, documented), #14 (fallback variants documented), #15 (Project/Retainer = Standard+ per deliverable).

---

## Changelog

| Date | Change |
|------|--------|
| 2026-07-08 | **v1.0** — Created from Figma MCP integration test session. |
| 2026-07-08 | **v1.1** — Consistency pass; pricing anomaly flagged; naming disambiguation; §11 tracker added. |
| 2026-07-08 | **v1.2** — Deep structural review; 15 open items flagged. |
| 2026-07-08 | **v1.3** — **Autonomous-first pivot + full truth-up.** Thesis flipped to autonomous end-to-end (FLUX default, Figma optional). Routing rewired: vision→Gemini, judgment seats→Sonnet 4.6 (`creative_judgment`, scoped Anthropic exception). FAL pricing verified & corrected (Klein 4B $0.012 / Dev $0.0084 / Pro Ultra $0.060 — old $0.002 was wrong). **FLUX→Figma `loadImage` unlock PROVEN & screenshot-verified.** Carousel path fixed. Profile roster reconciled. Video quality gate + quantified reflexion thresholds added. All 15 prior open items resolved or reclassified. |

---

*End of Creative Agency Ecosystem Reference — v1.3*
