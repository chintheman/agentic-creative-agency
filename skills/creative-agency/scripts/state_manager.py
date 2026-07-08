#!/usr/bin/env python3
"""Agency State Manager v2.0 — Initialize and manage project state files.

Adds (over v1): engagement tier/phase tracking, brief-back block,
scope.md generation for Project+ tiers, Stage 2.5 strategy gate tracking,
revision round counting.
"""
import json, os, uuid, sys
from datetime import datetime, timezone

WORKSPACE = os.path.expanduser("~/agency_workspace")

TIER_RULES = {
    "express": "Skip formal scope. Confirm one assumption if any, then produce.",
    "standard": "Brief-back + strategy gate + present.",
    "project": "Full intake + written scope + milestone gates.",
    "retainer": "Full lifecycle + running account doc + per-deliverable sign-off.",
}


def classify_tier(fmt: str, is_multi_asset: bool = False, is_ongoing: bool = False) -> str:
    """Best-effort auto-classification. The agent should still state its guess
    and let the client bump it — this is a starting point, not gospel."""
    if is_ongoing:
        return "retainer"
    if is_multi_asset:
        return "project"
    return "standard"


def init_project(name, brand, brief, fmt, audience="", deadline="", tier=None, is_multi_asset=False):
    project_id = str(uuid.uuid4())[:8]
    project_dir = os.path.join(WORKSPACE, "projects", project_id)
    os.makedirs(project_dir, exist_ok=True)
    now = datetime.now(timezone.utc).isoformat()

    resolved_tier = tier or classify_tier(fmt, is_multi_asset=is_multi_asset)

    state = {
        "engagement": {
            "tier": resolved_tier,
            "tier_confirmed": False,
            "phase": "intake",
        },
        "project": {
            "id": project_id, "name": name, "brand": brand, "brief": brief,
            "format": fmt, "audience": audience, "deadline": deadline,
            "status": "ideation", "current_stage": -1,
            "revision_round": 0, "revision_rounds_included": 2,
            "created_at": now, "updated_at": now,
        },
        "state": {
            "pipeline_progress": {
                "stage_-1_complete": False, "stage_0_complete": False, "stage_1_complete": False,
                "scope_gate_complete": resolved_tier not in ("project", "retainer"),  # N/A for express/standard
                "stage_2_complete": False, "stage_2_sub_gate_complete": False,
                "stage_2_5_strategy_gate_complete": False,
                "stage_3_draft_complete": False, "stage_3_sub_gate_complete": False, "stage_3_complete": False,
                "stage_4_complete": False,
                "stage_5_presentation_complete": False,
                "stage_6_close_complete": False,
            },
            "current_sub_stage": None,
            "brief_back": {
                "objective": "", "deliverable": "", "audience": audience, "voice_look": "",
                "constraints": "", "success": "", "open_questions": [], "confirmed_by_client": False,
            },
            "scope_statement": {
                "deliverables": [], "approach": "", "milestones": [], "rounds_included": 2,
                "out_of_scope": [], "est_effort": "", "approved_by_client": False,
                "path": os.path.join(project_dir, "scope.md") if resolved_tier in ("project", "retainer") else "",
            },
            "stage_2_output": {"copy_block": "", "humanizer_applied": False, "brand_voice_verified": False},
            "stage_2_5_strategy_output": {
                "concept_summary": "", "draft_visual_path": "", "presented_at": "",
                "client_verdict": "pending", "revision_notes": "",
            },
            "stage_3_output": {"visual_paths": [], "low_res_draft": False, "final_rendered": False},
            "stage_4_output": {
                "image_critique_score": 0, "design_lint_verdict": "pending", "brand_check_score": 0,
                "critic_scores": {}, "gate_verdict": "pending", "review_notes": [],
            },
        },
        "artifacts": {"generated_files": [], "current_version": 0},
        "feedback": {"human_interventions": [], "structured_feedback": {"likes": [], "changes": [], "direction_changes": []}},
        "cost_tracking": {
            "api_calls": 0, "estimated_cost_usd": 0.0,
            "model_breakdown": {
                "role_reasoning_copy": 0, "role_fast_bulk": 0, "role_image_draft": 0,
                "role_image_hero": 0, "role_video": 0, "role_vision_review": 0, "role_web_build": 0,
            },
        },
    }
    path = os.path.join(project_dir, "state.json")
    with open(path, "w") as f:
        json.dump(state, f, indent=2)
    print(f"✅ Project '{name}' created (ID: {project_id}, tier: {resolved_tier})")
    if resolved_tier in ("project", "retainer"):
        print(f"   ⚠ {resolved_tier.title()} tier — write scope.md before Stage 1 completes (SCOPE gate).")
    return project_id


