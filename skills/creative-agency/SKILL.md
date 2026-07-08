---
name: creative-agency
description: "Creative agency orchestrator, v3.0 — autonomous-first client-service operating model (Intake → Scope → Production → Presentation → Close) wrapped around a task-based 7-stage production pipeline. Default premium path is FLUX (beautiful autonomous output); Figma MCP is an OPTIONAL scaffold+handoff layer used only when the operator finishes the craft in Figma. Quality comes from strong-reasoning judgment seats (Claude Sonnet 4.6) + the reflexion review loop, not a mandatory human taste pass. Model-agnostic routing via routing.json."
version: 3.0.0
author: Hermes Agent
tags: [creative, agency, orchestrator, pipeline, state-management, client-service, figma-mcp, autonomous-first]
related_skills: [brand-dna, creative-review, image-critique, design-lint, critic-handbook, creative-ideation, humanizer, api-image-generation, claude-design, reflexion-loop]
changelog:
  "3.0.0": "Jul 8, 2026 — Autonomous-first pivot + full ecosystem truth-up. (1) New Operating Axiom: autonomous end-to-end production is the default; FLUX is the premium path; Figma MCP demoted to OPTIONAL (only when operator has Figma craft skills). Quality now comes from creative_judgment (Claude Sonnet 4.6 via Anthropic API) at the Critic/Adjudicator seats + reflexion loop, not a human taste pass. (2) Stage 3 default flipped to FLUX-autonomous render; Figma only on explicit operator commitment. (3) Stage 4 gained quantified reflexion stop conditions (ship ≥8.5, hard cap 3 iters, <0.5 gain stop, <6.0 floor→reconceptualize), a dedicated VIDEO quality gate (Motion Clarity Test + first/last frame check + duration/brand fit), a provider-down detection rule (2 strikes → Replicate fallback), and a model-escalation rule (DeepSeek→Claude.ai handoff, never direct Anthropic for web). (4) routing.json: vision_review→Gemini, new creative_judgment role→Sonnet 4.6, reasoning_copy→claude-sonnet-4-6. Patched from the Jul 8 scoping session where the operator set autonomous-first because they lack the Figma craft layer."
  "2.9.0": "Jul 8, 2026 — Honest Figma MCP recalibration. Quality hierarchy reframed: Figma MCP is now 'Scaffold + handoff for human refinement' (was 'Premium') with an explicit autonomous-output ceiling caveat — programmatic Figma output is structurally correct but visually ~4/10, to be used as a scaffold for human craft, not autonomous premium delivery. FLUX promoted to 'Premium — photographic' as the real beauty layer. Added pitfall 16 (Figma MCP autonomous-output ceiling). Updated pipeline-routing.md to v2.1 with task-size routing principle (Express → FLUX, Standard+ → Figma handoff). Patched from session where user called programmatic Figma output 'ugly' and reframed the value as AI → Figma → Human hybrid workflow."
  "2.7.0": "Jul 5, 2026 — Added 3 new Operating Axioms (diagnose-before-reprompt, structure-diversity, failure diagnosis gate). Flipped Stage 2 order to visual-first. Added failure diagnosis gate to Stage 3. Added cross-visual consistency check. Added pitfalls 22-24. Patched from post-session review where 5 wasted Flux Pro renders on same failed concept could have been avoided with one Schnell proof."
  "2.5.0": "Jul 4, 2026 — Added 'erase and reframe' creative direction technique to Operating Axioms. Added '/goal' orientation principle. Added pitfalls 19-21: interview-before-narrative, erase-and-reframe, don't-land-early. Added Visual Clarity Test to Stage 2.5 strategy gate."
  "2.4.0": "Jul 4, 2026 — Flux Pro Replicate fallback added to quality hierarchy. PIL pixel analysis documented as vision-proxy review technique. references/social-visual-production.md extended with Replicate API fallback, incremental quality workflow (Schnell→Pro), and PIL QA gates. Added pitfalls 6-7: Schnell is proof-of-concept only; dark minimal visuals need active light sources."
  "2.3.0": "Jul 4, 2026 — LinkedIn post copy discipline: added references/linkedin-post-copy.md with length, tone, and interview-pattern guidance. Extended Stage 2 with personal-narrative interview step and LinkedIn word-count constraint. Added pitfalls 17-18 for post length and narrative invention. Patched from session where 800-word SAFR post got 'too long' correction and repo post got 'no hyperbole, interview me' correction."
  "2.1.0": "Jul 4, 2026 — Stage 4 rewired to reflexion-loop skill as primary review method. Generator→Critic→Adjudicator loop with diminishing returns detection replaces hard-coded '2 iterations max'. creative-review + critic-handbook retained as fallback for Express tier. Added reflexion-loop to related_skills."
  "2.0.6": "Jul 3, 2026 — Added pitfall 15: visual style variety. Extended Stage 3 step 2 style checklist to mandate checking last 3 posts' styles before choosing."
  "2.0.5": "Jul 3, 2026 — Creative Agency Telegram group deprecated. Added delivery routing note to Stage 6 and pitfall 14. Extended Stage 3 step 2 to include grid cohesion check against Style Switch Safety Checklist before final render."
  "2.0.3": "Jul 3, 2026 — Added references/social-visual-production.md: direct image_generate workflow for LinkedIn visuals + Instagram carousels (fast path complement to MCP pipelines). Added pitfall 12: read source material the client points to before proposing. Updated Reference Files section with pointer."
  "2.0.1": "Jul 2, 2026 — Live-stress-test findings patched. Stage 0: added HARD SEQUENCE checklist (account doc → brand DNA → prior feedback → brief-back → present). Added 4 new pitfalls. Added references/stress-test-scenarios-v2.md for QA companion."
  "2.0.0": "Jul 3, 2026 — Full v2.0 rebuild per hermes-creative-agency-v2.md spec."
