# Diagram / Data Visual Generation (PIL Pattern)

For informative, educational, or data-driven deliverables — stat cards, before/after
comparisons, decision trees, architecture diagrams — choose between two approaches:

## When to use PIL vs. a generative model

| Situation | Use | Why |
|---|---|---|
| Text-heavy diagram with exact labels, data precision required | PIL/matplotlib | Pixel-perfect text placement guaranteed |
| Pure design visual (stacked stat cards, decision trees, before/after panels) where typography IS the design | Gemini 3 Pro Image via `image_generate` | Modern multimodal models render clean glassmorphism/editorial layouts with good typography — and the result reads as premium design, not a wireframe |
| Architecture / system diagrams with box-and-arrow structure | PIL/matplotlib | Exact geometry, no hallucinated connections |
| Single-image hook, finding-stat visual, or design-forward slide | Generative | Faster iteration, more visually compelling |

**Key insight from live testing (Jul 2, 2026):** A user rejected a PIL-drawn 4-slide LinkedIn
carousel as "horrible... as bad as before, no improvement whatsoever." The same 4 slides
regenerated via Gemini 3 Pro Image (`image_gen.provider: nous`) with glassmorphism/frosted-glass
prompts scored 9-9.5/10 on vision review, and the reviewer couldn't distinguish them from
Figma output. The gap between PIL flat-box graphics and generative editorial design is real
and material.

For PIL work: the patterns below give you pixel-perfect control when data precision matters.
For generative work: route through `image_generate` with `provider: nous` and model
`google/gemini-3-pro-image` — describe the desired UI aesthetic (glassmorphism cards,
frosted borders, dark background, soft glow, editorial typography) directly in the prompt.

## Environment gotcha: `python3` may not be system Python

On a Mac with multiple project venvs on PATH (e.g. an MCP server's own `.venv`),
the bare `python3` command can resolve to an interpreter with no `pip` and no `PIL`
installed — often silently, since the venv still runs valid Python, it just lacks
the libraries. Symptom: `ModuleNotFoundError: No module named 'PIL'` even right after
you believe you installed it (because `pip install Pillow` went into a *different*
interpreter than the one running the script).

**Fix:** before running any generation script, verify:
```bash
python3 -c "import PIL; print('has PIL')"
```
If that fails, check for system Python directly and use it explicitly:
```bash
/usr/bin/python3 -c "import PIL; print('has PIL')"   # macOS system Python usually has PIL preinstalled
/usr/bin/python3 your_script.py
```
Don't loop retrying `pip install` against the wrong interpreter — check `sys.executable`
or just try `/usr/bin/python3` directly once the first import fails.

## Working canvas pattern (near-black bg, single accent, Summer-palette diagram coding)

```python
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1200
NEAR_BLACK = (10, 10, 10)
OFF_WHITE = (245, 245, 240)
WHITE = (255, 255, 255)
CORAL = (255, 107, 107)      # brand accent — use ONCE per asset/set, max
POWDER_BLUE = (168, 197, 218)
LAVENDER = (200, 182, 222)
MINT = (170, 224, 194)
GRAY = (120, 120, 118)
DARK_GRAY = (40, 40, 38)

FONT_DIR = "/System/Library/Fonts/Supplemental/"
FALLBACK = "/System/Library/Fonts/Helvetica.ttc"

def font(size, bold=False):
    candidates = [
        os.path.join(FONT_DIR, "Arial Bold.ttf" if bold else "Arial.ttf"),
        FALLBACK,
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for c in candidates:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                continue
    return ImageFont.load_default()

def wrap_text(draw, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textbbox((0, 0), test, font=fnt)[2] <= max_width:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines
```

## Rules that keep the set on-brand

- **Coral accent used once across the whole set**, not once per slide — pick the single
  highest-impact visual (usually "the finding" / the surprising stat) to carry it.
- Summer palette (powder blue / lavender / mint / navy-adjacent gold) for diagram
  color-coding across categories — gives visual distinction without breaking the
  near-black + single-accent rule.
- 1200×1200 or 1080×1080 square is the safe default for LinkedIn/IG; JPEG q92.
- Always verify with `vision_analyze` before delivering — check for text overflow,
  overlapping elements, and that the accent color rule actually held across the set.
  Don't assume the script rendered correctly just because it exited 0.
