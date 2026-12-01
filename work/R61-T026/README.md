# R61-T026 · Fenwick Tree: clarify `update` / `getSum`

Article: `docs/extra/Fenwick Tree/FenwickTree.md`

What changed:
- Added a short explanation of `i & -i` (lowest set bit) with a table of what each `BITree[i]` covers.
- Added a **Traced Example**: the same Fenwick Tree with `i & -i` pulled into a `lowbit` helper and a trace printed at every step. The arithmetic is unchanged.
- Reproduced the article's own example (`update(3,5)`, `update(5,2)` → `Sum from 1 to 5: 7`, `Range Sum from 3 to 5: 7`).
- Added boundary examples: `getSum(0) = 0` (empty prefix) and `update(n, val)` touching only `BITree[n]`.

Check (`python3 work/R61-T026/check.py`):
1. Extracts the original C++ example from the article, compiles and runs it, and asserts the article's printed results.
2. Extracts the traced example and its published `Output` block, and asserts that the real output matches it exactly.
3. Asserts that a deliberately wrong expected value (`Sum from 1 to 5: 8`) is rejected.
4. Runs a one-operation mutant (`lowbit` always returns 1) and asserts that the check tells it apart (it gives `Sum from 1 to 5: 17`).

The check exits non-zero on any failed assertion or compiler/runtime error. Inputs, expected and actual output, the mutant output and tool versions are saved in `results.txt`.