---
# Creative Agency — Pipeline Orchestrator (v2.1)

## Operating Axioms

These principles govern how this pipeline runs. They are not procedure — they are judgment rules for when procedure conflicts with outcome.

- **Goal over process.** When a `/goal` is provided, it is the north star. If the pipeline stage you're in doesn't serve the goal, skip ahead, drop the stage, or invent a new approach. The pipeline is scaffolding, not a cage. The user explicitly observed that goal-orientation produces sharper work than process-following.
- **Erase and reframe.** When iterating on creative concepts, fully erase the previous idea before generating the next one. Do not iterate toward improvement — iterate toward *difference*. Only after exploring 3-5 distinct directions should you layer on references and refine the strongest one.
- **Cheap proof, premium finish.** Every visual production follows the incremental quality ladder: validate the concept at minimal cost (Flux Schnell ~$0.003), then invest in the final render only after the direction is approved (Flux Pro ~$0.05, Figma MCP). Never skip the cheap proof and never deliver it as final.
- **Diagnose before re-prompting.** When a visual fails (wrong tone, weak contrast, off-concept), write down what specifically failed BEFORE writing the next prompt. If a concept fails on two consecutive attempts, DO NOT re-prompt a third time — pause, re-conceptualize from scratch. Prompt tweaking after two failures is gambling, not iterating.
- **Structure diversity, not tone diversity.** When iterating visual concepts, changing the mood (dark → light) is NOT a new concept. A new concept changes the *structure* of the composition (split → unified, portrait → object-focused, literal → metaphorical). Tone is trim. Structure is the car.
- **Autonomous-first (Jul 8, 2026).** The default operating mode is autonomous end-to-end production: the agent delivers finished work without a human craft layer. This reverses the earlier "human polishes in Figma" thesis — the operator may not have Figma skills, so quality must come from strong reasoning at the judgment seats (`creative_judgment` = Claude Sonnet 4.6) plus the reflexion review loop, NOT from a human taste pass. **The default premium path is FLUX** (`image_hero` / `image_generate`), which produces genuinely beautiful autonomous output. **Figma MCP is OPTIONAL** — a scaffold+handoff layer used only when the operator has the Figma craft skills to finish it. When they don't, skip Figma and lean on FLUX + reflexion. Human-in-loop is an enhancement, never a dependency.

