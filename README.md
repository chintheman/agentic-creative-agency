# Agentic Creative Agency

> A full, working blueprint for running a **creative agency as an autonomous agent system** — brief → concept → production → review → delivery — built on [Hermes Agent](https://hermes-agent.nousresearch.com).
>
> This is not a demo. It's the actual skills, profiles, routing, and quality gates that produce real creative work (social posts, carousels, brand systems, video, landing pages). Built in public by [@0xsteamboat](https://github.com/chintheman).

---

## The core idea: autonomous-first

Most "AI design" workflows stop at *generate an image, human finishes it*. This system inverts that.

**The agent delivers finished work end-to-end.** Quality doesn't come from a human taste pass — it comes from two things:

1. **Strong reasoning at the judgment seats** — the creative director, reviewer, and voice-check roles run on a frontier model, not a cheap one.
2. **A reflexion review loop** — Generator → Critic → Adjudicator, iterating against a scored rubric until the work clears the bar (≥ 8.5/10) or hits a hard iteration cap.

A human *can* step in (open the Figma file, polish the craft layer) — but the system never *depends* on it. Human-in-loop is an enhancement, never a requirement.

> **The honest part:** driving a design tool by code produces structurally-correct but visually-flat "programmer art" (~4/10). So we don't ask the agent to *design layouts from scratch*. We use **FLUX** for the beautiful pixels and **Figma** only as an optional, editable scaffold. See [`docs/ecosystem-reference.md`](docs/ecosystem-reference.md) §6.

---

## Architecture

```
ENGAGEMENT LIFECYCLE
  INTAKE → SCOPE → PRODUCTION → PRESENTATION → CLOSE
                    │
7-STAGE PIPELINE    ▼
  Stage 0  BRIEF        — brand DNA + account memory + brief-back
  Stage 1  PLAN         — skill/role assignment, scope statement
  Stage 2  CONCEPT      — visual draft + copy (parallel, visual-first)
  Stage 2.5 STRATEGY    — 🟡 BLOCKING human approval gate
  Stage 3  PRODUCTION   — FLUX render (default) · Figma optional
  Stage 4  REVIEW       — reflexion loop (frontier judge) + video gate
  Stage 5  PRESENTATION — deliver with framing
  Stage 6  CLOSE        — archive + account memory update
```

Every request is auto-classified into a **tier** (Express / Standard / Project / Retainer), which sets how many human gates apply and whether Figma is worth involving.

---

## The stack

| Layer | Tool | Role |
|------|------|------|
| **Premium images (default)** | FLUX (via FAL) | The beauty layer — hero visuals, social, concept art |
| **Editable scaffold (optional)** | Figma MCP | Token/component structure + FLUX image embedding |
| **Text-critical visuals** | FLUX + Python PIL hybrid | Atmospheric background + pixel-perfect text overlay |
| **Web / HTML** | claude-design | Landing pages, decks, prototypes |
| **Video** | ai-video-generation / hyperframes | Reels, cinematic, HTML composites |
| **Judgment (reasoning)** | Frontier model | Creative director, reviewer, voice check |
| **Review loop** | reflexion-loop skill | Generator→Critic→Adjudicator with quantified stop conditions |

### The FLUX → Figma unlock

The single capability that makes the optional Figma path actually useful: embedding a generated FLUX image straight into a Figma frame, programmatically, zero manual steps.

```js
// Proven mechanism (via figma-ui MCP bridge):
await figma.loadImage("<flux_png_url>", {
  parentId, x, y, width, height, cornerRadius, scaleMode: "FILL"
});
```

> ⚠️ `figma.create({ fill:{ type:"IMAGE", url } })` returns `"OK"` but renders **blank** — a silent false positive. `figma.createImageAsync()` isn't exposed (the plugin sandbox has no `fetch`). Use `loadImage`, and **always screenshot-verify** — an API "OK" is not proof the pixels rendered. Full notes: [`skills/creative-agency/references/figma-image-embedding.md`](skills/creative-agency/references/figma-image-embedding.md).

---

## Repo structure

```
agentic-creative-agency/
├── README.md                  ← you are here
├── docs/
│   └── ecosystem-reference.md ← complete reference: every tool, cost, gate, decision
├── config/
│   └── routing.json           ← role → model/tool map (swap models here, not in skills)
├── skills/                    ← the agent's procedural memory
│   ├── creative-agency/       ← master orchestrator (SKILL.md + references + state_manager.py)
│   ├── brand-dna/             ← brand system of record
│   ├── critic-handbook/       ← 5-dimension review methodology
│   ├── creative-review/       ← review orchestration
│   ├── image-critique/        ← multi-pass image QA
│   ├── design-lint/           ← web design QA (a11y, perf, Lighthouse)
│   └── reflexion-loop/        ← Generator→Critic→Adjudicator loop
└── profiles/                  ← the agents (SOUL.md + config.yaml)
    ├── creative-director/     ← orchestrator, owns the pipeline
    ├── reviewer/  content-stylist/  copywriter/  researcher/
    ├── preflight/  graphics-designer/  social-media-manager/
    ├── account-manager/  web-developer/
```

---

## How the model routing works

Capability is referenced by **role**, never by a hardcoded model name. `config/routing.json` maps roles → the current best model/tool:

```json
{
  "roles": {
    "creative_judgment": { "provider": "...", "model": "...", "fallback": {...} },
    "reasoning_copy":    { "provider": "...", "model": "...", "fallback": {...} },
    "fast_bulk":         { "provider": "...", "model": "...", "fallback": {...} },
    "image_draft":       { "tool": "...", "fallback": "..." },
    "image_hero":        { "tool": "...", "fallback": "..." },
    "vision_review":     { "provider": "...", "model": "...", "fallback": {...} },
    "brand_design":      { "tool": "figma-mcp", "fallback": "..." },
    "web_build":         { "tool": "claude-design", "fallback": "..." }
  }
}
```

When a better model ships, you update **one file** — every stage handler resolves through it. Swap in your own providers/models to run this on your own stack.

---

## Quality system

- **Reflexion loop (primary):** ship at ≥ 8.5/10 · hard cap 3 iterations · stop if gain < 0.5 between iterations · reconceptualize below 6.0.
- **Critic Handbook (fallback):** 5 dimensions — Craft, Coherence, Brand Alignment, Emotional Resonance, Creative Ambition.
- **Image Critique:** Technical → Color → Composition → Intent, scored per dimension.
- **Visual Clarity Test:** "Can someone who hasn't read the post understand the visual in 0.5s?"
- **Video gate:** Motion Clarity Test (muted, 3s) + first/last-frame check + duration/brand fit.

---

## Running it on your own Hermes

1. Drop `skills/` into your `~/.hermes/skills/`.
2. Drop `profiles/` into your `~/.hermes/profiles/`.
3. Put `routing.json` at `~/.hermes/config/routing.json` and set the model/tool values to your providers.
4. Wire a topic/channel to the `creative-director` profile.
5. Trigger with natural language ("design a launch post for X") or `/agency`.

Read [`docs/ecosystem-reference.md`](docs/ecosystem-reference.md) for the full picture — every tool, real cost figures, every gate, and the honest assessment of what works and what doesn't.

---

## Credits

Built with [Hermes Agent](https://hermes-agent.nousresearch.com) by Nous Research. Shared in public — if it works, publish it; if it broke, publish that too.

*No API keys, secrets, or credentials are included in this repo. All model access is configured through your own environment.*
