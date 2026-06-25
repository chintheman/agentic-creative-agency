# Agentic Creative Agency — Full Architecture

> Built on Hermes Agent. Brain + Factory merged.
> Last updated: June 25, 2026

---

## Overview

The Agentic Creative Agency is a full-stack creative production system where an AI agent orchestrates the entire pipeline — from brief intake through generation, multi-specialist review, and delivery.

**Brain (qualitative):** critic-handbook, brand-dna, tasteful-design (7 specialists + Boss synthesis)
**Factory (quantitative):** CLIP score, IQA-PyTorch, axe-core, Pa11y, Lighthouse, Stylelint, Langfuse

---

## Architecture Diagram

```
                           ┌─────────────────────────┐
                           │     CREATIVE BRIEF       │
                           │  brainstorming skill     │
                           │  brand-dna loaded        │
                           └────────────┬────────────┘
                                        │
              ┌─────────────────────────┼─────────────────────────┐
              ▼                         ▼                         ▼
   ┌──────────────────┐   ┌──────────────────┐   ┌──────────────────┐
   │  🎨 GRAPHICS      │   │  🎬 VIDEO         │   │  🌐 WEB           │
   │                  │   │                  │   │                  │
   │ ComfyUI          │   │ Pixverse v6      │   │ Reframe MCP       │
   │ FAL.ai FLUX 2    │   │ HyperFrames      │   │ Screenshot-to-Code│
   │ Sivi MCP         │   │ MoviePy           │   │ shadcn/ui         │
   │ canvas-design    │   │ Remotion          │   │ Penpot            │
   │ algorithmic-art  │   │ OpenMontage       │   │ Three.js + 8      │
   └────────┬─────────┘   └────────┬─────────┘   └────────┬─────────┘
            │                      │                      │
            └──────────────────────┼──────────────────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │     CREATIVE OUTPUT          │
                    └──────────────┬──────────────┘
                                   │
     ┌─────────────────────────────┼─────────────────────────────┐
     │            🔍 AUTOMATED REVIEW (FACTORY)                   │
     │                                                           │
     │  ┌──────────────┐ ┌───────────┐ ┌────────────┐ ┌────────┐ │
     │  │ Image Gate   │ │ Web Gate  │ │ A11y Gate  │ │Brand   │ │
     │  │              │ │           │ │            │ │Gate    │ │
     │  │ CLIP score   │ │Stylelint  │ │ axe-core   │ │Colour  │ │
     │  │ IQA-PyTorch  │ │Style Dict │ │ Pa11y       │ │ Thief  │ │
     │  │ Colour Thief │ │Reframe    │ │ Lighthouse  │ │brand-  │ │
     │  │ TinyColor    │ │ 37-rule   │ │             │ │dna     │ │
     │  └──────┬───────┘ └─────┬─────┘ └──────┬──────┘ └───┬────┘ │
     │         └───────────────┼──────────────┼────────────┘      │
     │                         ▼              ▼                   │
     │               ┌─────────────────────────────┐             │
     │               │  ⚡ QUANTITATIVE VERDICT     │             │
     │               │  Scores + flag counts        │             │
     │               └─────────────┬───────────────┘             │
     └─────────────────────────────┼─────────────────────────────┘
                                   │
     ┌─────────────────────────────┼─────────────────────────────┐
     │            🧠 CREATIVE REVIEW (BRAIN)                      │
     │                                                           │
     │  ┌──────────────┐ ┌───────────┐ ┌────────────┐           │
     │  │ Typography   │ │ Intent    │ │ Narrative  │           │
     │  │ Specialist   │ │ Specialist│ │ Specialist │           │
     │  │              │ │           │ │            │           │
     │  │ critic-      │ │ critic-   │ │ critic-    │           │
     │  │ handbook     │ │ handbook  │ │ handbook   │           │
     │  │ + tasteful   │ │ CD review │ │ hook       │           │
     │  │ design       │ │ method    │ │ strength   │           │
     │  └──────┬───────┘ └─────┬─────┘ └──────┬─────┘           │
     │         └───────────────┼──────────────┘                  │
     │                         ▼                                 │
     │               ┌─────────────────────────────┐             │
     │               │  🎯 QUALITATIVE VERDICT     │             │
     │               │  Weighted score + reasoning  │             │
     │               └─────────────┬───────────────┘             │
     └─────────────────────────────┼─────────────────────────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │      BOSS SYNTHESIS          │
                    │                              │
                    │  Factory score (quant)        │
                    │  + Brain verdict (qual)       │
                    │  = Weighted final score       │
                    │                              │
                    │  SHIP / REVISE / BLOCK       │
                    │  Fix list with references    │
                    └──────────────┬──────────────┘
                                   │
                    ┌──────────────┴──────────────┐
                    │                             │
              ❌ REVISE/BLOCK              ✅ SHIP
              ┌──────────────┐      ┌──────────────┐
              │ LLM critique │      │ verification │
              │ + fix prompt │      │ protocol     │
              │ → regenerate │      │ gate         │
              └──────┬──────┘      └──────┬───────┘
                     │                    │
                     └──── LOOP ─────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │  📊 OBSERVABILITY            │
                    │  Langfuse: score history     │
                    │  regression detection        │
                    │  prompt A/B test results     │
                    │  quality trend dashboard     │
                    └──────────────────────────────┘
```

