---
name: brand-dna
description: 0xsteamboat's locked brand identity system — positioning, audience, tone, visual language, and format rules. Load at the start of every Creative Agency session before any generation. All outputs must conform to these rules.
version: 1.3.0
changelog:
  "1.3.0": "Jun 18, 2026 — Added Profile Copy Guidelines section under Format-Specific Rules. Covers LinkedIn headline/About formulas, Twitter/X bio formula, display name rules, positioning rule ('already in AI' not 'transitioning'), don't-limit-potential rule, and common cross-platform rules. Moves profile copy from ad-hoc to governed brand asset."
  "1.1.0": "Jun 17, 2026 — Background images promoted to default on ALL carousel slides (per user direction). Near-black is now the fallback, not the default. Added background-rendering pipeline rule referencing hybrid SVG+Pillow compositing. Updated verification gate to check hybrid pipeline usage and pre-audit scripts."
  "1.0.0": "Jun 16, 2026 — Initial brand DNA skill. Summer palette anchor, near-black default, coral signature accent. 8 social format families defined. Auto-load on Creative Agency sessions."
tags: [creative, brand, design-system, social-media]
platforms: [macos]
privileges:
  required: [write_file, read_file, terminal]
required_environment_variables: []
---

# 🌿 Brand DNA — 0xsteamboat Creative Agency

## Core Identity

**Positioning:**
0xsteamboat's agentic design studio — building in public for the AI-native audience. Every output carries the same voice, the same visual discipline, the same first-principles thinking.

**Brand Voice:**
Not a separate brand under a parent. The same person expressed through an agent. Building-in-public, transparent, technically grounded.

**Audience (priority order):**
1. **Jobs** — AI practitioners and decision-makers in APAC/Singapore who hire agentic AI talent
2. **Collaborations** — Startup founders, engineering leaders, enterprise AI leads looking for partners
3. **Conversations** — The broader AI-native audience who engage, share, and amplify

Every design decision traces back to: *"Does this appeal to the people who can offer jobs?"*

## Tone of Voice (Locked Rules)

| Rule | Detail |
|------|--------|
| Register | Friendly, chill, conversational. Not corporate, not academic. |
| Openers | Soft — 🫠, "turns out", "you know the feeling?" |
| Punctuation | Casual. Sentence fragments OK. Em-dashes for flow. |
| Self-reference | First-person ("I", "we"). Never "one" or third-person. |
| Technical depth | Grounded but accessible. Assume AI-native reader, not researcher. |
| Call to action | Soft landings, not hard sells. "Worth thinking about." |
| Credits | Every piece signed `0xsteamboat · hermes:~$` |
| Prohibited | Corporate jargon, buzzword stacking, hype claims without evidence. |

## Visual Language System (Locked Rules)

### Background Architecture

**Every carousel slide uses an atmospheric background image (Flux-generated or sourced).** Near-black `#0A0A0A` is the FALLBACK, not the default — it only applies when no background image is provided for a slide.

**Rendering pipeline (hybrid SVG+Pillow compositing):**
1. Flux generates 3-4 shared atmospheric backgrounds (~$0.20/carousel)
2. SVG defines text + vector decorative layer (NO background rect)
3. `sips` renders SVG to transparent PNG (macOS Core Graphics text quality)
4. Pillow composites: background → 88% flat dark overlay → SVG text overlay

**DO NOT use Pillow-only text rendering for any slide that needs crisp text.** Pillow PIL text bypasses macOS Core Graphics (no subpixel AA). The hybrid pipeline above is the standard for all carousel production. See `carousel-templates` skill's `hybrid-carousel-generator.py` for the implementation.

**Use the `hybrid-carousel-generator.py` script for all carousel builds.** Define slides as JSON, supply background images, run once. The script auto-runs font-size and rhythm audits before compositing.

**Summer Palette (primary):**
| Role | Hex | Usage |
|------|-----|-------|
| Powder Blue | `#B8D3E0` | Cool accent, secondary backgrounds, data highlights |
| Lavender | `#A8A3C4` | Soft contrast, decorative elements, alternate accent |
| Off White | `#E3D9C9` | Light backgrounds, text on dark, cream paper feel |
| Mint Green | `#9DBEAC` | Data viz positive values, growth signals, nature accent |
| Navy | `#333B5C` | Deep anchor colour, text on light, heavy structural elements |

**Signature pop accent:** Coral `#FF6B6B`
- Use at most **ONCE per carousel/piece**
- One spotlight moment only — if coral is on the hook, it cannot appear on data boxes, CTAs, or the close
- Violation: coral on hook AND data boxes AND close in the same piece

