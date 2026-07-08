# Logo Creation Workflow — Brand Visual Identity

## When to Use
- Client needs a logo for a new brand or publication
- Substack, website, or social channel needs a brand mark
- Client wants visual identity exploration before committing to a direction

## Overview
A 3-phase process: Interview → Generate → Iterate. Low-cost proofs first, premium refinement only after direction is locked.

**Never skip the interview.** A logo generated without understanding the client's symbol preference, detail level, warmth, and reference vibes is a logo that will need 4+ rounds of rework.

---

## Phase 1: Logo Interview — 4 Questions

Ask all four before generating anything:

### Q1 — Symbol Direction
```
• Literal — a recognisable object (e.g. steamboat bowl, steaming cup)
• Abstract — geometric mark that *feels* like the concept without depicting it
• Letterform — stylised initial (A, H, S) woven into the mark
```

### Q2 — Detail Level
```
• Tiny (256×256 avatar, readable as favicon)
• Detailed (meant to be seen at medium-large scale)
• Both — simplified icon + full text lockup as a pair
```

Most Substack/publication logos need "Both" — the mark for avatars, the lockup for headers.

### Q3 — Warmth Scale (1–10)
```
1 = Cold, tech, corporate, minimal
5 = Neutral, modern, approachable
10 = Warm, food, hand-drawn, cozy
```

### Q4 — Vibe References
```
Any logos, brands, or design styles the client loves the *feel* of.
Not competitive references — vibe references.
E.g. "Nike — iconic, recognizable, in motion, powerful"
```

---

## Phase 2: Concept Generation

### Step 1 — Generate 3 Distinct Concepts
Use `image_generate` with square aspect ratio. Each prompt must be self-contained with:
- Background colour (usually near-black `#0A0A0A` for this client)
- Exact shape description
- Colour palette (hex values)
- Warmth level
- "No text" for cleanliness

Concept distinctions should be structural, not tonal (see creative-agency §Operating Axioms: "Structure diversity, not tone diversity").

**Three default directions to explore:**
1. **Single swoop / ring + accent** — A continuous curved form with a distinct accent element (flame, steam, notch). Most iconic at small sizes. Best for "Nike energy" briefs.
2. **Layered crescents** — 3-4 overlapping sweeping shapes in rotation. Paper-cut depth. Best for architectural/communal concepts.
3. **Helix/ribbon** — A vertical winding form that loops upward. Biological + technical. Best for growth/evolution themes.

### Step 2 — Present + Get Direction
Send all three to the client (via MEDIA:). Ask which direction pulls them — not for detailed feedback, just a gut pick.

### Step 3 — Colour Variations
Once the shape direction is chosen, generate 4 colour variations of the same shape:

| Variation | Type | Best For |
|-----------|------|----------|
| **Original brand palette** | As-designed | Brand consistency |
| **Warm fire palette** | Coral/amber/cream | Food, warmth, energy concepts |
| **Electric/bold** | Cyan/violet/hot pink | Tech, cyberpunk, attention |
| **Monochromatic** | Single-hue gradient | Premium, calm, minimalist |
| **Night/luxury** | Indigo/violet/rose gold | Premium, mysterious, high-end |

Present all variations in a single message with a direction table.

### Step 4 — Refine
Once palette is chosen, iterate on the lockup version (mark + publication name in brand typography). Use Figma MCP for the lockup if precision matters — image_generate cannot place text accurately.

---

## Palette Philosophy for This Client (0xsteamboat)

Brand palette: near-black `#0A0A0A`, powder blue `#A8D8EA`, mint `#95D5B2`, lavender `#C8B8E8`

The gradient palette is unique enough to be recognisable. When exploring variations:
- **Warm variants** work for food/hotpot themes but may dilute brand recognition
- **Electric variants** pop on social feeds but feel less premium
- **Monochromatic variants** are safest but least distinctive
- **Night/luxury variants** pair well with the dark theme brand aesthetic

---

## Common Pitfalls

1. **Skipping the interview.** A logo concept without Q1-Q4 answers is guaranteed to miss.
2. **Generating text-based logos with image gen.** image_generate cannot place text accurately. Use Figma MCP or PIL overlay for text lockups.
3. **Refining before direction is locked.** Do not iterate on a concept that hasn't been selected yet. Generate alternatives, let the client pick, THEN refine.
4. **One-and-done colour.** Always offer colour variations after the shape is approved — most clients will want to see options.
5. **Forgetting the 256×256 constraint.** A logo that works at 2000×2000 may be illegible at avatar size. Keep forms simple.
