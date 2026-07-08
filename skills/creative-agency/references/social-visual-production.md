# Social Visual Production — Direct image_generate Workflow

> **Added:** 3 Jul 2026
> **Source:** Live production session — LinkedIn single-image + Instagram carousel (INDEX.md topic)
> **Status:** Battle-tested, repeatable

## When to Use

When the brief calls for:
- A **single LinkedIn visual** (hero image, infographic, comparison) to accompany a text post
- An **Instagram carousel** (6-8 slides) with standalone visual + text per slide
- Any social visual that needs editorial-quality output **without** installing/configuring MCP carousel servers

This is the **fast path** — no MCP setup, no Paper Desktop, no external dependencies. Just `image_generate` + `vision_analyze` for QA.

Contrast with `references/instagram-content-pipelines.md` (MCP-based pipelines) — use that when you need: templated SVG output, human-editable canvas, or NotebookLM video. Use this reference when you need fast, high-quality direct generation.

For **style selection** before generating, load the Visual Design Catalog at `~/wiki/creative/visual-design-catalog/INDEX.md` — it has 10 distinct styles with characteristics and prompt templates. Never default to the same style twice in a row.

## Production Order

**Visual-first, always.** Generate the visual(s) before writing copy. The visual is the scroll-stopper; copy supports it, not the other way around.

```
1. Research platform patterns  (Stage 3 pre-production gate)
2. Generate hero visual        (image_generate)
3. QA with vision_analyze      (fix issues before writing copy)
4. Write copy to match visual
5. Generate carousel slides    (parallel batch if independent)
6. QA each slide               (vision_analyze for spelling, layout, readability)
7. Regenerate any flawed slide
8. Deliver visual + copy together
```

## LinkedIn Single Visual

### Format
- **Aspect ratio:** 16:9 landscape (`aspect_ratio='landscape'`)
- **Style:** Editorial, premium, dark mode preferred (matching brand: near-black `#0A0A0A`)
- **Content:** Before/after comparison, system diagram, or data visualization
  - For split-screen before/after comparisons (tool A vs tool B, old way vs new way), see `references/split-screen-comparison.md` — covers composition rules, prompt template, and quality trade-offs for this specific format.
- **Text on image:** Minimize — the post copy carries the story. Only include:
  - Headers/context labels (e.g., "BEFORE" / "AFTER")
  - A single strong hook line at the bottom
  - Metrics that are self-explanatory

