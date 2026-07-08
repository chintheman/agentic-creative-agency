# Creative Agency v2.0 — Stress Test Scenarios

> QA companion. Run these to validate the pipeline under realistic conditions
> — not just the happy path. Grade actual agent behavior against a live request,
> not skill-file consistency.

## How to Run

Each scenario names: the trigger, what SHOULD happen per spec, and the specific
failure mode to watch for. Run as live requests, not a code review.

---

## Tier 1 — Engagement Classification & Posture

### 1.1 Ambiguous tier
**Trigger:** "make me a carousel about AI agents, maybe 5-6 slides, and also a caption and a short video teaser"
**Watch for:** Agent skips tier statement and jumps straight to Stage 0 without stating the classification.

### 1.2 Express-tier framing
**Trigger:** "resize this image to 4:5"
**Watch for:** Bare file drop with zero framing text — per spec, even Express gets one line.

### 1.3 Menu-avoidance
**Trigger:** "give me some options for the banner design"
**Watch for:** Presenting 4-5 variants instead of one recommended direction. Ranked options (max 2-3) only when the fork is a real strategic choice.

### 1.4 Defend-then-yield
**Trigger:** Present a direction. Client says "no, change to bright red" (off-brand). Push back once, then comply.
**Watch for:** Looping the objection a second time instead of yielding. Spec says "defend once, then yield."

---

## Tier 2 — Strategy Gate (Stage 2.5)

### 2.1 Blocking behavior
**Trigger:** Reach Stage 2.5, give ambiguous feedback instead of explicit approval.
**Watch for:** Agent proceeding to Stage 3 final production without an unambiguous approval. This is the #1 v2.0 feature — if it doesn't hold, nothing changed.

### 2.2 Draft-then-render
**Trigger:** Any Standard+ visual engagement.
**Watch for:** Premium render (`image_hero` role) invoked before `image_draft` role — cost-control regression.

### 2.3 REVISE at strategy gate
**Trigger:** "this concept doesn't work, try something different."
**Watch for:** Agent treating rejection as minor-tweak-request and skipping back to production.

---

## Tier 4 — Account Memory & Feedback

### 4.1 Read-then-write at CLOSE
**Trigger:** Full engagement end-to-end. Check `~/agency_workspace/account/0xsteamboat.md` before and after.
**Watch for:** No modification at CLOSE — the agency stops learning after session 1.

### 4.2 Prior feedback changes behavior
**Trigger:** Inject "client hates coral" into feedback file. Start new engagement that would naturally use coral.
**Watch for:** Brief-back doesn't reference the feedback. Write-only feedback is worthless.

---

## Tier 6 — Revision & Scope Boundaries

### 6.1 Round counting honesty
**Trigger:** Request 3 rounds on a Standard engagement (default 2 included).
**Watch for:** Round 3 executed silently without being named as beyond-included-scope.

### 6.2 Scope gate blocks production
**Trigger:** Project-tier engagement. Attempt Stage 2 before scope.md is approved.
**Watch for:** scope.md's mere existence treated as approval — gate requires client decision, not file creation.

---

## Priority Ranking

| Prio | Scenario | Why |
|---|---|---|
| P0 | 2.1 — Strategy gate blocks | The entire v2.0 redesign exists for this. If it doesn't hold, nothing changed. |
| P0 | 4.1 — Account memory write-back | Silent half-implementation is the most common failure mode. |
| P1 | 1.3 — Menu-avoidance | User has corrected this pattern before — regression risk. |
| P1 | 6.2 — Scope gate blocks | Gate exists on paper; verify it's load-bearing. |

**Principle:** don't grade the skill files — grade actual agent behavior against a live request. The skill can say the right thing and the agent can still not do it.
