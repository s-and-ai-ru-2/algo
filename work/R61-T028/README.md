# R61-T028 · Maximum Number of Balloons: document a failure or limitation

Article: `docs/dsa-problems/easy/maximum-number-of-balloons.md`

What changed:
- Added a driver that runs the article's C++ `Solution` on Examples 1 to 3 (literal inputs `"nlaebolko"`, `"loonbalxballpoon"` and `"leetcode"` → `1`, `2`, `0`). For each input it prints the intermediate letter counts and the `min(...)` terms.
- Added boundary examples: `"balon"` (every letter present but only one `l` and one `o` → `0`) and `"b"` (shortest input → `0`).
- **Common misconception:** forgetting `/ 2` for `l` and `o`. That version passes Examples 1 to 3 but returns `1` for `"balon"`.
- **Input contract:** the solutions index with `c - 'a'`, so they assume lowercase letters only. For `"BALLOON"`, Java throws `ArrayIndexOutOfBoundsException` and C++ has undefined behaviour, while the Python and JavaScript versions return `0`.

Check (`python3 work/R61-T028/check.py`):
1. Extracts the C++ `Solution` and the driver from the article, compiles and runs them, and asserts that the output equals the article's `Output` block.
2. Asserts that a deliberately wrong result is rejected.
3. Builds the "missing `/ 2`" mutant from the article's code and asserts that it differs from the published output, gives `1` for `"balon"` (matching the table) and still passes Examples 1 to 3.
4. Runs the article's Java, Python and JavaScript solutions on `"BALLOON"` and asserts the documented behaviour.

The check exits non-zero on any failure. All outputs and tool versions are saved in `results.txt`.
