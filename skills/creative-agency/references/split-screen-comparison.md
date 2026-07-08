# Split-Screen Before/After Comparison — LinkedIn Hero Visual

> **Added:** Jul 8, 2026
> **Source:** Figma MCP post session — comparison image with "WITHOUT FIGMA" vs "WITH FIGMA" split
> **Status:** Verified technique, documented for reuse

## When to Use

- The post makes a case for one approach over another (tool A vs tool B, old way vs new way, before vs after)
- You need the hero visual to tell the full argument at a glance (scroll-stopping without the caption)
- The contrast is conceptual, not photographic — you're comparing workflows, not physical objects

## Composition Rules

| Element | Left side (problem/before) | Right side (solution/after) |
|---------|---------------------------|---------------------------|
| Color temp | Cold — blue, teal, dark | Warm — amber, gold, orange |
| Mood | Sterile, isolated, stuck | Creative, connected, alive |
| Screen content | Flat, single output (e.g. "EXPORT PNG" button) | Rich workspace with panels, tokens, components |
| Symbol/icon | Broken chain, lock, barrier | "LIVING FILE" badge, glowing nodes, particle streams |
| Lighting | Dim, shadowed | Bright, cinematic glow |
| Divider | Thin glowing line (magenta/purple) between halves | Same line — the transition zone |

## Prompt Structure for `image_generate`

```text
Split-screen editorial photograph, cinematic lighting, dark premium aesthetic.

LEFT HALF: "[PROBLEM CONCEPT]"
— Describe the scene: cold blue lighting, flat/monochrome screen, a single dead-end output.
— Include a conceptual icon (broken chain, wall, barrier).
— Key label visible on screen: e.g. "EXPORT PNG"

RIGHT HALF: "[SOLUTION CONCEPT]"
— Describe the scene: warm amber/gold lighting, vibrant screen with multi-panel workspace.
— Include a glowing success indicator (badge, checkmark, "LIVING FILE").
— Floating geometric shapes and particle streams suggesting connectivity and life.

The transition between halves is a soft vertical gradient of purple/magenta light.
Shot on 85mm f/1.8, cinematic color grading, dark teal shadows contrasting with warm gold highlights.
Rich contrast. No readable text on screens except clear labels.
Ultra realistic, hyper detailed, editorial quality.
```

## Known Quality Trade-off

The AI model will render screen UI content as **garbled/simulated text** — labels like "Tokens", "Components", "Variables" will be illegible at close inspection. This is a limitation of single-pass image generation.

| Audience | Verdict | Action |
|----------|---------|--------|
| Scrolling LinkedIn feed | **Acceptable** — reads as greeked placeholder UI at natural viewing distance | Use as-is |
| Design professionals inspecting closely | **Mild detraction** — some may notice garbled text | Consider Flux+PIL hybrid overlay for crisp labels |
| Client-facing deliverable with zoom scrutiny | **Not acceptable** | Upgrade to Flux+PIL hybrid (see `references/social-visual-production.md` §Flux+PIL Hybrid Workflow) |

## When NOT to Use This Technique

- When the comparison is sequential (step 1 → step 2 → step 3) — use a numbered carousel instead
- When the "before" is an actual screenshot/photo reference — use a two-image carousel
- When the contrast is subtle/subjective — this only works for stark, easily-grasped dichotomies
