#!/usr/bin/env python3
"""Log reflexion loop iterations to disk.

Persists the full iteration history so state survives context resets.
Logs written to ~/wiki/_system/reflexion-logs/<task-slug>-<timestamp>.json.

Usage:
    python3 log_iteration.py --task "my-post" --data '{"iterations": [...], "best_output": "...", "final_score": 8.1, "stop_reason": "score_reached"}'
    python3 log_iteration.py --task "my-post" --append '{"iteration": 4, "score": 8.0, "notes": "..."}'
    python3 log_iteration.py --task "my-post" --read
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

LOGS_DIR = Path.home() / "wiki" / "_system" / "reflexion-logs"
MAX_LOG_AGE_DAYS = 30


def ensure_dir():
    LOGS_DIR.mkdir(parents=True, exist_ok=True)


def get_log_path(task_slug: str) -> Path:
    """Get the log file path for a task. Returns the most recent one if multiple exist."""
    ensure_dir()
    pattern = f"{task_slug}-*.json"
    matches = sorted(LOGS_DIR.glob(pattern))
    if matches:
        return matches[-1]
    ts = datetime.now().strftime("%Y-%m-%d-%H%M")
    return LOGS_DIR / f"{task_slug}-{ts}.json"


def write_new(task_slug: str, data: dict):
    """Write a new log file for the task."""
    ensure_dir()
    ts = datetime.now().strftime("%Y-%m-%d-%H%M")
    path = LOGS_DIR / f"{task_slug}-{ts}.json"
    data["_written_at"] = datetime.now().isoformat()
    data["_task"] = task_slug
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Log written: {path}")
    return path


def append_iteration(task_slug: str, iteration_data: dict):
    """Append a new iteration to an existing log, or create one."""
    path = get_log_path(task_slug)
    if path.exists():
        with open(path) as f:
            data = json.load(f)
        data.setdefault("iterations", []).append(iteration_data)
        data["_updated_at"] = datetime.now().isoformat()
        data["iteration_count"] = len(data["iterations"])
        data["latest_score"] = iteration_data.get("score")
        with open(path, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Appended to: {path} (iteration {len(data['iterations'])})")
    else:
        data = {
            "_task": task_slug,
            "_written_at": datetime.now().isoformat(),
            "iterations": [iteration_data],
            "iteration_count": 1,
            "latest_score": iteration_data.get("score"),
        }
        with open(path, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Created: {path}")
    return path


def read_log(task_slug: str):
    """Read the most recent log for a task."""
    path = get_log_path(task_slug)
    if not path.exists() or not path.stat().st_size:
        print(json.dumps({"error": f"No log found for task '{task_slug}'"}))
        return

    with open(path) as f:
        data = json.load(f)

    print(json.dumps(data, indent=2))
    return data


def clean_old_logs():
    """Remove logs older than MAX_LOG_AGE_DAYS."""
    ensure_dir()
    now = datetime.now().timestamp()
    cleaned = 0
    for path in LOGS_DIR.iterdir():
        if path.suffix != ".json":
            continue
        age_days = (now - path.stat().st_mtime) / 86400
        if age_days > MAX_LOG_AGE_DAYS:
            path.unlink()
            cleaned += 1
    if cleaned:
        print(f"Cleaned {cleaned} old log(s)")


def main():
    parser = argparse.ArgumentParser(description="Manage reflexion loop iteration logs")
    parser.add_argument("--task", "-t", required=True, help="Task slug (e.g. linkedin-safr-post)")
    parser.add_argument("--data", "-d", help="JSON data for new log file")
    parser.add_argument("--append", "-a", help="JSON iteration data to append")
    parser.add_argument("--read", "-r", action="store_true", help="Read the most recent log")
    parser.add_argument("--clean", "-c", action="store_true", help="Clean logs older than 30 days")
    args = parser.parse_args()

    if args.clean:
        clean_old_logs()
        return

    if args.read:
        read_log(args.task)
        return

    if args.data:
        try:
            data = json.loads(args.data)
            write_new(args.task, data)
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in --data: {e}", file=sys.stderr)
            sys.exit(1)
        return

    if args.append:
        try:
            iteration_data = json.loads(args.append)
            append_iteration(args.task, iteration_data)
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in --append: {e}", file=sys.stderr)
            sys.exit(1)
        return

    parser.print_help()


if __name__ == "__main__":
    main()