## When to Use
- User says "design", "create", "make a [format]", "agency", "campaign"
- `/agency` command is invoked
- NL request to produce creative work (ad, social, video, website, deck, copy)

## Two Layers

1. **Service Layer** — how the agency behaves as an agency: intake, scoping, client posture, presentation, revisions, account memory. Full detail: `references/engagement-lifecycle.md`. **Load this reference for any Standard+ engagement** — it has the exact brief-back/scope/presentation block templates.
2. **Production Layer** — how the agency makes the work: the 7-stage pipeline below, routing, brand DNA, review gates.

**Design principle:** capability is referenced by role, never by hardcoded model name. `~/.hermes/config/routing.json` maps roles (`reasoning_copy`, `fast_bulk`, `image_draft`, `image_hero`, `video`, `vision_review`, `web_build`) → current best model/tool. Update that file, not this skill, when the frontier moves.

## Engagement Lifecycle (wraps the pipeline)

```
INTAKE → SCOPE → PRODUCTION → PRESENTATION → CLOSE
```

Every request is auto-classified into a tier at intake — state your guess, let the client bump it:

| Tier | Trigger | Gates |
|---|---|---|
| **Express** | Single simple asset, low ambiguity | Optional final only |
| **Standard** | One deliverable with creative choices | Strategy gate, final present |
| **Project** | Multi-asset / multi-format | Scope, strategy, milestone, final |
| **Retainer/Campaign** | Ongoing multi-deliverable body of work | All gates + per-deliverable sign-off |

Full tier rules, client-service posture, brief-back template, scope template, presentation block template, revision policy, account memory pattern: **`references/engagement-lifecycle.md`**.

## Pipeline Orchestration

The pipeline is managed by a central Orchestrator. Each stage operates as a task handler that:
1. Reads `~/agency_workspace/projects/<project-id>/state.json`.
2. Checks completion status of required inputs.
3. Executes processing (resolving any model need through `routing.json`).
4. Writes results and updates completion status back to `state.json`.

Init a project with `python3 <skill_dir>/scripts/state_manager.py init <name> <brand> <brief> <format>` — this now also auto-classifies engagement tier and pre-seeds the scope_gate as N/A for Express/Standard.

### Pipeline Stages

#### Stage 0: BRIEF
**HARD SEQUENCE — execute in this order before writing anything:**
1. **Read account doc** (`~/agency_workspace/account/0xsteamboat.md`) — learn past patterns, vetoes, and open threads.
2. **Load brand DNA** (`~/.hermes/skills/creative/brand-dna/brands/<name>.json` or the relevant file) — extract palette, typography, voice, positioning.
3. **Read prior feedback** (`~/agency_workspace/feedback/<id>.json` for any past engagement) — corrections compound, don't repeat.
4. **Write brief-back** from context + brand DNA + account memory, not from scratch. Only surface genuinely unresolvable open questions (ideally 0-2). Do NOT re-ask the client what they already told you.
5. **Present** using Brief-Back template (engagement-lifecycle.md §3.1), then wait for confirmation.

Skip step 3 for brand-new brands with no feedback history. Steps 1-2 are never skippable.

Extract: objective, format, audience, tone, constraints. Write to `state.json`.

#### Stage 1: PLAN / CD DELEGATION
Review `state.json`. Determine skill + role assignments based on `references/pipeline-routing.md`. For Project+ tiers, write the **scope statement** to `scope.md` (`state_manager.py write_scope_md` — see engagement-lifecycle.md §3.2). **SCOPE gate** blocks Project+ progression until client approves.

#### Stage 2: CONCEPT & COPY

**Order rule: visual concept first, copy second.** The visual is the scroll-stopper; copy supports it, not the other way around. Generate the visual concept draft before writing body copy — the copy emerges from what the visual communicates.

