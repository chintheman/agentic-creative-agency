---
name: reflexion-loop
description: Maker→Checker→Adjudicator self-correcting loop with adversarial checking, diminishing returns detection, disk-based state tracking, and token budget enforcement. The hardened version of DO→GRADE→REWRITE with independent evaluation.
version: 2.1.0
changelog:
  "2.1.0": "Jul 6, 2026 — Added 'Place in the Loop Toolkit' section (/goal vs reflexion vs compound gates) and NO-BUILD note: /goal is native (hermes_cli/goals.py), so no agent-loop wrapper skill. Added two pitfalls on loop-type confusion."
  "2.0.0": "Jul 6, 2026 — Upgraded to Maker-Checker pattern: adversarial checker (blind to maker's intent), disk-based state tracking, token budget cap, quality oscillation detection."
  "1.0.0": "Created. Generator→Critic→Adjudicator with diminishing returns."
trigger_keywords: [reflexion, self-correcting, iterate, improve quality, quality loop, diminishing returns, maker checker, adversarial, DO GRADE REWRITE]
platforms: [macos, linux]
required_environment_variables: []
---

# Reflexion Loop v2 — Maker-Checker (Adversarial)

## When to Use

Trigger this skill when:
- The user asks for "highest quality" or "polish this" on any text output
- A content task (LinkedIn post, email, copy, code) needs iterative refinement
- Creative Agency Stage 4 — default review method for Standard+ tiers
- The user explicitly invokes "reflexion", "maker-checker", or "adversarial" mode

Do NOT use for:
- Simple factual answers (one-shot is fine)
- Tasks where the first output is obviously correct
- Visual/image generation (DeepSeek has no vision; this is text-only)
- **Task-level completion loops** — use `/goal` instead (see below)

## Place in the Loop Toolkit

reflexion-loop is the **text-quality gate** inside a broader loop ecosystem:

| Primitive | What it loops on | Gate type |
|---|---|---|
| **`/goal`** (native Hermes command) | Any checkable task condition | Real-world verification — test, build, file read-back, shell exit code |
| **reflexion-loop** (this skill) | Text artifact quality | Adversarial LLM judge against a rubric |
| **Compound** — `/goal` + reflexion | Both task completion AND quality | /goal drives; reflexion is one gate inside it |

**Rule: `/goal` for "keep working until X is true." reflexion for "polish this text until it's good."** If the ask is "loop until the build is green" or "iterate until all cron targets verify," that's `/goal` territory — no reflexion needed. If the ask is "make this LinkedIn post score ≥ 8.0," that's reflexion. If both matter, chain them: `/goal the build passes cleanly AND the commit message scores ≥ 8.0 on reflexion`.

**Agent-loop skill (NO-BUILD):** A wrapper skill that auto-triggered on "loop until" phrasing was considered and rejected (2026-07-06). `/goal` already provides "loop until" natively via `hermes_cli/goals.py` and `gateway/slash_commands.py`. Build reflexion; use `/goal`. The loop toolkit is complete as-is.

## Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                    REFLEXION LOOP v2                              │
│                    Maker-Checker (Adversarial)                    │
│                                                                  │
│  Input + Rubric ──→ Maker (Flash) ──→ v1                         │
│                           │                                      │
│                           ↓                                      │
│                   Checker (Flash) ──→ score + notes              │
│                   ⚠️ Blind evaluation — does NOT see maker's      │
│                   instructions, only sees output + rubric        │
│                           │                                      │
│                    ┌──────┤                                      │
│                    │      ├─ score ≥ target? → DONE (log + stop)│
│                    │      ├─ Δ < 0.5 × 2? → PLATEAU (log + stop)│
│                    │      ├─ Token budget exceeded? → STOP       │
│                    │      ├─ Quality oscillating? → STOP         │
│                    │      └─ else → loop with feedback           │
│                    │                                             │
│                    ↓                                             │
│               Maker (Flash) ──→ v2, v3, ...                     │
│                    (sees checker's feedback but NOT the rubric   │
│                     again — prevents rubric overfitting)         │
│                                                                  │
│  Best output ──→ Adjudicator (Pro) ──→ final verdict            │
│                                                                  │
│  Write iteration log → ~/wiki/_system/reflexion-logs/            │
│                                                                  │
│  Deliver: best output + iteration log + quality summary          │
└──────────────────────────────────────────────────────────────────┘
```

## Key Difference from v1

| Aspect | v1 (Generator→Critic) | v2 (Maker→Checker) |
|--------|----------------------|-------------------|
| **Checker knowledge** | Sees rubric + generator's intent | Sees ONLY output + rubric. Blind to maker's instructions |
| **Feedback direction** | Collaborative ("here's how to improve this specific aspect") | Adversarial ("here's what's wrong — maker figures out how to fix it") |
| **State persistence** | In-memory only | Disk-based: `~/wiki/_system/reflexion-logs/<task-slug>.json` |
| **Stop conditions** | Score, plateau, max iterations | Score, plateau, max iterations, token budget, oscillation |
| **Re-entry safety** | None — full context loss on reset | Logged state survives context reset |

## Step-by-Step Workflow

### Step 1: Define the Rubric

Before generating anything, define 3-5 quality criteria. Each scored 0-10.

**Standard rubric templates:**

| Task Type | Criteria |
|-----------|----------|
| **LinkedIn post** | Hook strength, Clarity, Voice authenticity, Actionability, Scannability |
| **Email/copy** | Subject line, Clarity, Call-to-action, Tone, Brevity |
| **Code** | Correctness, Readability, Edge-case handling, Performance, Error handling |
| **Creative copy** | Hook, Flow, Emotional resonance, Brand voice, Memorable phrases |
| **General** | Accuracy, Clarity, Completeness, Conciseness, Impact |

### Step 2: Maker Produces v1

Use DeepSeek V4 Flash. Produce the output from the full context (instructions + rubric + source material). This is the baseline.

### Step 3: Checker Scores v1 (Adversarial — Blind Evaluation)

> **CRITICAL: The Checker does NOT see the Maker's instructions, constraints, or source material.**
> The Checker only receives: the output + the rubric.
> This prevents the Checker from rationalising flaws away ("they were told to do X, so of course it looks like Y").

As Checker, score each criterion 0-10. Provide:
- **Overall score** (average of all criteria)
- **Best criterion** (what's working)
- **Worst criterion** (what to fix)
- **Independent notes** — what's wrong *from the audience's perspective*, without knowing what the Maker intended

Format:
```
Score: X.X/10
Best: [criterion] — [why]
Weakest: [criterion] — [why]
Blind notes: [what an audience member would notice without knowing the brief]
```

### Step 4: Decision Gate

| Condition | Action |
|-----------|--------|
| Score ≥ target (default 8.0) | **STOP** — go to Adjudicator |
| Score improved < 0.5 vs previous (2 consecutive times) | **STOP** — diminishing returns, go to Adjudicator |
| Iterations ≥ max (default 5) | **STOP** — maxed out, go to Adjudicator |
| Token budget exceeded (cumulative ≥ threshold) | **STOP** — cost cap reached, go to Adjudicator |
| Quality oscillating (up → down → up or down → up → down over 3 iterations) | **STOP** — unstable convergence, go to Adjudicator |
| Otherwise | **LOOP** — pass blind notes + worst criterion back to Maker |

### Step 5: Loop (if needed)

Maker rewrites using the Checker's blind notes + weakest criterion feedback.
Maker does NOT re-read the rubric — only the Checker's findings. This prevents the Maker from overfitting to rubric language rather than actual quality.

Checker scores the new version (still blind to what Maker changed or why). Check decision gate again.

Track scores in a running log:
```
v1: 6.2 | Weak: Hook (4/10)
v2: 7.8 | Δ +1.6 | Weak: Voice (6/10)
v3: 8.1 | Δ +0.3 | Weak: CTA (7/10)
→ PLATEAU (Δ < 0.5 for v1→v2). STOP.
```

### Step 6: Write Iteration Log to Disk

After stopping, write the full iteration log to disk:

```bash
mkdir -p ~/wiki/_system/reflexion-logs/
python3 ~/.hermes/skills/ai-ml/reflexion-loop/scripts/log_iteration.py \
  --task "<task-slug>" \
  --data '{"iterations": [...], "best_output": "...", "final_score": 8.1, "stop_reason": "score_reached"}'
