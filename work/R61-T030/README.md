# R61-T030 · DFS (Java): protect the example against regression

Article: `docs/extra/graphs/dfs_java.md`

What changed:
- Added the article's missing **Output** (`0 1 3 4 2`) and explained why `2` comes last (depth-first, whereas BFS would print `0 1 2 3 4`).
- Added a **Regression Test** (`DepthFirstSearchTest`) that calls the article's `dfs`, captures what it prints, and checks four cases: the article's example, a single node, a disconnected graph and a triangle cycle. It exits with status 1 on any failure.
- Explained the **temporary one-operation mutant**: removing `visited[node] = true;` makes DFS bounce between neighbours until the stack overflows. The test fails 3 of 4 cases (the single node has no neighbours, so it still passes). The mutant is described in the article and created only inside the check's temp dir. It is not committed.

Check (`python3 work/R61-T030/check.py`):
1. Extracts `DepthFirstSearch` from the article, compiles and runs it, and asserts that the output equals the article's `Output` block.
2. Extracts the regression test, runs it against the real code, and asserts exit 0 and the published test output.
3. Asserts that a deliberately wrong expected result is rejected.
4. Builds the mutant in a temp dir and asserts that the test exits 1 with exactly the three `FAIL ... StackOverflowError` lines the article describes.

The check exits non-zero on any failure. All outputs and tool versions are saved in `results.txt`.
