# R61-T029 · Reservoir Sampling: explain resource behaviour

Article: `docs/extra/Randomized Algorithm/Reservoir-Sampling.md`

What changed:
- Added **Resource Behaviour: a Small Experiment** after the Python implementation. It uses the article's own `reservoir_sampling` function.
- Reproduced the article's example (`range(1, 100001)`, `k = 5`) with a fixed seed, so the output can be checked: `[18152, 22772, 29552, 59712, 55457]`.
- Added boundary examples: a stream shorter than `k` (all items kept) and `k = 0` (empty reservoir).
- **Time:** counted the random draws. There are exactly `n - k = 99995`, one per item after the first `k`.
- **Space:** measured peak memory with `tracemalloc`. With a generator stream it stays under 64 KiB, against more than 30 MiB when the caller builds a list first. The algorithm is O(k); the extra memory comes from copying the stream.
- **Uniformity:** over 10,000 runs of picking 2 of 10, every count is between 1972 and 2046 (expected 2000).

Check (`python3 work/R61-T029/check.py`):
1. Runs the article's original unseeded example in a fresh Python process and asserts that it returns 5 in-range items.
2. Runs the article's function plus the published experiment and asserts that the output equals the article's `Output` block.
3. Asserts each documented claim: n − k draws, the memory bounds, the boundary results and uniform counts.
4. Asserts that a deliberately wrong value is rejected.
5. Runs a one-operation mutant (`randint(0, i - 1)`) and asserts that it is detected (it crashes on `k = 0`).

The check exits non-zero on any failure. All outputs and the Python version are saved in `results.txt`.