def write_scope_md(project_id, deliverables, approach, milestones, rounds=2, out_of_scope=None, est_effort=""):
    project_dir = os.path.join(WORKSPACE, "projects", project_id)
    state_path = os.path.join(project_dir, "state.json")
    with open(state_path) as f:
        state = json.load(f)

    scope_md = f"""🗂 SCOPE — {state['project']['name']}

**Deliverables:**
{chr(10).join(f'- {d}' for d in deliverables)}

**Approach:** {approach}

**Milestones:**
{chr(10).join(f'- {m}' for m in milestones)}

**Rounds:** {rounds} revision rounds included per deliverable

**Out of scope:**
{chr(10).join(f'- {o}' for o in (out_of_scope or []))}

**Est. effort:** {est_effort}
"""
    scope_path = os.path.join(project_dir, "scope.md")
    with open(scope_path, "w") as f:
        f.write(scope_md)

    state["state"]["scope_statement"] = {
        "deliverables": deliverables, "approach": approach, "milestones": milestones,
        "rounds_included": rounds, "out_of_scope": out_of_scope or [], "est_effort": est_effort,
        "approved_by_client": False, "path": scope_path,
    }
    with open(state_path, "w") as f:
        json.dump(state, f, indent=2)
    print(f"✅ scope.md written to {scope_path} — awaiting client approval (SCOPE gate)")
    return scope_path


def approve_scope_gate(project_id):
    _set_gate(project_id, "scope_gate_complete", scope_approved=True)


def approve_strategy_gate(project_id, verdict="approved", notes=""):
    project_dir = os.path.join(WORKSPACE, "projects", project_id)
    state_path = os.path.join(project_dir, "state.json")
    with open(state_path) as f:
        state = json.load(f)
    state["state"]["stage_2_5_strategy_output"]["client_verdict"] = verdict
    state["state"]["stage_2_5_strategy_output"]["revision_notes"] = notes
    if verdict == "approved":
        state["state"]["pipeline_progress"]["stage_2_5_strategy_gate_complete"] = True
        print(f"✅ Strategy gate APPROVED for {project_id} — Stage 3 (production) may proceed")
    else:
        print(f"🔄 Strategy gate REVISE requested for {project_id}: {notes}")
    with open(state_path, "w") as f:
        json.dump(state, f, indent=2)


def _set_gate(project_id, gate_key, scope_approved=False):
    project_dir = os.path.join(WORKSPACE, "projects", project_id)
    state_path = os.path.join(project_dir, "state.json")
    with open(state_path) as f:
        state = json.load(f)
    state["state"]["pipeline_progress"][gate_key] = True
    if scope_approved:
        state["state"]["scope_statement"]["approved_by_client"] = True
    with open(state_path, "w") as f:
        json.dump(state, f, indent=2)
    print(f"✅ {gate_key} set for {project_id}")


def increment_revision_round(project_id):
    project_dir = os.path.join(WORKSPACE, "projects", project_id)
    state_path = os.path.join(project_dir, "state.json")
    with open(state_path) as f:
        state = json.load(f)
    state["project"]["revision_round"] += 1
    included = state["project"]["revision_rounds_included"]
    round_n = state["project"]["revision_round"]
    with open(state_path, "w") as f:
        json.dump(state, f, indent=2)
    if round_n > included:
        print(f"📝 Revision round {round_n} (round {round_n - included} beyond the {included} included — named per policy)")
    else:
        print(f"📝 Revision round {round_n} of {included} included")
    return round_n


