#!/usr/bin/env python3
"""
R61-T050 · Combination Sum – verification script
=================================================
Extracts the Python solution from the authoritative source article,
executes it, and asserts:
  1. The article's worked example  (candidates=[2,3,6,7], target=7)
  2. A small boundary example      (candidates=[2], target=1  → [])

Also demonstrates that a one-operation mutant (incrementing the index
on the "include" branch, preventing reuse of a candidate) gives a
*different* result for the worked example, confirming the test is a
distinguishing test.

Exit code: 0 on success, non-zero on any assertion failure.
"""

import ast
import pathlib
import re
import subprocess
import sys
import textwrap

# ---------------------------------------------------------------------------
# 1. Tool-version banner
# ---------------------------------------------------------------------------
py_version = subprocess.run(
    [sys.executable, "--version"], capture_output=True, text=True
)
print(f"Python: {py_version.stdout.strip() or py_version.stderr.strip()}")

# ---------------------------------------------------------------------------
# 2. Extract the Python code block from the article
# ---------------------------------------------------------------------------
ARTICLE = (
    pathlib.Path(__file__).resolve().parents[2]
    / "docs/dsa-problems/medium/combination-sum.md"
)

print(f"Article: {ARTICLE}")
assert ARTICLE.exists(), f"Article not found: {ARTICLE}"

source = ARTICLE.read_text(encoding="utf-8")

# Find the Python tab's fenced code block
match = re.search(
    r'TabItem value="python"[^>]*>.*?```python\n(.*?)```',
    source,
    re.DOTALL,
)
assert match, "Could not locate the Python code block in the article"

python_code = match.group(1)
print("\n--- Extracted Python solution ---")
print(python_code)
print("--- end ---\n")

# ---------------------------------------------------------------------------
# 3. Compile and exec the extracted code into a fresh namespace
# ---------------------------------------------------------------------------
namespace: dict = {}
exec(compile(python_code, str(ARTICLE), "exec"), namespace)
Solution = namespace["Solution"]


def run(candidates, target):
    return Solution().combinationSum(list(candidates), target)


def sorted_combos(result):
    """Canonical form: each combo sorted, then the list of combos sorted."""
    return sorted(sorted(c) for c in result)


# ---------------------------------------------------------------------------
# 4. Worked example from the article  (Example 1)
#    Input:  candidates = [2,3,6,7], target = 7
#    Output: [[2,2,3],[7]]
# ---------------------------------------------------------------------------
print("=== Test 1: Article worked example ===")
result1 = run([2, 3, 6, 7], 7)
expected1 = [[2, 2, 3], [7]]
print(f"  Input    : candidates=[2,3,6,7], target=7")
print(f"  Expected : {sorted_combos(expected1)}")
print(f"  Actual   : {sorted_combos(result1)}")
assert sorted_combos(result1) == sorted_combos(expected1), (
    f"FAIL – worked example mismatch:\n"
    f"  expected {sorted_combos(expected1)}\n"
    f"  got      {sorted_combos(result1)}"
)
print("  PASS\n")

# ---------------------------------------------------------------------------
# 5. Boundary example  (Example 3 from the article)
#    Input:  candidates = [2], target = 1  → []  (target unreachable)
# ---------------------------------------------------------------------------
print("=== Test 2: Boundary – target smaller than every candidate ===")
result2 = run([2], 1)
expected2 = []
print(f"  Input    : candidates=[2], target=1")
print(f"  Expected : {expected2}")
print(f"  Actual   : {result2}")
assert sorted_combos(result2) == sorted_combos(expected2), (
    f"FAIL – boundary example mismatch:\n"
    f"  expected {expected2}\n"
    f"  got      {result2}"
)
print("  PASS\n")

# ---------------------------------------------------------------------------
# 6. Mutant distinguisher
#    Mutant: on the "include" branch, pass index+1 instead of index,
#    which prevents reusing a candidate.  This changes the output of the
#    worked example, confirming our Test 1 is a distinguishing test.
# ---------------------------------------------------------------------------
print("=== Test 3: Mutant distinguisher ===")

MUTANT_CODE = textwrap.dedent("""\
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []

        def backtrack(index, current_combo, remaining_target):
            # Base Cases
            if remaining_target == 0:
                res.append(current_combo.copy())
                return
            if remaining_target < 0 or index >= len(candidates):
                return

            # Choice 1: Include – MUTANT: passes index+1 (no reuse allowed)
            current_combo.append(candidates[index])
            backtrack(index + 1, current_combo, remaining_target - candidates[index])  # BUG

            # Backtrack
            current_combo.pop()

            # Choice 2: Skip the current candidate and move to the next
            backtrack(index + 1, current_combo, remaining_target)

        backtrack(0, [], target)
        return res
""")

mutant_ns: dict = {}
exec(compile(MUTANT_CODE, "<mutant>", "exec"), mutant_ns)
MutantSolution = mutant_ns["Solution"]
mutant_result = sorted_combos(MutantSolution().combinationSum([2, 3, 6, 7], 7))
correct_result = sorted_combos(result1)

print(f"  Correct output : {correct_result}")
print(f"  Mutant output  : {mutant_result}")
assert mutant_result != correct_result, (
    "FAIL – mutant produces the same output as the correct solution; "
    "the test does NOT distinguish them."
)
print("  PASS – mutant output differs; Test 1 is a valid distinguishing test.\n")

# ---------------------------------------------------------------------------
# 7. Summary
# ---------------------------------------------------------------------------
print("All checks passed. ✓")
