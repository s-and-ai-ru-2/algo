#!/usr/bin/env python3
"""Focused check for docs/extra/graphs/graph-reversal.md.

Extracts the published C++ implementation directly from the markdown source,
compiles and executes it with the local C++ toolchain, verifies the worked
example, its exact intermediate states, and the boundary example, and saves
verification evidence under work/R61-T036/.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DOC_PATH = REPO_ROOT / "docs" / "extra" / "graphs" / "graph-reversal.md"
WORK_DIR = Path(__file__).resolve().parent
RESULTS_PATH = WORK_DIR / "results.json"

EXPECTED_LINES = [
    "Worked example input: [[1, 2], [4], [4], [1, 2], [3]]",
    "Initial ans: [[], [], [], [], []]",
    "After source 0: [[], [0], [0], [], []]",
    "After source 1: [[], [0], [0], [], [1]]",
    "After source 2: [[], [0], [0], [], [1, 2]]",
    "After source 3: [[], [0, 3], [0, 3], [], [1, 2]]",
    "After source 4: [[], [0, 3], [0, 3], [4], [1, 2]]",
    "Worked example output: [[], [0, 3], [0, 3], [4], [1, 2]]",
    "Boundary example input: [[]]",
    "Boundary example output: [[]]",
]


def run_cmd(cmd, cwd=None):
    """Run a command and return its completed process, failing on non-zero exit."""
    proc = subprocess.run(
        cmd,
        cwd=cwd,
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"Command {' '.join(cmd)} failed with exit code {proc.returncode}\n"
            f"stdout:\n{proc.stdout}\nstderr:\n{proc.stderr}"
        )
    return proc


def extract_cpp_block(markdown_text):
    """Extract the C++ Implementation code block from graph-reversal.md."""
    pattern = re.compile(
        r"### C\+\+ Implementation:\s*\n\s*```cpp\n(.*?)```",
        re.DOTALL,
    )
    match = pattern.search(markdown_text)
    if not match:
        raise AssertionError(
            f"Could not find '### C++ Implementation:' cpp code block in {DOC_PATH}"
        )
    return match.group(1)


def extract_expected_output_block(markdown_text):
    """Extract the Expected Program Output text block from graph-reversal.md."""
    pattern = re.compile(
        r"#### Expected Program Output:\s*\n\s*```text\n(.*?)```",
        re.DOTALL,
    )
    match = pattern.search(markdown_text)
    if not match:
        raise AssertionError(
            f"Could not find '#### Expected Program Output:' text block in {DOC_PATH}"
        )
    return [line.rstrip() for line in match.group(1).strip().splitlines()]


def collect_tool_versions(compiler):
    """Collect versions of tools used in verification."""
    versions = {}
    for name, args in [
        ("python3", ["python3", "--version"]),
        ("cpp_compiler", [compiler, "--version"]),
        ("node", ["node", "--version"]),
        ("npm", ["npm", "--version"]),
    ]:
        exe = shutil.which(args[0])
        if not exe:
            versions[name] = "not installed"
            continue
        proc = subprocess.run(args, text=True, capture_output=True, check=False)
        output = (proc.stdout or proc.stderr).strip().splitlines()
        versions[name] = output[0] if output else f"exit {proc.returncode}"
    return versions


def verify_output(actual_lines, expected_lines):
    """Assert exact line-by-line agreement between actual and expected output."""
    if actual_lines != expected_lines:
        raise AssertionError(
            "Output mismatch!\n"
            f"Expected:\n{json.dumps(expected_lines, indent=2)}\n"
            f"Actual:\n{json.dumps(actual_lines, indent=2)}"
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--simulate-wrong-output",
        action="store_true",
        help="Inject a deliberate wrong output to verify the checker fails non-zero.",
    )
    args = parser.parse_args()

    markdown_text = DOC_PATH.read_text(encoding="utf-8")
    cpp_source = extract_cpp_block(markdown_text)
    doc_expected_lines = extract_expected_output_block(markdown_text)

    compiler = shutil.which("g++") or shutil.which("clang++")
    if not compiler:
        raise RuntimeError("No C++ compiler (g++ or clang++) found on PATH.")

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        src_path = tmp / "graph_reversal.cpp"
        bin_path = tmp / "graph_reversal"
        src_path.write_text(cpp_source, encoding="utf-8")

        run_cmd(
            [
                compiler,
                "-std=c++17",
                "-O2",
                "-Wall",
                "-Wextra",
                "-Werror",
                str(src_path),
                "-o",
                str(bin_path),
            ]
        )
        exec_proc = run_cmd([str(bin_path)])

    actual_lines = [line.rstrip() for line in exec_proc.stdout.strip().splitlines()]
    if args.simulate_wrong_output:
        actual_lines = [
            line.replace("[[], [0, 3], [0, 3], [4], [1, 2]]", "[[], [0, 3], [0, 3], [4], [2, 1]]")
            if line.startswith("Worked example output:")
            else line
            for line in actual_lines
        ]

    verify_output(doc_expected_lines, EXPECTED_LINES)
    verify_output(actual_lines, EXPECTED_LINES)

    tool_versions = collect_tool_versions(compiler)
    report = {
        "document": str(DOC_PATH.relative_to(REPO_ROOT)),
        "compiler": compiler,
        "tool_versions": tool_versions,
        "inputs": {
            "worked_example": [[1, 2], [4], [4], [1, 2], [3]],
            "boundary_example": [[]],
        },
        "expected": {
            "worked_example_output": [[], [0, 3], [0, 3], [4], [1, 2]],
            "boundary_example_output": [[]],
            "lines": EXPECTED_LINES,
        },
        "actual": {
            "lines": actual_lines,
        },
        "doc_expected_block_matches": doc_expected_lines == EXPECTED_LINES,
        "passed": True,
    }
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: Compiled and verified {DOC_PATH.relative_to(REPO_ROOT)}")
    print(f"Saved verification results to {RESULTS_PATH.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