def log_feedback(project_id, stage, comment, action="correction"):
    """Record a human intervention in state.json AND the per-engagement feedback file.
    
    Writes to both locations:
    - state.json → feedback.human_interventions[] (in-memory, survives pipeline state reads)
    - ~/agency_workspace/feedback/<project-id>.json (on-disk, read by Stage 0 of future engagements)
    """
    project_dir = os.path.join(WORKSPACE, "projects", project_id)
    state_path = os.path.join(project_dir, "state.json")
    with open(state_path) as f:
        state = json.load(f)
    
    now = datetime.now(timezone.utc).isoformat() + "Z"
    intervention = {
        "stage": stage,
        "comment": comment,
        "timestamp": now,
        "action": action,
    }
    state["feedback"]["human_interventions"].append(intervention)
    with open(state_path, "w") as f:
        json.dump(state, f, indent=2)
    
    # Write/append to per-engagement feedback file
    feedback_dir = os.path.join(WORKSPACE, "feedback")
    os.makedirs(feedback_dir, exist_ok=True)
    feedback_path = os.path.join(feedback_dir, f"{project_id}.json")
    if os.path.exists(feedback_path):
        with open(feedback_path) as f:
            fb = json.load(f)
    else:
        fb = {"project_id": project_id, "interventions": []}
    fb["interventions"].append(intervention)
    with open(feedback_path, "w") as f:
        json.dump(fb, f, indent=2)
    
    print(f"📝 Feedback logged: {action} at stage {stage} → {feedback_path}")
    return feedback_path


def list_projects():
    projects_dir = os.path.join(WORKSPACE, "projects")
    if not os.path.exists(projects_dir):
        return []
    projects = []
    for pid in os.listdir(projects_dir):
        sp = os.path.join(projects_dir, pid, "state.json")
        if os.path.exists(sp):
            with open(sp) as f:
                s = json.load(f)
            projects.append({
                "id": pid, "name": s["project"]["name"], "brand": s["project"]["brand"],
                "status": s["project"]["status"], "stage": s["project"]["current_stage"],
                "tier": s.get("engagement", {}).get("tier", "unknown"),
            })
    return projects


if __name__ == "__main__":
    if len(sys.argv) >= 6 and sys.argv[1] == "init":
        # Parse optional flags: init <name> <brand> <brief> <fmt> [--project] [--tier <tier>] [--audience <audience>]
        args = sys.argv[1:]
        name_idx = args.index("init") + 1 if "init" in args else -1
        name, brand, brief, fmt_ = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
        audience = ""
        tier = None
        is_multi_asset = False
        # Parse optional flags from position 6 onward
        extra = sys.argv[6:]
        i = 0
        while i < len(extra):
            if extra[i] == "--project":
                tier = "project"
            elif extra[i] == "--tier" and i + 1 < len(extra):
                tier = extra[i + 1]
                i += 1
            elif extra[i] == "--multi-asset":
                is_multi_asset = True
            elif extra[i] == "--audience" and i + 1 < len(extra):
                audience = extra[i + 1]
                i += 1
            i += 1
        init_project(name, brand, brief, fmt_, audience=audience, tier=tier, is_multi_asset=is_multi_asset)
    elif sys.argv[1] == "list":
        for p in list_projects():
            print(f"  [{p['id']}] {p['name']} — {p['brand']} — {p['tier']} — {p['status']} (Stage {p['stage']})")
    elif sys.argv[1] == "approve-scope" and len(sys.argv) >= 3:
        approve_scope_gate(sys.argv[2])
    elif sys.argv[1] == "approve-strategy" and len(sys.argv) >= 3:
        approve_strategy_gate(sys.argv[2], verdict=sys.argv[3] if len(sys.argv) > 3 else "approved")
    elif sys.argv[1] == "revision" and len(sys.argv) >= 3:
        increment_revision_round(sys.argv[2])
    elif sys.argv[1] == "feedback" and len(sys.argv) >= 5:
        project_id, stage, comment = sys.argv[2], float(sys.argv[3]), sys.argv[4]
        action = "correction"
        extra = sys.argv[5:]
        i = 0
        while i < len(extra):
            if extra[i] == "--action" and i + 1 < len(extra):
                action = extra[i + 1]
                i += 1
            i += 1
        log_feedback(project_id, stage, comment, action=action)
    else:
        print("Usage: state_manager.py init|list|approve-scope|approve-strategy|revision|feedback ...")
        print("  init <name> <brand> <brief> <fmt> [--project] [--tier <tier>] [--multi-asset] [--audience <audience>]")
        print("  feedback <project-id> <stage> <comment> [--action override|correction|approval]")
