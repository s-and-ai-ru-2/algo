#!/usr/bin/env python3
"""Execute the Python implementation published in PriorityScheduling.md."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/extra/algorithms/Scheduling Algorithms/PriorityScheduling.md"


def read_published_code() -> str:
    text = ARTICLE.read_text(encoding="utf-8")
    section = text.split("## Code Implementation in Python", 1)[1]
    match = re.search(r"```python\s*\n(.*?)\n```", section, re.DOTALL)
    if not match:
        raise AssertionError("Could not find the published Python implementation block")
    return match.group(1) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--original-waiting",
        default="[0, 1, 11, 13]",
        help="Expected original waiting times (used to verify assertions fail on bad expectations)",
    )
    args = parser.parse_args()

    try:
        code = read_published_code()
        with tempfile.TemporaryDirectory(prefix="r61-t032-") as temp_dir:
            script = Path(temp_dir) / "published_example.py"
            script.write_text(code, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(script)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
        if result.returncode != 0:
            sys.stderr.write(result.stdout)
            sys.stderr.write(result.stderr)
            print(f"FAIL: published Python example exited {result.returncode}", file=sys.stderr)
            return result.returncode or 1

        print(result.stdout, end="")
        records: dict[str, dict[str, str]] = {}
        for line in result.stdout.splitlines():
            match = re.fullmatch(r"(original|boundary|tie) (execution order|waiting times|turnaround times|average waiting time|average turnaround time) = (.+)", line)
            if match:
                records.setdefault(match.group(1), {})[match.group(2)] = match.group(3)

        expected = {
            "original": {
                "execution order": "[2, 1, 3, 4]",
                "waiting times": args.original_waiting,
                "turnaround times": "[1, 11, 13, 14]",
                "average waiting time": "6.25",
                "average turnaround time": "9.75",
            },
            "boundary": {
                "execution order": "[1]",
                "waiting times": "[0]",
                "turnaround times": "[5]",
                "average waiting time": "0.0",
                "average turnaround time": "5.0",
            },
            "tie": {
                "execution order": "[3, 9]",
                "waiting times": "[0, 2]",
                "turnaround times": "[2, 3]",
                "average waiting time": "1.0",
                "average turnaround time": "2.5",
            },
        }
        if records != expected:
            raise AssertionError(f"Published results differ from expected values.\nExpected: {expected}\nActual:   {records}")

        print("PASS: published original, single-process boundary, and equal-priority examples match all expected results")
        print("PASS: equal priorities are ordered by process ID")
        return 0
    except (OSError, IndexError, AssertionError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