Generate copy (role: `reasoning_copy`). Develop the creative direction alongside a low-cost visual draft in parallel (role: `image_draft`) — see `references/pipeline-routing.md` for the parallel delegate_task pattern.
- **For personal narrative posts (client's own story)**: Interview the client before writing. Ask 3-5 specific questions about origin, motivation, and process. Do NOT assume the narrative — see `references/linkedin-post-copy.md` §Interview Pattern.
- **LinkedIn posts**: Keep to 140-200 words, phone-screen scannable. No hyperbole. Load `references/linkedin-post-copy.md` for full constraints.
- **Sub-gate**: review copy against brand voice.
- Update `state.json` with copy result.

#### Stage 2.5: STRATEGY GATE — 🟡 BLOCKING
Present the *direction* — concept + copy + the cheap draft visual, together — to the client using the Presentation Block (engagement-lifecycle.md §4.1). This is the single most important gate: it catches misalignment before any premium production spend.
- **Do NOT proceed to Stage 3 until the client approves.**  
- At this gate, apply the **Visual Clarity Test** to the draft visual: "Can someone who hasn't read the post understand what this visual means in 0.5 seconds?" If not, it's too abstract — go back to concept iteration. A beautiful visual that doesn't communicate the post's core idea will be sent back.  
- Record verdict via `state_manager.py approve-strategy <project-id> approved|revise`.

#### Stage 3: PRODUCTION

**Failure diagnosis gate:** Before every visual re-generation, write down what specifically failed in the previous attempt (e.g. "contrast was 1.0x — both halves equally dark; color pop was 0% on both sides"). If two consecutive renders fail the same concept, DO NOT generate a third — re-conceptualize from scratch. Prompt tweaking after two failures is gambling.

**Cross-visual consistency check:** After producing any new visual, overlay it against the previous 1-2 visuals delivered for this profile. Would someone scrolling through the feed know these came from the same person? If the brand DNA is clearly violated or the style is unrecognisable, flag it to the client before delivery. This check runs at Stage 5 if the visuals were separated by a long gap.

**Quality hierarchy — choose the right tool for the job:**

| Quality | Method | Speed | When |
|---------|--------|-------|------|
| **Scaffold + handoff for human refinement** | **Figma MCP** (tokens → frames → components) | 3-5 min/asset | Multi-slide brand work where the human will refine in Figma afterward. See caveat below. |
| **Premium — photographic** | **FLUX / image_generate** (FLUX 2 Klein 9B or Flux Pro) | ~15–30s/image | Hero shots, social visuals, any single-image deliverable where beauty is the primary requirement |
| **Premium fallback** | **Flux Pro via Replicate API** (when image_gen provider is down) | ~30s/image | When Figma MCP or configured image_gen is unavailable. See `references/social-visual-production.md` §Fallback |
| **Good — text-critical** | **Flux Pro + PIL hybrid** (atmospheric base from Flux, crisp text/UI overlaid in Python) | ~1 min/image | Framework lists, chat interfaces, data labels — any visual where text accuracy matters more than photorealism. See `references/social-visual-production.md` §Flux+PIL Hybrid Workflow |
| **Good** | **Gemini + carousels-mcp** (hero img via `image_generate`, embed via `customImageUrl`) | 1-2 min/slide | Data-heavy slides, rapid production |
| **Adequate** | **carousels-mcp alone** (SVG templates with brand kit) | 30s/slide | Drafts, text-heavy slides, prototyping |

**⚠️ Figma MCP autonomous-output ceiling:** When driven programmatically by the agent, Figma MCP produces structurally correct, token-bound, component-based output — but the visual polish (spacing rhythm, hierarchy, taste) is ~4/10 at best. Frames, tokens, and components are all correct and editable, but the layout reads as "programmer art" — structurally sound, visually flat. This is a fundamental limitation of driving a design tool via pixel-coordinate JavaScript. Do NOT present autonomous Figma MCP output as "premium" visual work. Use it to **scaffold**: build structure, set up tokens, create component instances, embed FLUX-generated hero images as fills, then hand off to a human who opens Figma and refines the craft layer. The real premium output is the living Figma file, not the screenshot of it. Patched Jul 8, 2026 after the user reviewed a programmatic Figma export and called it "ugly."

**⚠️ carousels-mcp quality ceiling:** The SVG template engine produces sterile, template-bound output. The brand kit helps (custom colors, typography) but the underlying slide layout templates are limited. Do NOT use carousels-mcp alone for client-facing premium work. The user has explicitly called the output "horrible." Reserve it for rapid drafts and internal prototyping.

**Figma MCP — scaffold and handoff workflow (NOT autonomous premium production):**

The real use case for Figma MCP is the **hybrid AI+human workflow**: the AI generates the visual concept (via FLUX), builds the Figma scaffold (tokens, frames, components), then hands off to the human who opens Figma and refines the craft layer. This is 70% of the work done, the remaining 30% is the human's design taste.

Verification: `figma_status()` returns `pluginConnected: true`. If not connected, prompt: "In Figma Desktop → Plugins → Development → Figma UI MCP Bridge → Run."

1. **Setup design tokens** — Call `figma.setupDesignTokens()` with the brand's palette (colors), spacing (numbers), and typography (textStyles). Always start here — never hardcode hex values. Then call `figma.get_variables()` to build a variable ID lookup map and use `applyVariable` to bind tokens to every node for global rebrand capability.
2. **Create carousel frames** — For carousels, create 1080×1080 (Instagram) or 1080×1350 (LinkedIn/Threads) frames stacked vertically with gap. Use auto-layout for text containers. Each slide: brand gradient bar at top (8px), content in middle, slide indicator (e.g. "1 / 7") + progress bar at bottom (Brand gradient fill = slideNum/total × 920px).
3. **Build slide content** — Per slide type: **Cover** (headline + subhead + body), **Content** (title + body paragraphs), **Stat** (200px bold number + zOMBIE label + context), **List** (numbered dots in accent circles + item text), **Takeaway** (framed insight card with accent label + divider + quote-text), **CTA** (headline + body + pill-shaped auto-layout button). Use line-by-line construction: create each element individually with explicit x/y and applyVariable after creation.
4. **Export** — Use `figma_read({ operation: "screenshot", nodeId })` for inline cache or `export_image` for base64 PNG. For full carousel sets, screenshot each slide individually using their node IDs (available from create return values or figma.query({ name: "Slide 1" })).
5. **Deliver** — Batch-send via `hermes send --to "telegram:<chat_id>:<thread>" "MEDIA:/path.png"` per slide. Never reference MEDIA: in response text — it renders as dead text and the user won't see the file (pitfall 13). Send visuals before the accompanying copy text.

**Pre-production research gate (MANDATORY for visual work):** Before generating ANY final visual, research current best practices for the target platform + format. Do NOT default to "what I think looks good."

1. Load the platform reference.
2. Load the Visual Design Catalog and pick a differentiated style.
3. If video, load the Videography Reference Catalog.
4. Check 3-5 live examples on the target platform.
5. Extract the pattern (format, color system, premium signals).
6. Apply through brand DNA filter.
7. Generate using the chosen method from the quality hierarchy.

If Stage 2.5 approved, build the approved direction. Draft→render discipline: cheap draft already shown at 2.5; this stage does the **final high-fidelity render** only. **Default (autonomous-first): render the final via FLUX** (`image_hero` / `image_generate`) — this is the premium path and needs no human craft layer. Parallelize independent assets. **Figma MCP is optional** and used ONLY when the operator has committed to finishing the craft layer in Figma themselves; if they haven't (the common case), do NOT route through Figma — deliver the FLUX output and iterate it via the Stage 4 reflexion loop until it clears the bar. For text-critical assets, use the Flux+PIL hybrid. For Express/Quick jobs, direct FLUX generation (see pipeline-routing.md v2.1 task-size routing principle).

#### Stage 4: REVIEW — Reflexion Loop (Primary)

**Default method: reflexion-loop skill.** Generator→Critic→Adjudicator loop. Under autonomous-first, this loop is what replaces the human taste pass — so it runs on strong reasoning: the Critic + Adjudicator use the `creative_judgment` role (Claude Sonnet 4.6 via Anthropic API), not a cheap model.

1. **Load `reflexion-loop` skill** — full workflow, rubric templates, stop conditions.
2. **Define rubrics** per asset type.
3. **Run Reflexion** on each deliverable, scoring on `creative_judgment`.
4. **Visual review** runs separately via critic-handbook + image-critique on the `vision_review` role (Gemini). PIL pixel analysis (lit area %, color pop %, highlight brightness) is the quantitative proxy when a vision model is unavailable. See `references/social-visual-production.md` §Quality Metrics Without Vision Model.
5. Write scores + iteration logs to `state.json`.

**Quantified stop conditions (Jul 8, 2026 — resolves the "diminishing returns" ambiguity):**
- **Ship** as soon as a deliverable scores **≥ 8.5/10** on its rubric.
- **Hard cap: 3 iterations.** Never run a 4th loop on the same asset.
- **Diminishing-returns stop:** if score gain between two consecutive iterations is **< 0.5 points**, stop and ship the best version — more looping is noise.
- **Floor: below 6.0 after 3 iterations** → escalate to a fresh concept (per "diagnose before re-prompting"), do not keep polishing a failed concept.

**Video quality gate (Jul 8, 2026 — resolves the missing-video-review gap):** Video output has NO reflexion/image gate, so it gets its own lightweight pre-delivery check before any video leaves the pipeline:
1. **Motion Clarity Test** — the video equivalent of the Visual Clarity Test: mute it and watch. Is the core message readable in the first 3 seconds without audio? If not → reconceptualize.
2. **First-frame + last-frame check** — export both frames, run through `vision_review`. The opening frame is the thumbnail/scroll-stopper; the closing frame is the CTA/takeaway. Both must pass image-critique.
3. **Duration + platform fit** — confirm length matches platform norm (Reel/Short ≤ 60s, hook in first 2s) from the Videography Reference Catalog.
4. **Brand check** — palette, type, pacing consistent with brand DNA.
GATE VERDICT: SHIP / FIX / REVISE / BLOCK — same as image gate.

**Provider-down detection (FAL fallback trigger):** treat a FAL/`image_generate` call that errors or times out **twice consecutively** as "provider down" → switch to the Replicate fallback (`references/social-visual-production.md` §Fallback). Do not manually eyeball it — two strikes flips the switch.

**Model escalation trigger (claude-design / web builds):** start on the cheap tier (DeepSeek Flash for functional iteration). Escalate to Claude only when the output must be client-facing AND has cleared functional correctness — route through the Claude.ai handoff (subscription, $0 API), never direct Anthropic API for web builds. (Creative-judgment seats are the one authorized Anthropic-API exception.)

**Fallback:** For Express tier, use creative-review + critic-handbook single-pass. GATE VERDICT: SHIP/FIX/REVISE/BLOCK.

#### Stage 5: PRESENTATION — 🟡 FINAL
Present the finished work using the Presentation Block. Never deliver silently, even Express-tier. Handle revision rounds per policy (engagement-lifecycle.md §4.4) using `state_manager.py revision <project-id>`.

#### Stage 6: CLOSE
Export, deliver via Telegram, save to archive.
- **Delivery routing:** Deliver to the session source topic. The dedicated Creative Agency group is deprecated — all creative output routes to the active session topic. Use `hermes send --to telegram:<chat_id>:<thread> "MEDIA:/path"` for files.
Write the 3-line internal wrap (Delivered / Learned / Next) and graduate durable lessons into `~/agency_workspace/account/0xsteamboat.md` (engagement-lifecycle.md §5.2), same as before.

**Second Brain deposit (added Phase 4, Jul 7, 2026):** In addition to the account-doc write above, this skill's post-production step emits a deposit intent instead of writing the vault directly — per `~/brain-engine/BRAIN.md` §2 (skills never write wiki pages) and §6 (intent format). Do this after the account-doc write, as the final action of Stage 6:

1. Determine if the engagement produced durable, wiki-worthy knowledge — a new brand entity/update, a production technique worth capturing as a concept, a client decision worth recording, or just session narrative. Most Express-tier jobs are `log_only`; Standard+ engagements with a new brand or a notable technique warrant a real intent.
2. Write ONE YAML file to `~/wiki/_system/pending-deposits/<YYYYMMDDTHHMMSS>-creative-agency.yaml` (compact timestamp, no colons; `session` field required — use the current session ID). Format exactly per BRAIN.md §6:
   ```yaml
   skill: creative-agency
   session: <session-id>
   emitted: <ISO8601 timestamp>
   intents:
     - action: update_entity | create_entity | create_concept | log_only | ...
       page: entities/<brand-slug>.md   # or null for log_only
       knowledge: >
         One-to-three sentences of the actual knowledge, written as it should
         appear on the page.
       provenance: extracted | inferred | ambiguous
       sources: []
       confidence: high | medium | low
       contradicts: []
   ```
3. Do NOT write to `~/wiki/entities/` or `~/wiki/concepts/` directly, even for a "quick" update. Emit the intent and stop — the `brain-updater` cron (runs every 15 min) drains it.
4. This is the Phase 4 pilot retrofit and the diff template for other skills: identify the direct-write step, replace it with intent-file emission, leave everything else (account.md, state.json, Telegram delivery) unchanged.

## Entry Points
### Natural Language
"Design a social post for my brand about product launch"

### /agency Command
```
/agency create <format> --brand <name> --brief "..."
/agency review <file> --brand <name>
/agency status
```

## Common Pitfalls

1. **Subagents cannot auto-detect loaded skills.** Full pattern: `references/subagent-file-path-pattern.md`.
2. **State.json drift.** After any manual intervention, update `state.json` immediately.
3. **Strategy gate (Stage 2.5) is blocking.** Do NOT proceed to Stage 3 until client approves at 2.5.
4. **Never present 4+ options.** Default to one strong recommendation.
5. **Never deliver silently, even Express-tier.** One line of framing minimum.
6. **Account memory is a read-then-write cycle.** Read at Stage 0, write at Stage 6 close.
7. **image_gen.provider must be explicitly configured.** Verify before any visual stage.
8. **Tier auto-classification gaps.** Multi-format briefs auto-classify as "Standard" instead of "Project" — manually override.
9. **Per-engagement feedback file not auto-created.** Write to both state.json and feedback file.
10. **`python3` may resolve to wrong interpreter.** Check `python3 -c "import PIL"` before PIL scripts.
11. **Read the source material the client points to before proposing anything.**
12. **MEDIA: references in response text do NOT send files.** Use `hermes send --to telegram:<chat_id>:<thread> "MEDIA:/path"`.
13. **Creative Agency Telegram group is deprecated.** Deliver to the session source topic.
14. **Visual style variety is not optional.** Check last 2-3 visuals before choosing a style.
15. **carousels-mcp quality ceiling.** SVG templates produce sterile output — reserve for drafts/prototyping only. Use Figma MCP as a scaffold + handoff tool instead.
16. **Figma MCP autonomous-output ceiling.** Programmatic Figma MCP creates structurally correct, token-bound frames, but visual polish is ~4/10 — spacing lacks rhythm, hierarchy is flat. This is NOT the same as carousels-mcp's problem (sterile templates); it's a fundamental limitation of driving a design tool by pixel coordinates. Present as a live editable file for human refinement, NOT as finished visual output.
17. **LinkedIn posts for this client must be 140-200 words max.** Longer posts get corrected ("too long, make it easier to read"). Load `references/linkedin-post-copy.md` during Stage 2 for full constraints: no hyperbole, no narrative invention, phone-screen scannable structure.
19. **For personal narrative posts, interview the client before writing.** Do NOT assume the story or angle. Ask 3-5 specific questions about origin, motivation, and process. A post that invents or inflates the narrative will get corrected ("no hyperbole, best to interview me").
20. **Don't default to the first visual concept.** After generating the first concept, erase it mentally and think from a completely fresh perspective. Repeat 3-5 times before layering on references. The first idea is usually the most obvious and therefore the least distinctive.
21. **Don't land on a decision too early.** When iterating visual concepts, presenting a weak concept as "the pick" wastes the client's time on a decision they'll reject. Explore more alternatives before narrowing. A "not bad" response to v1 of a visual means the concept needs more iteration, not a render upgrade.
22. **Diagnose before re-prompting, always.** When a visual fails, write the specific failure metric (e.g. "contrast ratio 1.0x, color pop 0% both sides") before writing the next prompt. Two consecutive failures on the same concept means the concept, not the prompt, is wrong — stop and reconceptualise.
23. **Visual first, copy second.** Do not write body copy before the first visual concept draft is generated. The visual is the scroll-stopper. Copy frames the visual, not the other way around.
24. **Cross-visual consistency after every new visual.** After producing a visual, check it against the previous 1-2 visuals delivered for this profile. Inconsistent branding across adjacent posts erodes profile identity. Flag mismatches before delivery.
25. **FLUX→Figma image embedding — use `figma.loadImage(url, opts)`, nothing else.** PROVEN Jul 8, 2026 (item #1 unlock, verified with screenshot). Correct call: `await figma.loadImage("<flux_url>", { parentId, x, y, width, height, cornerRadius, scaleMode:"FILL" })` — it fetches on the bridge's networked main thread and renders. ❌ `figma.create({fill:{type:"IMAGE",url}})` returns `"OK"` but renders BLANK (silent false positive). ❌ `figma.createImageAsync()` throws `not a function` (not exposed; sandbox has no `fetch`). This is what makes the OPTIONAL Figma path actually produce beautiful autonomous output: generate hero via FLUX → `loadImage` it straight into a token-bound frame, no human step. ALWAYS screenshot + vision-verify after embedding — the API "OK" is not proof the pixels rendered.

## Reference Files
- `references/engagement-lifecycle.md` — Full client-service model.
- `references/instagram-content-pipelines.md` — Three MCP-based Instagram pipelines.
- `references/social-visual-production.md` — Direct image_generate workflow.
- `references/figma-image-embedding.md` — The PROVEN FLUX→Figma `loadImage` unlock: working recipe, the two dead ends (blank IMAGE-fill false positive, `createImageAsync` not exposed), mandatory screenshot verification, figma_docs section map, sandbox gotchas. Load before any Figma image-embed work.
- `references/split-screen-comparison.md` — Before/after comparison hero visuals: composition rules, prompt template, quality trade-offs.
- `references/logo-creation-workflow.md` — Brand logo design: interview framework, concept generation, colour variations, refinement. Load this for any logo/visual identity project.
- `references/pipeline-routing.md` — Format→skill→role mapping.
- `references/linkedin-post-copy.md` — LinkedIn post length, tone, structure, narrative vs educational modes, and interview pattern for this client.
- `references/subagent-file-path-pattern.md` — Skill context for delegate_task.
- `references/diagram-visual-generation.md` — PIL-based pattern for stat cards.
- `references/stress-test-scenarios.md` — QA companion scenarios.
- `~/wiki/creative/visual-design-catalog/INDEX.md` — 13-style library and brand DNA.
- `~/wiki/references/videography/INDEX.md` — Videography reference catalog.

## Config & Workspace Paths
- `~/.hermes/config/routing.json` — role → model/tool mapping.
- `~/agency_workspace/account/0xsteamboat.md` — account doc.
- `~/agency_workspace/projects/<id>/state.json` — per-project state.
- `~/agency_workspace/projects/<id>/scope.md` — Project+ scope statement.
- `~/agency_workspace/feedback/<id>.json` — per-engagement feedback log.
- `~/agency_workspace/schemas/state-schema.json` — state.json field reference.
