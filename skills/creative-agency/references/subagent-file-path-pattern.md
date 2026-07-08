# Subagent File Path Pattern

## The Problem
When delegating tasks via `delegate_task`, subagents start with NO loaded skills. Calling `skill_view('critic-handbook')` from within a subagent will fail — the skill system is initialized at session start in the parent, not inherited.

## The Fix
Pass explicit file paths and key content in the `context` parameter:

```python
delegate_task(
    goal="Review this image quality",
    context=f"""
    Critic handbook checklist at: ~/.hermes/skills/creative/critic-handbook/SKILL.md
    Key rules:
    - PASS = 80%+ checks passed
    - REJECT IF: pixelation, wrong format, brand violations
    
    Brand DNA at: ~/.hermes/skills/creative/brand-dna/brands/default.json
    Palette: #1E3C78 #C8A028 #FF6B6B
    """,
    toolsets=["file", "vision"]
)
```

## Rule
Any subagent that needs skill context must receive it as text in the `context` field or be told to read specific files via `read_file`. Never assume subagents can discover skills on their own.
