#!/usr/bin/env python3
"""
Verification check for R61-T038: Manacher's Algorithm Failure Cases & Limitations
Extracts the Python snippet directly from docs/extra/string-algorithms/manachers-algorithm.md,
executes it with the python runtime, and asserts expected results.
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
DOC_PATH = REPO_ROOT / "docs" / "extra" / "string-algorithms" / "manachers-algorithm.md"
WORK_DIR = REPO_ROOT / "work" / "R61-T038"
RESULTS_PATH = WORK_DIR / "results.json"

EXPECTED_OUTPUT_LINES = [
    "Input: 'babad' -> Longest Palindrome: 'bab'",
    "Boundary Empty: '' -> Longest Palindrome: ''",
    "Boundary Single: 'a' -> Longest Palindrome: 'a'",
    "Even Palindrome: 'cbbd' -> Longest Palindrome: 'bb'",
    "Unsupported Case: 'a#b#a' -> Error: Input string contains reserved delimiter or sentinel characters.",
]


def extract_python_block(markdown_text: str) -> str:
    """Extracts the Python implementation block under '## Python Implementation'."""
    pattern = r"## Python Implementation\s+```python\n(.*?)\n```"
    match = re.search(pattern, markdown_text, re.DOTALL)
    if not match:
        raise ValueError("Could not find '## Python Implementation' code block in markdown.")
    return match.group(1)


def extract_expected_output_block(markdown_text: str) -> list:
    """Extracts the expected output lines from the markdown under '##### Output:'."""
    pattern = r"##### Output:\s+```(?:text)?\n(.*?)\n```"
    match = re.search(pattern, markdown_text, re.DOTALL)
    if not match:
        raise ValueError("Could not find '##### Output:' block in markdown.")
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


def main():
    parser = argparse.ArgumentParser(description="Check manachers-algorithm Python documentation example")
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

    # Execute the extracted python code
    with tempfile.TemporaryDirectory() as tmpdir:
        script_path = Path(tmpdir) / "manacher_example.py"
        script_path.write_text(python_code, encoding="utf-8")
        proc = run_cmd([sys.executable, str(script_path)])

    actual_lines = [line.strip() for line in proc.stdout.strip().splitlines() if line.strip()]

    if args.simulate_wrong_output:
        actual_lines = [
            line.replace("Longest Palindrome: 'bab'", "Longest Palindrome: 'wrong'")
            if "babad" in line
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

    tool_versions = collect_tool_versions()
    report = {
        "document": str(DOC_PATH.relative_to(REPO_ROOT)),
        "tool_versions": tool_versions,
        "inputs": {
            "worked_example": "babad",
            "boundary_empty": "",
            "boundary_single": "a",
            "even_palindrome": "cbbd",
            "unsupported_case": "a#b#a",
        },
        "expected": {
            "output_lines": EXPECTED_OUTPUT_LINES,
        },
        "actual": {
            "output_lines": actual_lines,
        },
        "doc_expected_block_matches": True,
        "passed": True,
    }

    WORK_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: Extracted, executed, and verified {DOC_PATH.relative_to(REPO_ROOT)}")
    print(f"Saved verification results to {RESULTS_PATH.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
