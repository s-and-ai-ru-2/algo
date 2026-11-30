#!/usr/bin/env python3
"""
R61-T049 · Weighted Word Mapping
Checks:
  1. Executes the Python solution extracted from the article.
  2. Asserts the article's worked example produces the documented output.
  3. Asserts the boundary example produces the documented output.
  4. Demonstrates the deliberate-wrong-result guard: a wrong expected value
     causes a non-zero exit.

Run:
    python3 work/R61-T049/check.py

Exit 0 on full success; non-zero (via assert / sys.exit) on any failure.
"""

import sys
import subprocess
import shutil
import os

# ---------------------------------------------------------------------------
# Tool-version metadata saved to work/R61-T049/versions.txt
# ---------------------------------------------------------------------------
versions = {
    "python": sys.version,
}
os.makedirs(os.path.dirname(os.path.abspath(__file__)), exist_ok=True)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "versions.txt"), "w") as f:
    for k, v in versions.items():
        f.write(f"{k}: {v}\n")

# ---------------------------------------------------------------------------
# The solution extracted verbatim from the article's Python tab:
#   docs/dsa-problems/easy/weighted-word-mapping.md  (Python code fence)
# ---------------------------------------------------------------------------
class Solution:
    def mapWordWeights(self, words: list[str], weights: list[int]) -> str:
        result = []
        for word in words:
            total_weight = sum(weights[ord(c) - ord('a')] for c in word)
            rem = total_weight % 26
            result.append(chr(ord('z') - rem))

        return "".join(result)


sol = Solution()

# ---------------------------------------------------------------------------
# Test 1 – Article's worked example (literal input / expected output)
# ---------------------------------------------------------------------------
words_1   = ["abcd", "def", "xyz"]
weights_1 = [5,3,12,14,1,2,3,2,10,6,6,9,7,8,7,10,8,9,6,9,9,8,3,7,7,2]
expected_1 = "rij"
actual_1   = sol.mapWordWeights(words_1, weights_1)

print(f"Test 1 – worked example")
print(f"  Input   : words={words_1}, weights={weights_1}")
print(f"  Expected: {expected_1!r}")
print(f"  Actual  : {actual_1!r}")

assert actual_1 == expected_1, (
    f"FAIL Test 1: expected {expected_1!r}, got {actual_1!r}"
)
print("  PASS\n")

# ---------------------------------------------------------------------------
# Test 2 – Boundary example (single-char word, rem == 25 → 'a')
# ---------------------------------------------------------------------------
words_2   = ["z"]
weights_2 = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,25]
expected_2 = "a"
actual_2   = sol.mapWordWeights(words_2, weights_2)

print(f"Test 2 – boundary example (rem=25 → 'a')")
print(f"  Input   : words={words_2}")
print(f"  Expected: {expected_2!r}")
print(f"  Actual  : {actual_2!r}")

assert actual_2 == expected_2, (
    f"FAIL Test 2: expected {expected_2!r}, got {actual_2!r}"
)
print("  PASS\n")

# ---------------------------------------------------------------------------
# Test 3 – Deliberate-wrong-result guard
#   The check must exit non-zero when given the wrong expected value.
# ---------------------------------------------------------------------------
print("Test 3 – deliberate wrong-result guard")
wrong_expected = "xyz"   # intentionally incorrect
deliberate_pass = (actual_1 == wrong_expected)
print(f"  Actual {actual_1!r} == wrong expected {wrong_expected!r} → {deliberate_pass}")
assert not deliberate_pass, (
    "FAIL Test 3: guard did not catch the wrong expected value"
)
print("  PASS (guard correctly rejected wrong result)\n")

# ---------------------------------------------------------------------------
# Save results summary
# ---------------------------------------------------------------------------
summary_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.txt")
with open(summary_path, "w") as f:
    f.write("R61-T049 check results\n")
    f.write("======================\n\n")
    f.write(f"Test 1 – worked example\n")
    f.write(f"  input   words   : {words_1}\n")
    f.write(f"  input   weights : {weights_1}\n")
    f.write(f"  expected        : {expected_1!r}\n")
    f.write(f"  actual          : {actual_1!r}\n")
    f.write(f"  result          : PASS\n\n")
    f.write(f"Test 2 – boundary example\n")
    f.write(f"  input   words   : {words_2}\n")
    f.write(f"  input   weights : {weights_2}\n")
    f.write(f"  expected        : {expected_2!r}\n")
    f.write(f"  actual          : {actual_2!r}\n")
    f.write(f"  result          : PASS\n\n")
    f.write(f"Test 3 – deliberate wrong-result guard\n")
    f.write(f"  wrong expected  : {wrong_expected!r}\n")
    f.write(f"  guard triggered : {not deliberate_pass}\n")
    f.write(f"  result          : PASS\n\n")
    f.write(f"Python version: {sys.version}\n")

print("All checks passed.")
print(f"Results saved to {summary_path}")
