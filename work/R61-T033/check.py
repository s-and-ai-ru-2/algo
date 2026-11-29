#!/usr/bin/env python3
"""Run the Python example embedded in the authoritative insertion-sort article."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = Path(__file__).resolve().parent
ARTICLE = ROOT / "docs/extra/basic-dsa/array/arrays-insertionsort.md"

source = ARTICLE.read_text(encoding="utf-8")
section = source.split("## How Insertion Sort Works?", 1)[1].split("\n## Visualization", 1)[0]
blocks = re.findall(r"```python[^\n]*\n(.*?)\n```", section, re.DOTALL)
assert len(blocks) == 1, f"Expected one Python example in the article section, found {len(blocks)}"
example = blocks[0]
extracted = EVIDENCE / "article_example.py"
extracted.write_text(example + "\n", encoding="utf-8")

harness = r'''
import json
original = [12, 11, 13, 5, 6]
expected = [5, 6, 11, 12, 13]
boundary = []
actual, shift_states, shifts = insertion_sort_shift(original)
alt, swap_states, swaps = insertion_sort_swap(original)
boundary_actual, _, _ = insertion_sort_shift(boundary)
assert actual == expected, (actual, expected)
assert boundary_actual == [], boundary_actual
assert alt == expected, alt
assert shift_states == [[11, 12, 13, 5, 6], [11, 12, 13, 5, 6], [5, 11, 12, 13, 6], expected]
assert swap_states == [[11, 12, 13, 5, 6], [11, 12, 13, 5, 6], [5, 11, 12, 13, 6], expected]
assert shifts == 7, shifts
assert swaps == 7, swaps
print(json.dumps({
    "original_input": original,
    "original_expected": expected,
    "original_actual": actual,
    "shift_intermediate_states": shift_states,
    "shift_assignments": shifts,
    "alternative_actual": alt,
    "swap_intermediate_states": swap_states,
    "adjacent_swaps": swaps,
    "boundary_input": boundary,
    "boundary_expected": [],
    "boundary_actual": boundary_actual,
}, indent=2))
'''

# Preserve small, readable input and expected-result evidence alongside actual output.
(EVIDENCE / "original_input.txt").write_text("[12, 11, 13, 5, 6]\n", encoding="utf-8")
(EVIDENCE / "boundary_input.txt").write_text("[]\n", encoding="utf-8")
(EVIDENCE / "expected_results.txt").write_text(
    "original: [5, 6, 11, 12, 13]\nboundary: []\nalternative on original: [5, 6, 11, 12, 13]\n",
    encoding="utf-8",
)

with tempfile.TemporaryDirectory() as temporary_directory:
    run_file = Path(temporary_directory) / "run_check.py"
    run_file.write_text(example + "\n\n" + harness, encoding="utf-8")
    run = subprocess.run([sys.executable, str(run_file)], text=True, capture_output=True)
if run.returncode != 0:
    print(run.stdout, end="")
    print(run.stderr, end="", file=sys.stderr)
    raise SystemExit(run.returncode)
(EVIDENCE / "actual_results.json").write_text(run.stdout, encoding="utf-8")

# A deliberate failing assertion must propagate a non-zero child-process status.
failure = subprocess.run(
    [sys.executable, "-c", "assert [5, 6, 11, 12, 13] == [5, 6, 11, 12, 14], 'deliberate wrong-result check'"],
    text=True,
    capture_output=True,
)
assert failure.returncode != 0, "Deliberately incorrect expected output unexpectedly passed"
(EVIDENCE / "deliberate_failure.txt").write_text(
    f"command: deliberate wrong-result assertion\nexit code: {failure.returncode}\n"
    f"stdout:\n{failure.stdout}stderr:\n{failure.stderr}",
    encoding="utf-8",
)

versions = subprocess.run(["python3", "--version"], text=True, capture_output=True, check=True)
node = subprocess.run(["node", "--version"], text=True, capture_output=True, check=True)
npm = subprocess.run(["npm", "--version"], text=True, capture_output=True, check=True)
(EVIDENCE / "tool_versions.txt").write_text(
    f"Python: {versions.stdout.strip() or versions.stderr.strip()}\n"
    f"Node: {node.stdout.strip()}\nnpm: {npm.stdout.strip()}\n",
    encoding="utf-8",
)
print("Article example assertions passed; deliberate failure exited non-zero as expected.")
