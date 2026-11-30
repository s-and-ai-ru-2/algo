#!/usr/bin/env python3
"""
Verification check for R61-T039: Swift Merge Sort Resource Behavior & Boundary Cases
Extracts the Swift snippet directly from docs/languages/swift/merge-sort.md,
executes it with the swift runtime, and asserts expected results.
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
DOC_PATH = REPO_ROOT / "docs" / "languages" / "swift" / "merge-sort.md"
WORK_DIR = REPO_ROOT / "work" / "R61-T039"
RESULTS_PATH = WORK_DIR / "results.json"

EXPECTED_OUTPUT_LINES = [
    "Worked Example Input: [12, 11, 13, 5, 6, 7]",
    "Worked Example Output: [5, 6, 7, 11, 12, 13]",
    "Boundary Empty Input: []",
    "Boundary Empty Output: []",
    "Boundary Single Input: [42]",
    "Boundary Single Output: [42]",
    "Duplicates Input: [5, 2, 5, 1]",
    "Duplicates Output: [1, 2, 5, 5]",
]


def extract_swift_block(markdown_text: str) -> str:
    """Extracts the Swift implementation block from the markdown."""
    pattern = r"## Implementation in Swift\s+.*?```swift\n(.*?)\n```"
    match = re.search(pattern, markdown_text, re.DOTALL)
    if not match:
        raise ValueError("Could not find Swift code block under '## Implementation in Swift'.")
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

    swift_bin = shutil.which("swift")
    if swift_bin:
        res = subprocess.run([swift_bin, "--version"], capture_output=True, text=True)
        if res.returncode == 0:
            versions["swift"] = res.stdout.strip().splitlines()[0]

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
    parser = argparse.ArgumentParser(description="Check Swift merge-sort documentation example")
    parser.add_argument(
        "--simulate-wrong-output",
        action="store_true",
        help="Simulate wrong output to test that checker fails non-zero",
    )
    args = parser.parse_args()

    if not DOC_PATH.exists():
        raise FileNotFoundError(f"Document not found at {DOC_PATH}")

    markdown_text = DOC_PATH.read_text(encoding="utf-8")
    swift_code = extract_swift_block(markdown_text)
    doc_expected_lines = extract_expected_output_block(markdown_text)

    swift_bin = shutil.which("swift")
    if not swift_bin:
        raise RuntimeError("No 'swift' compiler found on PATH.")

    # Execute the extracted Swift code using a temporary module cache in /tmp
    cache_dir = Path("/tmp/clang-module-cache")
    cache_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        script_path = Path(tmpdir) / "merge_sort_example.swift"
        script_path.write_text(swift_code, encoding="utf-8")
        proc = run_cmd([
            swift_bin,
            "-module-cache-path",
            str(cache_dir),
            str(script_path),
        ])

    actual_lines = [line.strip() for line in proc.stdout.strip().splitlines() if line.strip()]

    if args.simulate_wrong_output:
        actual_lines = [
            line.replace("[5, 6, 7, 11, 12, 13]", "[13, 12, 11, 7, 6, 5]")
            if "Worked Example Output" in line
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
            "worked_example": [12, 11, 13, 5, 6, 7],
            "boundary_empty": [],
            "boundary_single": [42],
            "boundary_duplicates": [5, 2, 5, 1],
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