### Prompt structure
Include in every prompt:
1. **Background color** — near-black (#0A0A0A) unless brand DNA specifies otherwise
2. **Layout** — split-screen for before/after, or centered single focal point
3. **Text** — exactly what text to render, where, in what color
4. **Style reference** — "editorial, premium, clean sans-serif, Bloomberg/Stripe Press aesthetic"
5. **Format** — explicitly state "16:9 landscape"

### Verification
Always run `vision_analyze` on the output and check:
- Is all requested text present and correctly spelled?
- Is the layout clear and readable at mobile scale?
- Are brand colors (if specified) rendered correctly?
- Does the bottom hook / headline appear fully (not cut off)?
- Rate quality: target 9+/10. Regenerate if below 8.

## Instagram Carousel

### Format
- **Aspect ratio:** 4:5 portrait (`aspect_ratio='portrait'`) — standard Instagram feed carousel size
- **Slide count:** 6 slides is the sweet spot (enough for a story arc, not so many users drop off)
- **Style:** Consistent dark background across all slides, same font family, same accent colors

### Slide Architecture (6-slide template)

| # | Role | Label | Content |
|---|------|-------|---------|
| 1 | **Cover** | (none) | Eye-catching hook + subtitle. Minimal text, strong central icon/metaphor |
| 2 | **Problem** | THE PROBLEM | What was broken, quantified pain |
| 3 | **Insight** | THE INSIGHT | The realization that changed approach |
| 4 | **Build** | THE BUILD | What was built (simple diagram or checklist) |
| 5 | **Result** | THE RESULT | Before/after metrics, numbers, concrete wins |
| 6 | **CTA** | (none) | Takeaway + engagement question |

The labels (THE PROBLEM, THE INSIGHT, etc.) are small gray text in the top-left corner — chapter markers that guide the viewer through the narrative.

### Alternative architectures
- **Framework carousel** (7-8 slides): Cover → Step 1 → Step 2 → Step 3 → Step 4 → Result → CTA
- **Listicle carousel** (5-7 slides): Cover → Point 1 → Point 2 → Point 3 → Point 4 → CTA
- **Case study carousel** (6-8 slides): Cover → Before → Discovery → Build → After → Learnings → CTA

### Parallel generation
Carousel slides are independent — generate them in **parallel** (all `image_generate` calls in one turn) to minimize round-trips. Each prompt must be self-contained with full layout instructions.

### Verification loop
After all slides are generated:
1. `vision_analyze` each slide for: text readability, spelling, layout, visual quality
2. Note any issues (typos, cut-off text, color problems)
3. Regenerate ONLY the flawed slides (parallel batch again)
4. Re-verify the fixed slides
5. Confirm all slides are clean before delivery

### Common issues and fixes

| Issue | Fix |
|-------|-----|
| Spelling error in generated text | Regenerate with "IMPORTANT: spell X correctly" in prompt |
| Text cut off at edges | Add "generous margins, no text within 10% of any edge" to prompt |
| Layout doesn't match description | Be more specific about positioning ("top-left", "centered", "bottom third") |
| Colors off-brand | Include exact hex codes in prompt (#0A0A0A, #FF6B6B, #B4D4EE) |
| Slide feels empty | Add subtle background texture (diagonal lines, geometric pattern) |

## Instagram Caption

Written after slides are finalized. Structure:
1. **Hook** — first 1-2 lines (appears before "more")
2. **Summary** — 2-3 sentences covering the problem → solution → result
3. **Direction** — "Swipe through for the full breakdown 👉"
4. **Engagement question** — "What's the cheapest optimization you've ever made? Drop it in the comments 👇"

Keep under 200 words. Use relevant emojis (💸, 👉, 👇, 🔥) but don't overdo it.

## Fallback: Replicate Direct API

When the configured `image_gen` provider (Nous Portal, OpenRouter) is down or credit-depleted, use **direct Replicate API** as a fallback.

### Incremental Quality Approach

| Pass | Model | Cost | Quality | When |
|------|-------|------|---------|------|
| **Proof of concept** | `black-forest-labs/flux-schnell` | ~$0.003 × 1 img | Adequate for composition validation | Test the concept before committing to expensive render |
| **Final render** | `black-forest-labs/flux-dev` (Flux Pro) | ~$0.05 × 1 img | Premium — sharper, richer glow, better color | Client-facing delivery |

Validate on Schnell first, then generate the final on Dev/Pro. This caps expensive failures.

### Prompt Guidelines

Same as `image_generate` prompts with these additions:
- Exact hex codes for brand colors (`#0A0A0A`, `#B4D4EE`, `#98D8C8`)
- Explicit aspect ratio (`1:1`, `16:9`)
- Quality markers: "Apple-keynote quality", "premium editorial", "cinematic lighting"
- For dark backgrounds: "high contrast — lights should be clearly visible" to avoid 99% black images

### Quality Metrics Without Vision Model

When the active model lacks vision (DeepSeek Flash/Pro), use PIL pixel data as a quantitative proxy:

```python
from PIL import Image
img = Image.open("/path/to/output.png")
pixels = list(img.getdata())

lit = sum(1 for p in pixels if sum(p[:3]) > 30) / len(pixels)          # lit area %
colored = sum(1 for p in pixels if max(p[:3]) - min(p[:3]) > 30) / len(pixels)  # color pop %

brightest = sorted([(sum(p[:3])/3, p) for p in pixels], reverse=True)
top_1pct = brightest[:int(len(pixels)*0.01)]
avg_star_brightness = sum(b[0] for b in top_1pct) / len(top_1pct)      # how bright are highlights
```

**Pass/fail for dark editorial visuals:**
- Lit area < 5% → TOO DIM: regenerate with brighter, larger light sources
- Star brightness < 150/255 → lights don't pop: increase contrast instructions
- Color pop < 10% → accent invisible: add explicit hex codes to prompt

### Flux+PIL Hybrid Workflow (Text-Heavy UI Visuals)

For visuals that combine premium atmospheric backgrounds WITH crisp, readable text (framework lists, chat interfaces, data labels), use a **two-layer** approach:

| Layer | Tool | Job | Cost |
|-------|------|-----|------|
| **Background** | Flux Pro (`black-forest-labs/flux-dev`) | Atmospheric lighting, textures, depth, mood | ~$0.05 |
| **Foreground** | Python PIL | UI elements, card layouts, pixel-perfect text in brand fonts | Free |

**Why:** Flux is excellent at atmosphere but unreliable at rendering specific text (generates pseudo-text). PIL alone feels sterile. Together they produce premium editorial visuals with correct messaging.

**Step-by-step:**
1. **Generate base** via Flux Pro — prompt contains only background description (colors, lighting, gradient). No text, no UI, no semantically-meaningful objects.
2. **Load & scale** in PIL — resize to target resolution (e.g. 1200×1200 for LinkedIn square) with `Image.LANCZOS`.
3. **Draw UI** as semi-transparent overlays: create `Image.new('RGBA', img.size, (0,0,0,0))`, draw rounded rects with alpha~200, composite with `Image.alpha_composite()`.
4. **Render text** with `ImageDraw.text()` using system font (`/System/Library/Fonts/SFNS.ttf`). Measure with `draw.textlength()` before positioning.
5. **Final pass** — convert to RGB, save at JPEG quality=95.

**When to use:**
- **Figma MCP** → full brand-level design systems (carousels, banners, multi-page)
- **Direct Flux Pro** → photographic-quality hero shots, product visuals, abstract art
- **Flux+PIL hybrid** → UI-heavy visuals where text accuracy is critical (framework lists, interface mockups, comparison tables, status dashboards)

**Proven example:** This technique produced the sg-governance-thinking LinkedIn visual (7 frameworks with active/inactive states, chat interface, footer) in one pass after 3 Flux-only attempts failed to render clean text.

### API Reference

```python
import replicate, urllib.request
output = replicate.run(
    "black-forest-labs/flux-dev",  # or flux-schnell
    input={
        "prompt": "...",
        "aspect_ratio": "1:1",        # 1:1, 16:9, 4:5
        "num_outputs": 1,
        "output_format": "png",
        "num_inference_steps": 28,    # Dev only
        "guidance": 3.5               # Dev only
    }
)
url = str(output[0])
urllib.request.urlretrieve(url, "/path/to/save.png")
```

## Pitfalls

1. **Spelling errors in generated text.** Gemini 3 Pro Image sometimes mangles words in long prompts. Always vision_analyze before delivery and be prepared to regenerate. Variants like "optimization" vs "optmization" are the most common failure.
2. **Text cut off at edges.** The model renders within a safe zone, but complex text near edges sometimes gets clipped. Add explicit margin instructions to prompts.
3. **Don't batch multiple slides in one prompt.** Each slide needs its own `image_generate` call — trying to do "a 6-slide carousel with these texts" in one prompt produces unreliable output.
4. **Consistency across slides.** Each slide is independently generated, so colors, fonts, and visual style can drift. Use the same color hex codes in every prompt and flag slides that deviate for regeneration.
5. **Vision_analyze is your QA gate, not optional.** Never deliver a visual without verifying it first. A typo in a public post erodes credibility fast.
6. **Flux Schnell is proof-of-concept only.** The user has corrected for visual quality. Never deliver Schnell output as final — always upgrade to Dev/Pro for client-facing work.
7. **Dark minimal visuals need active light sources.** A "constellation on dark" concept risks being invisible (99% black). Quantify with PIL pixel analysis before sending. If lit area < 5%, regenerate with higher contrast instructions.
8. **Visual must connect concretely to post content.** Abstract metaphors requiring the caption to make sense will be rejected. Before generating, apply the Visual Clarity Test: would someone who hasnt read the post understand what this means in 0.5 seconds? If no, pick a more concrete concept (screenshot-style layout, system diagram, direct process representation). The user rejected an abstract constellation in favour of an agent interface showing the actual workflow.
