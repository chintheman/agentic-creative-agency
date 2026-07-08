#!/usr/bin/env python3
"""
Quality Curve Plotter — Reflexion Loop

Reads JSON from stdin: [{"iteration": 1, "score": 6.2}, ...]
Generates a quality-over-iterations chart with plateau detection.

Output: PNG file (specified via --output) or ASCII plot to stdout.
"""

import argparse
import json
import sys


def ascii_plot(scores: list[dict], target: float) -> str:
    """Generate a compact ASCII quality curve."""
    if not scores:
        return "No data."

    lines = []
    lines.append("")
    lines.append("  Quality Curve — Reflexion Loop")
    lines.append("  " + "─" * 40)
    lines.append(f"  {'Iter':<6} {'Score':<7} {'Δ':<7} {'Bar':<20}")
    lines.append("  " + "─" * 40)

    prev = None
    for s in scores:
        it = s["iteration"]
        sc = s["score"]
        delta = ""
        if prev is not None:
            d = round(sc - prev, 2)
            sign = "+" if d >= 0 else ""
            delta = f"{sign}{d}"
        prev = sc

        bar_len = int(sc * 2)  # 0-10 → 0-20 chars
        bar = "█" * bar_len + "░" * (20 - bar_len)

        marker = ""
        if sc >= target:
            marker = " ✓"

        lines.append(f"  {it:<6} {sc:<7} {delta:<7} {bar}{marker}")

    lines.append("  " + "─" * 40)
    lines.append(f"  Target: {target}/10 | Best: {max(s['score'] for s in scores)}/10")
    lines.append("")

    return "\n".join(lines)


def save_png(scores: list[dict], target: float, output_path: str):
    """Generate a matplotlib quality curve PNG."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed. Use --ascii for terminal output.", file=sys.stderr)
        sys.exit(1)

    iterations = [s["iteration"] for s in scores]
    values = [s["score"] for s in scores]

    fig, ax = plt.subplots(figsize=(8, 4))
    fig.patch.set_facecolor("#0A0A0A")
    ax.set_facecolor("#0A0A0A")

    # Plot line + points
    ax.plot(iterations, values, color="#00FFCC", linewidth=2, marker="o", markersize=8, zorder=3)

    # Target line
    ax.axhline(y=target, color="#FF6B6B", linestyle="--", linewidth=1, alpha=0.6, label=f"Target ({target})")

    # Fill area under curve
    ax.fill_between(iterations, values, alpha=0.1, color="#00FFCC")

    # Plateau zone shading for last 2 points if plateau detected
    if len(values) >= 2:
        deltas = [values[i] - values[i - 1] for i in range(1, len(values))]
        if len(deltas) >= 2 and deltas[-1] < 0.5 and deltas[-2] < 0.5:
            ax.axvspan(iterations[-2] - 0.3, iterations[-1] + 0.3, alpha=0.15, color="#FF6B6B", label="Plateau")

    ax.set_xlabel("Iteration", color="#888888", fontsize=11)
    ax.set_ylabel("Quality Score", color="#888888", fontsize=11)
    ax.set_title("Reflexion Loop — Quality Curve", color="#FFFFFF", fontsize=14, fontweight="bold", pad=15)
    ax.set_ylim(0, 10.5)
    ax.set_xlim(min(iterations) - 0.5, max(iterations) + 0.5)
    ax.set_xticks(iterations)
    ax.grid(axis="y", alpha=0.1, color="#FFFFFF")
    ax.tick_params(colors="#888888")
    ax.legend(loc="lower right", facecolor="#1A1A1A", edgecolor="#333333", labelcolor="#CCCCCC")

    for spine in ax.spines.values():
        spine.set_color("#333333")

    plt.tight_layout()
    plt.savefig(output_path, dpi=150, facecolor=fig.get_facecolor())
    plt.close()
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Quality Curve Plotter — Reflexion Loop")
    parser.add_argument("--output", "-o", help="Output PNG path. Omit for ASCII plot.")
    parser.add_argument("--target", "-t", type=float, default=8.0, help="Target score line (default 8.0)")
    parser.add_argument("--ascii", "-a", action="store_true", help="Force ASCII output even with --output")
    args = parser.parse_args()

    try:
        raw = sys.stdin.read().strip()
        if not raw:
            print("Error: empty stdin", file=sys.stderr)
            sys.exit(1)
        data = json.loads(raw)
        if not isinstance(data, list):
            print("Error: expected JSON array", file=sys.stderr)
            sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.ascii or not args.output:
        print(ascii_plot(data, args.target))
    else:
        path = save_png(data, args.target, args.output)
        print(f"Saved: {path}")


if __name__ == "__main__":
    main()