**Alternate warm accents (when coral is the one spotlight):**
- Peach `#FFB8A0` · Rose `#E8A0B8` · Amber `#FFB347`

**Typography:**
- Primary: Clean sans-serif (Helvetica, Inter, system UI)
- Code/terminal: Monospace (SF Mono, JetBrains Mono)
- Headlines: 48-80px (capped at 6 words)
- Body text: 32px minimum (28px minimum for data box descriptions)
- Credit signature: 20-22px, `#999999` on light / `#777777` on dark

### Visual Rhythm
- Alternate dark and light backgrounds across slides
- Do NOT cluster 3+ consecutive same-tone slides
- Default format: 4:5 portrait (1080×1350) for Instagram/LinkedIn carousels
- 1:1 square (1080×1080) for static posts

### Background Decoration
- Architectural geometric elements only (thin arcs, line stacks, grid fragments, diagonal parallels)
- 8-10% opacity in accent colour
- ❌ No literal icons (targets, speech bubbles, stars, magnifying glasses)
- ❌ No coloured background boxes for text emphasis (banned per Jun 8, 2026 rule)

### Style Mix (for carousels)
- 25% 📓 Journal/Diary — cream/warm backgrounds, clean minimal, text-driven
- 25% 🔬 Lab Notes — dark charcoal, grids, data points, before/after
- 20% 🎨 Artistic/Visual — typography-heavy, poster-like, gradient backgrounds
- 10% 💻 Terminal/Code — green-on-black, punny commands, terminal boxes
- 10% ✍️ Raw/Casual — raw screenshots, sketchy notes, process-over-polish
- 10% 📊 Data Viz — number callouts, metric showcases, progress bars

Mix at least 3 different styles per carousel.

### Story Mood → Palette Mapping

| Mood | Primary Palette | Accent | Best Style |
|------|----------------|--------|------------|
| Debugging/failure | Dark charcoal, deep navy | Amber glow, coral | Lab Notes + Terminal |
| Win/breakthrough | Cream, warm white | Coral, peach | Journal + Artistic |
| Learning/discovery | Slate, off-white | Teal, mint | Lab Notes + Data Viz |
| Personal/reflection | Light cream, beige | Rose, blush | Journal + Casual |
| Data-heavy | Deep navy, dark teal | Cyan, amber | Data Viz + Lab Notes |

## Format-Specific Rules

### 📱 Social Carousels
- 4:5 portrait (1080×1350). 3-20+ slides.
- Minimum 3 style mixes per carousel.
- Never use down arrows (↓) — carousels swipe right.
- Credit signature on every slide.

### 🖼️ Static Images
- 1:1 square (1080×1080) default.
- Single strong visual + short text overlay or typography-only.
- CTA in caption, not on image.

### 🖌️ Profile Assets
- Twitter/X header: 1500×500. Safe zone: centre 1100×400.
- IG profile pic: 320×320 square. NFT avatar with teal glow ring.
- LinkedIn banner: 1584×396.

### 📝 Threads (X/LinkedIn)
- Hook in first post (question or bold claim).
- Thread pacing: 1 idea per post. 5-15 posts.
- Last post = soft CTA or open question.

### 🎬 Short-Form Video (Reels/Shorts)

**Two modes (pick one per piece):**

_Mode A — Educational (text-heavy, our default)_
- Hook in first 2 seconds (text on screen or spoken).
- Text overlay throughout (subtitles + emphasis points).
- Close with CTA or reflection.
- 15-60 seconds.

_Mode B — Aesthetic / worldbuilding (brand-as-world approach)_
- Zero text overlays. Pure visual — the image carries everything.
- Single continuous shot with subtle camera motion (push-in, orbit, pan).
- Audio functions as brand signature — same genre/mood across all pieces.
- Minimal watermark only (lowercase spaced name, bottom center, ~50% opacity).
- Caption carries context, emotion descriptor, and hashtags — video stays silent on text.
- 7-15 seconds. Seamless loop preferred.
- Use for: brand presence, aesthetic storytelling, repurposing as hero backgrounds.

**Audio branding (both modes):**
- Every Reel should have intentional audio — silence is a choice, not a default.
- For recurring series: lock the same genre/mood/tempo range across every episode.
- Audio must match the visual mood (cinematic ambient for awe, lofi for casual, etc.).
- Loudness: moderate (-14dB) to avoid overwhelming the visual.
- See `universal-reference-library` skill's reel-module.md for the full audio identification and generation pipeline.

### 📄 Long-Form
- Personal narrative or technical breakdown.
- Title must work as a headline without the piece.
- Tone: same casual register, slightly more structured.

