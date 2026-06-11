"""Evaluation-driven deployment: code only ships if it meets quality and cost bars."""
import argparse
import json
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="eval_results.json")
    ap.add_argument("--min-precision", type=float, default=0.75)
    ap.add_argument("--min-recall", type=float, default=0.65)
    ap.add_argument("--max-avg-cost", type=float, default=0.06)
    args = ap.parse_args()
    r = json.load(open(args.results))
    failures = []
    if r["precision"] < args.min_precision:
        failures.append(f"precision {r['precision']:.2f} < {args.min_precision}")
    if r["recall"] < args.min_recall:
        failures.append(f"recall {r['recall']:.2f} < {args.min_recall}")
    if r.get("avg_cost", 0) > args.max_avg_cost:
        failures.append(f"avg_cost {r['avg_cost']:.3f} > {args.max_avg_cost}")
    if failures:
        print("EVAL GATE FAILED:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("Eval gate passed.")


if __name__ == "__main__":
    main()
