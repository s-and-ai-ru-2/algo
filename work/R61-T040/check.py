#!/usr/bin/env python3
"""
Verification check for R61-T040: Earliest Deadline First Scheduling Mutation-Tested Example
Extracts the Python snippet directly from docs/extra/algorithms/Scheduling Algorithms/EarliestDeadlineFirst.md,
executes it with python3, asserts expected results, and tests mutation sensitivity against regressions.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DOC_PATH = REPO_ROOT / "docs" / "extra" / "algorithms" / "Scheduling Algorithms" / "EarliestDeadlineFirst.md"
WORK_DIR = REPO_ROOT / "work" / "R61-T040"
RESULTS_PATH = WORK_DIR / "results.json"

EXPECTED_OUTPUT_LINES = [
    "Process ID\tBurst Time\tDeadline\tWaiting Time\tTurnaround Time",
    "2\t\t2\t\t2\t\t0\t\t2",
    "3\t\t1\t\t3\t\t2\t\t3",
    "1\t\t3\t\t4\t\t3\t\t6",
    "Average waiting time = 1.67",
    "Average turnaround time = 3.67",
    "Boundary Single: Wait = [0], Turnaround = [5]",
    "Boundary Empty: Wait = [], Turnaround = []",
]


def extract_python_block(markdown_text: str) -> str:
    """Extracts the Python implementation block under '## Code Implementation in Python'."""
    pattern = r"## Code Implementation in Python\s+.*?```python\n(.*?)\n```"
    match = re.search(pattern, markdown_text, re.DOTALL)
    if not match:
        raise ValueError("Could not find Python code block under '## Code Implementation in Python'.")
    return match.group(1)


def extract_expected_output_block(markdown_text: str) -> list:
    """Extracts the expected output lines from the markdown under '## Example Output'."""
    pattern = r"## Example Output\s+.*?```(?:text|bash)?\n(.*?)\n```"
    match = re.search(pattern, markdown_text, re.DOTALL)
    if not match:
        raise ValueError("Could not find expected output block under '## Example Output'.")
    lines = [line.strip() for line in match.group(1).strip().splitlines() if line.strip()]
    return lines


def run_cmd(cmd: list) -> subprocess.CompletedProcess:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        print(f"Command failed: {' '.join(cmd)}", file=sys.stderr)
        print(f"Stdout:\n{proc.stdout}", file=sys.stderr)
        print(f"Stderr:\n{proc.stderr}", file=sys.stderr)
        raise RuntimeError(f"Subprocess returned non-zero exit code {proc.returncode}")
    return proc


def collect_tool_versions() -> dict:
    versions = {}
    versions["python3"] = sys.version.split()[0]

    node_bin = shutil.which("node")
    if node_bin:
        res = subprocess.run([node_bin, "--version"], capture_output=True, text=True)
        if res.returncode == 0:
            versions["node"] = res.stdout.strip()

    npm_bin = shutil.which("npm")
    if npm_bin:
        res = subprocess.run([npm_bin, "--version"], capture_output=True, text=True)
        if res.returncode == 0:
            versions["npm"] = res.stdout.strip()

    return versions


def test_mutant_distinguishability(original_code: str) -> dict:
    """
    Creates a temporary one-operation mutant replacing:
    wait_times[i] = processes[i - 1][1] + wait_times[i - 1]
    with:
    wait_times[i] = processes[i][1] + wait_times[i - 1]
    and asserts that the test distinguishes it from the correct implementation.
    """
    target = "wait_times[i] = processes[i - 1][1] + wait_times[i - 1]"
    mutant_op = "wait_times[i] = processes[i][1] + wait_times[i - 1]"
    if target not in original_code:
        raise ValueError(f"Mutation target string not found in original code: {target}")

    mutant_code = original_code.replace(target, mutant_op, 1)

    with tempfile.TemporaryDirectory() as tmpdir:
        mutant_path = Path(tmpdir) / "mutant.py"
        mutant_path.write_text(mutant_code, encoding="utf-8")
        mutant_proc = run_cmd([sys.executable, str(mutant_path)])

    mutant_lines = [line.strip() for line in mutant_proc.stdout.strip().splitlines() if line.strip()]

    # The mutant MUST produce an incorrect result that does NOT match expected output
    if mutant_lines == EXPECTED_OUTPUT_LINES:
        raise AssertionError("Mutation failed: mutant output unexpectedly matched correct output!")

    # Specifically check the corrupted waiting time (processes[1] wait time becomes 1 instead of 2)
    mutant_has_corrupted_wait = any("3\t\t1\t\t3\t\t1\t\t2" in line for line in mutant_lines)

    return {
        "mutation_target": target,
        "mutant_operation": mutant_op,
        "mutant_caught": mutant_lines != EXPECTED_OUTPUT_LINES,
        "mutant_produced_corrupted_wait": mutant_has_corrupted_wait,
    }


def main():
    parser = argparse.ArgumentParser(description="Check EarliestDeadlineFirst Python documentation example")
    parser.add_argument(
        "--simulate-wrong-output",
        action="store_true",
        help="Simulate wrong output to test that checker fails non-zero",
    )
    args = parser.parse_args()

    if not DOC_PATH.exists():
        raise FileNotFoundError(f"Document not found at {DOC_PATH}")

    markdown_text = DOC_PATH.read_text(encoding="utf-8")
    python_code = extract_python_block(markdown_text)
    doc_expected_lines = extract_expected_output_block(markdown_text)

    # 1. Execute the extracted python code
    with tempfile.TemporaryDirectory() as tmpdir:
        script_path = Path(tmpdir) / "edf_example.py"
        script_path.write_text(python_code, encoding="utf-8")
        proc = run_cmd([sys.executable, str(script_path)])

    actual_lines = [line.strip() for line in proc.stdout.strip().splitlines() if line.strip()]

    if args.simulate_wrong_output:
        actual_lines = [
            line.replace("Average waiting time = 1.67", "Average waiting time = 9.99")
            if "Average waiting time" in line
            else line
            for line in actual_lines
        ]

    # Verify against expected lines
    if doc_expected_lines != EXPECTED_OUTPUT_LINES:
        raise AssertionError(
            f"Doc output block mismatch!\nExpected: {EXPECTED_OUTPUT_LINES}\nDoc: {doc_expected_lines}"
        )

    if actual_lines != EXPECTED_OUTPUT_LINES:
        raise AssertionError(
            f"Execution output mismatch!\nExpected: {EXPECTED_OUTPUT_LINES}\nActual: {actual_lines}"
        )

    # 2. Run mutation test to ensure the example is protected against regression
    mutation_result = test_mutant_distinguishability(python_code)

    tool_versions = collect_tool_versions()
    report = {
        "document": str(DOC_PATH.relative_to(REPO_ROOT)),
        "tool_versions": tool_versions,
        "inputs": {
            "worked_example_processes": [(1, 3, 4), (2, 2, 2), (3, 1, 3)],
            "boundary_single_process": [(1, 5, 10)],
            "boundary_empty_process": [],
        },
        "expected": {
            "output_lines": EXPECTED_OUTPUT_LINES,
        },
        "actual": {
            "output_lines": actual_lines,
        },
        "mutation_test": mutation_result,
        "doc_expected_block_matches": True,
        "passed": True,
    }

    WORK_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: Extracted, executed, mutation-tested, and verified {DOC_PATH.relative_to(REPO_ROOT)}")
    print(f"Mutation test caught: {mutation_result['mutant_caught']}")
    print(f"Saved verification results to {RESULTS_PATH.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