### 👤 Profile Copy Guidelines (LinkedIn + Twitter/X)

These govern the COPY on your public profiles — not the content you post, but how your identity is framed for profile visitors.

**Positioning rule:** Profiles must describe someone already IN AI, not someone transitioning into it. Past experience (Paradex, TIME, TagTech) is EVIDENCE of execution capability, not the primary story.

**Don't-limit-potential rule:** Mention Nous Research as the *current home*, not the *definition*. The profile should signal "I can work across the AI industry" not "I work at one company."

**LinkedIn Headline (220 chars max):**
- Formula: `[Action verb] [what you build] | [Affiliation] | [Differentiator]`
- Example: "Building Autonomous AI Agents & Agentic Workflows | Nous Research | Building in Public"
- ❌ No "From Web3 to AI" framing
- ❌ No comma-separated job titles

**LinkedIn About section:**
- Lead with the AI identity in the FIRST sentence — specific claim, not a biography
- Past roles as scannable bullet points (operations @ Paradex, media @ TIME, product @ TagTech)
- "Before AI" framing (past tense) rather than "currently exploring AI" (present continuous)
- End with an invitation for connection or conversation
- 150-250 words

**Twitter/X Bio (160 chars max):**
- Formula: `[What you build] [Affiliation]. [Past cred — max one item]. [Building signal].`
- Mention past role at most ONCE, concisely
- Under 160 chars

**Display name:** Use `0xsteamboat` — no emojis, no suffixes

**Common rules:**
- Tone matches brand voice (useful, relatable, no hype)
- Audience priority reflected: Jobs > Collaborations > Conversations
- @nousresearch mentioned but not as limiting affiliation
- Header/avatar: Dark Terminal aesthetic, NFT with teal glow ring

### 🗂️ Presentation
- Dark slide deck with Summer palette accents.
- One point per slide. No walls of text.

## Source Skills (Known & Extracted Carousels)

The following built carousels serve as the empirical corpus. Their design patterns, style mixes, and palette usage inform the rules above:

| Carousel | Slides | Styles Used | Key Pattern |
|----------|--------|-------------|-------------|
| The Gap Stack (Data Stack Audit) | 13 | Lab Notes + Data Viz + Terminal | Data-to-narrative flow, 4-col grid data boxes |
| My Agent Had a Panic Attack | 9 | Journal + Artistic + Lab Notes | Personal artefact-driven, ECG visual as through-line |
| 27 Specialists (How 27 Agents Share a Brain) | 8 | Lab Notes + Data Viz + Artistic | Filing cabinet visual metaphor, consistent iconography |
| Cron Quality Gap | 10 | Lab Notes + Terminal + Data Viz | Terminal output as narrative device, before/after split |
| Context Preservation v2 | ~10 | Journal + Artistic | Cream-heavy, warm palette, personal narrative focus |
| 27 AIs | 8 | Artistic + Terminal + Data Viz | Three-colour hook formula (white→amber→teal) |
| Cron Quality Gap | 10 | Lab Notes + Terminal + Data Viz | Data-heavy, process-drama framing |

## Loading Instructions

This skill auto-loads at the start of every Creative Agency session. When loaded:
1. Read the Core Identity section to internalise brand positioning
2. Read the Tone of Voice rules — these govern ALL written output
3. Read the Visual Language System — these govern ALL visual output
4. Reference the Format-Specific Rules for the specific output type
5. Before generating, verify the planned design follows:
   - ✅ Brand positioning correct for audience
   - ✅ Tone matches locked rules (friendly, chill, technical but accessible)
   - ✅ Summer palette + coral accent rules followed
   - ✅ No banned elements (coloured background boxes, literal icons, down arrows)
   - ✅ Format-specific rules followed

## Verification Gate

Before any Creative Agency delivery, run this checklist:
- [ ] Brand DNA skill loaded this session?
- [ ] Tone matches locked voice rules?
- [ ] Summer palette used (not arbitrary colours)?
- [ ] Coral used exactly once (or not at all)?
- [ ] No coloured background boxes around text?
- [ ] No down arrows on carousels?
- [ ] Credit signature present?
- [ ] Format-specific rules followed?
- [ ] **Hybrid rendering pipeline used** (SVG+sips → Pillow composite, NOT Pillow-only text)?
- [ ] **Pre-audit scripts run** (font-size-audit + rhythm-check) before render?
- [ ] **Background images provided** for every slide (not just near-black fallback)?
- [ ] **Vision QA** on all slides before delivery (not just "the densest one")?
- [ ] Audience (Jobs > Collaborations > Conversations) reflected in content?
