#!/usr/bin/env python3
"""Generate the site's six-run seed dataset from the canonical CSV receipts."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASKS = {"backend-zero-boundary": "backend", "game-2048": "game"}
VARIANTS = {"no_skill": "control", "full_skill": "full", "lean_skill": "lean"}
VERSIONS = {"no_skill": "none", "full_skill": "v0.2.0", "lean_skill": "v0.4.0"}


def build_data(source: Path) -> dict:
    tasks: dict = {name: {} for name in TASKS.values()}
    corrections = 0
    with source.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            task, variant = TASKS[row["task_id"]], VARIANTS[row["variant"]]
            if variant in tasks[task]:
                raise ValueError("Duplicate seed task/variant; publish repetitions separately")
            if row["skill_version"] != VERSIONS[row["variant"]] or row["model"] != "gpt-5.6-sol":
                raise ValueError("Seed model/version changed; publish a separate dataset")
            metrics = {}
            for source_key, key in (("total_tokens", "tokens"), ("elapsed_seconds", "seconds"), ("retries", "retries")):
                value = int(row[source_key])
                if value < 0 or (key != "retries" and value == 0):
                    raise ValueError(f"Invalid {source_key}")
                metrics[key] = value
            if row["accepted"] not in {"true", "false"}:
                raise ValueError("Invalid accepted flag")
            metrics["accepted"] = row["accepted"] == "true"
            count = int(row["human_corrections"])
            if count < 0:
                raise ValueError("Invalid human_corrections")
            corrections += count
            tasks[task][variant] = metrics
    if any(set(variants) != set(VARIANTS.values()) for variants in tasks.values()):
        raise ValueError("Expected all three variants for both seed tasks")
    runs = [run for variants in tasks.values() for run in variants.values()]
    return {"tasks": tasks, "summary": {"runs": len(runs), "accepted": sum(run["accepted"] for run in runs),
                                      "tasks": len(tasks), "humanCorrections": corrections}}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "examples/measurements/engineering-loop-runs.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "site/app/benchmark-data.json")
    parser.add_argument("--check", action="store_true", help="Fail if the committed dataset differs")
    args = parser.parse_args()
    try:
        expected = json.dumps(build_data(args.source), indent=2) + "\n"
        if args.check:
            if not args.output.is_file() or args.output.read_text(encoding="utf-8") != expected:
                parser.exit(1, "Benchmark data is stale; run python3 scripts/build_benchmark_data.py\n")
        else:
            args.output.write_text(expected, encoding="utf-8")
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Invalid benchmark source: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