```

This creates `~/wiki/_system/reflexion-logs/<task-slug>-YYYY-MM-DD-HHMM.json` with:
- Full iteration history (version, score, per-criterion breakdown, blind notes)
- Best output (final version)
- Stop reason + quality curve data
- Tokens consumed estimate

The log file persists across context resets. If a session crashes mid-loop, the state can be resumed from the log.

### Step 7: Adjudicator Review

Switch to DeepSeek V4 Pro. Review the best-scoring output against the rubric. Answer:
1. Does the score hold? (independent verification)
2. Any overlooked issues the Checker missed?
3. Final adjusted score.

This is the anti-hallucination check — prevents the Checker from rubber-stamping its own bias.

### Step 8: Deliver

Send to user:
1. **The best output** (highest-scoring version)
2. **Iteration log** (all versions + scores) — reference the disk log path
3. **Quality summary** — iterations, best score, stop reason, tokens

## Stop Conditions (Priority Order)

1. Score ≥ 8.0 (target reached)
2. Score improvement < 0.5 for 2 consecutive iterations (diminishing returns)
3. 5 iterations reached (safety limit — prevent infinite loops)
4. Token budget exceeded (cumulative ≥ 10,000 tokens across all iterations)
5. Quality oscillation detected (alternating up/down pattern over 3+ iterations)

## Scripts

### `scripts/diminishing_returns.py`

Checks stop conditions from score data. Updated for v2 with oscillation detection and token budget awareness.

```bash
echo '[{"iteration":1,"score":6.2},{"iteration":2,"score":7.8},{"iteration":3,"score":8.1}]' | \
  python3 ~/.hermes/skills/ai-ml/reflexion-loop/scripts/diminishing_returns.py
```

### `scripts/log_iteration.py`

Writes iteration state to disk. Handles:
- Creating log file at `~/wiki/_system/reflexion-logs/<task-slug>-<timestamp>.json`
- Appending new iterations to existing log files on re-entry
- Cleaning logs older than 30 days

### `scripts/plot_curve.py`

Generates a quality-over-iterations chart (unchanged from v1).

```bash
echo '[{"iteration":1,"score":6.2},{"iteration":2,"score":7.8},{"iteration":3,"score":8.1}]' | \
  python3 ~/.hermes/skills/ai-ml/reflexion-loop/scripts/plot_curve.py --output /tmp/quality-curve.png
```

## Cost Model

| Role | Model | Cost/1K tokens |
|------|-------|---------------|
| Maker | DeepSeek V4 Flash | $0.27/M in, $1.10/M out |
| Checker | DeepSeek V4 Flash | same |
| Adjudicator | DeepSeek V4 Pro | $0.55/M in, $3.48/M out |

A typical 3-iteration loop (3 × make + 3 × check + 1 × adjudicate):
- Flash: ~$0.02 total
- Pro: ~$0.05 for adjudication
- **Total: ~$0.07 per reflexion run**
- **Token budget: ~4,500 tokens** (well under the 10K cap)

Same cost as v1 — the adversarial checker doesn't add tokens, it just changes what the checker sees.

## Integration Points

### Creative Agency Stage 4 (Review)
Already wired in creative-agency v2.1.0. Stage 4 reads: load reflexion-loop skill → define rubric → run loop → deliver with logs.

### Content Writing
Any LinkedIn post, email, or copy task: append "run through reflexion loop" to the prompt. The agent loads this skill and follows the workflow.

### Subagent Delegation
When dispatching a subagent for content work, include in the context: "Use the reflexion-loop skill (v2). Iterate until score ≥ 8.0 or curve flattens. Write iteration log to disk."

## Pitfalls

- **Rubric matters more than the loop.** A bad rubric produces bad scores. Spend time defining criteria.
- **Don't reflexion everything.** Simple factual answers don't need iteration. Reserve for content that benefits from polish.
- **Flash can drift.** On loops > 3 iterations, the Maker may forget earlier context. The Checker's blind notes keep it focused.
- **Adjudicator is not optional.** Always run Pro as the final check. Flash can hallucinate high scores on its own output.
- **Trust the curve, not your gut.** The diminishing returns math is more objective than "I think it's good enough."
- **Adversarial checker is NOT collaborative.** The Checker must NOT receive the Maker's instructions. If both roles see the same context, the adversarial value is lost. Enforce strictly.
- **Disk logs are append-only per task.** If the same task-slug is used twice, new iterations append to the existing log. Use unique slugs per engagement.
- **Token budget is cumulative across all iterations.** The budget includes Maker + Checker + Adjudicator tokens. The script tracks this automatically.
- **Don't confuse the loop types.** When the user says "loop until X," check whether X is a *task condition* (build passes, targets fixed → that's `/goal`) or a *quality bar* (post reads well → that's reflexion). Reaching for reflexion on a task-completion ask wastes a rubric on something a shell exit code should decide. See "Place in the Loop Toolkit" above.
- **Never propose building a "loop-until" / agent-loop wrapper skill.** `/goal` is native and does this. This was re-litigated across a full session (2026-07-06) before confirming the primitive already exists — verify the native command before proposing to build one.