---

## Full Stack Inventory

### Generation Tools

| Tool | Type | Interface | Status |
|------|------|-----------|--------|
| FAL.ai / FLUX 2 Klein 9B | Cloud API | Hermes `image_generate` | ✅ Active |
| Pixverse v6 | Cloud API | Hermes `video_generate` | ✅ Active |
| ComfyUI | Local server | REST API (JSON workflow) | 🔧 Install |
| Sivi | Cloud API | MCP server + REST | 🔧 Install |
| Reframe | Local CLI | MCP server + CLI | 🔧 Install |
| Screenshot-to-Code | Local server | Python API | 🔧 Install |
| HyperFrames | Node CLI | `npx hyperframes` | ✅ Available |

### Review Tools

| Tool | Type | What It Scores | Status |
|------|------|----------------|--------|
| CLIP score | Python | Image-prompt alignment | 🔧 Install |
| IQA-PyTorch (NIMA/BRISQUE) | Python | Aesthetic quality | 🔧 Install |
| Colour Thief | Python | Palette extraction | 🔧 Install |
| axe-core | Node | WCAG accessibility | 🔧 Install |
| Pa11y | Node | Headless a11y CLI | 🔧 Install |
| Lighthouse | Node | A11y + perf + SEO | 🔧 Install |
| Stylelint | Node | CSS/SCSS enforcement | 🔧 Install |
| Playwright Visual | Node | Visual regression | 🔧 Install |
| Langfuse | Python | Iteration tracking | 🔧 Fix |

### Core Skills

| Skill | Origin | Role | Status |
|-------|--------|------|--------|
| `brand-dna` | Config | Brand identity system | ✅ Convert to wiki |
| `critic-handbook` | Repurposed | CD review frameworks | ✅ Strip + keep |
| `universal-reference-library` | Repurposed | Reference analysis | ✅ Move to wiki |
| `verification-protocol` | Repurposed | Delivery gate | ✅ Strip + keep |
| `hyperframes` | External | HTML→video | ✅ Keep |
| `creative-ideation` | External | Idea generation | ✅ Keep |
| `creative-review` | New | Unified review engine | 🏗️ Build |
| `image-critique` | New | Automated image scoring | 🏗️ Build |
| `design-lint` | New | Structural design QA | 🏗️ Build |

---

## Conversation Flow

### `/agency` — Entry Point

```
You:    /agency

Agent:  🎨 Creative Agency — ready.
        What do you want to make?
        carousel · reel · ad · post · site · pfp
        Or send me a reference to study first.
```

### Flow A: Build from Brief

```
/agency → "carousel about X" → brief written → "proceed" → 
build → auto-review → "ship" → delivered
```

### Flow B: Clone + Adapt

```
/agency → "clone this ad [URL]" → ad breakdown → adapted script → 
"yes" → generate → review → delivered
```

### Flow C: Study Reference

```
/agency ref [URL] → 6-dimension analysis → toolkit profile saved → 
library entry created
```

### Flow D: Review Output

```
/agency review → factory auto-scores → brain critique → 
weighted verdict → fix/ship
```

### Flow E: Ship

```
ship → verification gate → cache sync → delivered to source group
```

### Any Other Path

The agent detects intent from natural language. No subcommand memorization needed. Say what you want and the agent routes to the right skills and tools.

---

## `/agency` Availability

`/agency` works on all Hermes clients that connect to the same backend:

- **Telegram** (primary) — via Hermes Gateway
- **Hermes Desktop App** (M4 → M1 backend) — same agent, same routing
- **Hermes TUI** (terminal) — local session
- **Any MCP-connected client** — shares the same skill system

The command is processed by the agent, not the client. Any client that reaches the agent sees the same behavior.

---

## Installation Commands

```bash
# === IMAGE QUALITY SCORING ===
pip install torch torchvision ftfy regex tqdm
pip install git+https://github.com/openai/CLIP.git
pip install colour-thief-py pyiqa

# === ACCESSIBILITY ===
npm install -g pa11y lighthouse

# === STRUCTURAL LINTING ===
npm install -g stylelint stylelint-config-standard

# === VISUAL REGRESSION ===
npm install -g backstopjs
pip install playwright
playwright install chromium

# === OBSERVABILITY ===
pip install langfuse

# === DESIGN ENGINE ===
npm install -g reframe

# === COMPOSITING ===
# ComfyUI: git clone https://github.com/comfyanonymous/ComfyUI.git
# MoviePy: pip install moviepy  (already installed)
```

---

## Related

- Hermes Agent: https://hermes-agent.nousresearch.com/docs
- Reframe: https://github.com/ilya-makarov-dev/Reframe
- HyperFrames: https://github.com/heygen-com/hyperframes
- OpenMontage: https://github.com/calesthio/OpenMontage
- tasteful-design: https://github.com/spsk-dev/tasteful-design
