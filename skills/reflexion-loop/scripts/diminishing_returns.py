#!/usr/bin/env python3
"""
Diminishing Returns Detector — Reflexion Loop v2

Reads JSON from stdin: [{"iteration": 1, "score": 6.2}, ...]
Optionally accepts --target, --min-delta, --max-iterations, --token-budget args.

Outputs JSON: stop decision + delta analysis + oscillation detection.

Stop conditions (checked in order):
1. Latest score >= target (default 8.0)
2. Score improvement < min_delta for 2 consecutive iterations (plateau)
3. Max iterations reached (default 5)
4. Token budget exceeded (default 10000)
5. Quality oscillation detected (alternating up/down over 3+ iterations)
"""

import argparse
import json
import sys

DEFAULT_TARGET = 8.0
DEFAULT_MIN_DELTA = 0.5
DEFAULT_MAX_ITERATIONS = 5
DEFAULT_TOKEN_BUDGET = 10000


def detect_oscillation(scores: list[dict]) -> tuple[bool, float]:
    """Detect quality oscillation: alternating up/down pattern over 3+ iterations.

    Returns (is_oscillating, oscillation_magnitude).
    Oscillation is when the direction of change flips 2+ times (3 sign changes).
    """
    if len(scores) < 4:
        return False, 0.0

    scores_list = [s["score"] for s in scores]
    deltas = [scores_list[i] - scores_list[i - 1] for i in range(1, len(scores_list))]

    # Count sign changes (direction flips)
    sign_changes = 0
    prev_sign = None
    for d in deltas:
        if d == 0:
            continue  # no change = no direction
        curr_sign = 1 if d > 0 else -1
        if prev_sign is not None and curr_sign != prev_sign:
            sign_changes += 1
        prev_sign = curr_sign

    # 2+ sign changes over the full sequence = oscillation
    if sign_changes >= 2:
        magnitude = round(max(deltas) - min(deltas) if deltas else 0, 2)
        return True, magnitude

    return False, 0.0


def analyze(scores: list[dict], target: float = DEFAULT_TARGET,
            min_delta: float = DEFAULT_MIN_DELTA,
            max_iterations: int = DEFAULT_MAX_ITERATIONS,
            token_budget: int = DEFAULT_TOKEN_BUDGET,
            tokens_used: int = 0) -> dict:
    """Analyze score history and return stop decision."""
    if not scores:
        return {"stop": False, "reason": "no_data", "error": "No scores provided"}

    iterations = len(scores)
    latest = scores[-1]["score"]

    # Calculate deltas between consecutive iterations
    deltas = []
    for i in range(1, len(scores)):
        deltas.append(round(scores[i]["score"] - scores[i - 1]["score"], 2))

    # Stop condition 1: Score reached
    if latest >= target:
        return {
            "stop": True,
            "reason": "score_reached",
            "best_iteration": scores[-1]["iteration"],
            "best_score": latest,
            "iterations": iterations,
            "deltas": deltas,
            "plateau_detected": False,
            "oscillation_detected": False,
            "target": target,
            "tokens_used": tokens_used,
        }

    # Stop condition 4: Token budget exceeded
    if tokens_used >= token_budget:
        return {
            "stop": True,
            "reason": "token_budget_exceeded",
            "best_iteration": scores[-1]["iteration"],
            "best_score": latest,
            "iterations": iterations,
            "deltas": deltas,
            "plateau_detected": False,
            "oscillation_detected": False,
            "token_budget": token_budget,
            "tokens_used": tokens_used,
        }

    # Stop condition 2: Diminishing returns (2 consecutive small deltas)
    if len(deltas) >= 2 and deltas[-1] < min_delta and deltas[-2] < min_delta:
        return {
            "stop": True,
            "reason": "diminishing_returns",
            "best_iteration": scores[-1]["iteration"],
            "best_score": latest,
            "iterations": iterations,
            "deltas": deltas,
            "plateau_detected": True,
            "oscillation_detected": False,
            "min_delta": min_delta,
            "tokens_used": tokens_used,
        }

    # Stop condition 5: Quality oscillation
    is_oscillating, osc_magnitude = detect_oscillation(scores)
    if is_oscillating:
        return {
            "stop": True,
            "reason": "oscillation_detected",
            "best_iteration": scores[-1]["iteration"],
            "best_score": latest,
            "iterations": iterations,
            "deltas": deltas,
            "plateau_detected": False,
            "oscillation_detected": True,
            "oscillation_magnitude": osc_magnitude,
            "tokens_used": tokens_used,
        }

    # Stop condition 3: Max iterations
    if iterations >= max_iterations:
        return {
            "stop": True,
            "reason": "max_iterations",
            "best_iteration": scores[-1]["iteration"],
            "best_score": latest,
            "iterations": iterations,
            "deltas": deltas,
            "plateau_detected": False,
            "oscillation_detected": False,
            "max_iterations": max_iterations,
            "tokens_used": tokens_used,
        }

    # Continue
    return {
        "stop": False,
        "reason": "continue",
        "best_iteration": scores[-1]["iteration"],
        "best_score": latest,
        "iterations": iterations,
        "deltas": deltas,
        "plateau_detected": False,
        "oscillation_detected": False,
        "gap_to_target": round(target - latest, 2),
        "latest_delta": deltas[-1] if deltas else None,
        "tokens_used": tokens_used,
    }


def main():
    parser = argparse.ArgumentParser(description="Reflexion Loop stop condition analyzer")
    parser.add_argument("--target", type=float, default=DEFAULT_TARGET,
                        help=f"Target score to stop at (default: {DEFAULT_TARGET})")
    parser.add_argument("--min-delta", type=float, default=DEFAULT_MIN_DELTA,
                        help=f"Minimum score improvement to continue (default: {DEFAULT_MIN_DELTA})")
    parser.add_argument("--max-iterations", type=int, default=DEFAULT_MAX_ITERATIONS,
                        help=f"Maximum iterations before force-stop (default: {DEFAULT_MAX_ITERATIONS})")
    parser.add_argument("--token-budget", type=int, default=DEFAULT_TOKEN_BUDGET,
                        help=f"Token budget cap (default: {DEFAULT_TOKEN_BUDGET})")
    parser.add_argument("--tokens-used", type=int, default=0,
                        help="Cumulative tokens used so far (default: 0)")
    args = parser.parse_args()

    try:
        raw = sys.stdin.read().strip()
        if not raw:
            print(json.dumps({"stop": False, "reason": "no_input", "error": "Empty stdin"}))
            sys.exit(1)

        data = json.loads(raw)
        if not isinstance(data, list):
            print(json.dumps({"stop": False, "reason": "bad_format", "error": "Expected JSON array"}))
            sys.exit(1)

        result = analyze(
            data,
            target=args.target,
            min_delta=args.min_delta,
            max_iterations=args.max_iterations,
            token_budget=args.token_budget,
            tokens_used=args.tokens_used,
        )
        print(json.dumps(result, indent=2))

    except json.JSONDecodeError as e:
        print(json.dumps({"stop": False, "reason": "parse_error", "error": str(e)}))
        sys.exit(1)


if __name__ == "__main__":
    main()
