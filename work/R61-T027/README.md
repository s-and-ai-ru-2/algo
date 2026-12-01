# R61-T027 · Wiggle Sort: derive the result step by step

Article: `docs/basic-data-structures/array/wiggle-sort.md`

What changed:
- Added a **Worked Example** driver that calls the article's own `WiggleSort.sort` on `[3, 5, 2, 1, 6, 4]` → `[3, 5, 1, 6, 2, 4]`.
- Added boundary examples: `[]`, `[7]`, `null` (guard clause), `[2, 1]` (one swap) and `[1, 1, 1]` (equal neighbours are never swapped because the rules use `<=` and `>=`).
- Added a **step-by-step derivation** table showing the array state after every loop iteration, tied to the parity rule and the in-place `swap`, plus a note on why one pass is enough.

Check (`python3 work/R61-T027/check.py`):
1. Extracts the `WiggleSort` class and the driver from the article, compiles them with `javac` and runs them, and asserts that the output equals the article's `Output` block.
2. Instruments the article's own `sort` loop to print the array after each iteration, and asserts that every row of the derivation table matches the real state.
3. Asserts that a deliberately wrong result is rejected.
4. Runs a one-operation mutant (parity flipped to `i % 2 == 1`) and asserts that it is detected.

The check exits non-zero on any failure. Expected and actual output, table rows, traced states, the mutant output and tool versions are saved in `results.txt`.
