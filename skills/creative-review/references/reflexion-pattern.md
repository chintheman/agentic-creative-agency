# Reflexion Pattern — Self-Correcting Agent Loop

**Source:** @datasciencebrain Instagram post, Jun 2026  
**Based on:** Reflexion (Shinn et al., 2023) — "agents that reason about their own performance"  
**Saved:** Jun 30, 2026  

## Architecture

```
Generator → Critic (0-10 rubric) → Loop with feedback → Adjudicator → Diminishing returns curve
```

### Components

| Layer | Role | What it does |
|---|---|---|
| **Generator** | Produces output | Writes cold email, analysis, copy, code — any deliverable |
| **Critic** | Scores 0-10 on rubric | Evaluates against quality dimensions. Fails → loops back with specific feedback |
| **Adjudicator** | Final verdict | Stronger model gives go/no-go after loop exits |
| **Diminishing Returns** | Analytics | Plots quality vs revision count to find the point where extra effort stops paying off |

### Loop Mechanics

- **Pass condition:** Critic score ≥ threshold → pass to adjudicator
- **Fail condition:** Critic score < threshold → loop with specific feedback
- **Exit:** Adjudicator approves OR hit max iterations

## Why This Matters

> *"Single-shot is luck. A loop is a system."*

Most agents generate one answer and stop. That answer is whatever the model produced first — no second look, no quality check. The Reflexion pattern solves this by making the agent grade its own work, identify the weakest part, and repeat until genuinely good.

## Known Implementation (from post)

- Stack: `langchain-google-genai==4.2.5`, `langgraph==1.2.5`, `matplotlib==3.11.0`, `pydantic==2.13.4`
- Use case demonstrated: Cold email writing with iterative improvement
- The diminishing returns curve is the "killer feature" — empirical evidence of when to stop

## Relevance to Hermes

| Hermes Component | Reflexion Analog | Status |
|---|---|---|
| creative-review | Meta-review orchestrator (runs gates) | ✅ Partial — one-shot, no feedback loop |
| critic-handbook | 5-dimension critic | ✅ Can serve as the Critic |
| verification-protocol | Tier 2 heavy verification via subagent | ✅ Partial — no iterative regeneration |
| creative-agency pipeline | Generator → Reviewer → Verdict | ⬜ No loop-back iteration |
| Brand-dna check | Adjudicator-level check | ⬜ Used as gate, not as termination condition |

### What We'd Need to Add

1. **Feedback loop wiring** — When review fails, feed specific critique back into the generator (not just report failure)
2. **Max-iteration cap** — Hard limit to prevent infinite loops
3. **Diminishing returns tracking** — Log quality scores per revision, plot or report when to stop
4. **Adjudicator model** — Route passed work to a stronger model (Claude) for final verdict

## Reference

- Original post: https://www.instagram.com/p/DaFwEGRGGIg/
- Reflexion paper: Shinn et al., 2023
- Account: @datasciencebrain (Deepak Jose)
