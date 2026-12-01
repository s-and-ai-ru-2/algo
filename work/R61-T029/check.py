#!/usr/bin/env python3
"""R61-T029 check: Reservoir Sampling resource-behaviour experiment.

Extracts the Algorithm R Python code and the experiment script published in
docs/extra/Randomized Algorithm/Reservoir-Sampling.md, runs them in a fresh
Python process and asserts that:
  * the article's original example still runs and returns 5 items in range,
  * the experiment prints exactly the article's Output block,
  * the documented time/space/boundary claims hold,
  * a deliberately wrong result and a one-operation mutant are rejected.

Exits non-zero on any failed assertion or subprocess error.
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs" / "extra" / "Randomized Algorithm" / "Reservoir-Sampling.md"
RESULTS = pathlib.Path(__file__).resolve().parent / "results.txt"


def fence_after(text, heading, lang):
    start = text.index(heading)
    m = re.compile(r"```" + lang + r"\n(.*?)\n```", re.S).search(text, start)
    if not m:
        raise AssertionError(f"no ```{lang} block after {heading!r}")
    return m.group(1)


def run_python(source):
    # Fresh, isolated interpreter; check=True propagates failures
    return subprocess.run([sys.executable, "-I", "-c", source], check=True,
                          capture_output=True, text=True, timeout=120).stdout.strip()


def main():
    text = ARTICLE.read_text()
    log = []
    assert len(re.findall(r"^```", text, re.M)) % 2 == 0, "unbalanced fences"

    article_block = fence_after(text, "### Implementation in Python", "python")
    function_src = article_block.split("# Example usage")[0]
    driver = fence_after(text, "### Resource Behaviour: a Small Experiment", "python")
    expected = fence_after(text, "### Resource Behaviour: a Small Experiment", "text").strip()

    # 1. The article's original (unseeded) example still works
    original = run_python(article_block)
    sample = eval(original.split("Random sample:", 1)[1].strip())
    assert len(sample) == 5 and all(1 <= x <= 100000 for x in sample), sample
    # values change on every run, so only the checked properties are logged
    log.append("== original article example (unseeded) ==\n"
               "printed 5 items, all within 1..100000: True")

    # 2. The seeded experiment prints exactly the published output
    actual = run_python(function_src + "\n" + driver)
    log.append("== experiment expected (article) ==\n" + expected)
    log.append("== experiment actual ==\n" + actual)
    assert actual == expected, "experiment output differs from the article"

    # 3. Documented claims
    assert "randint calls for n=100000, k=5: 99995" in actual          # n - k
    assert "Generator stream peak under 64 KiB: True" in actual         # O(k)
    assert "Materialized list peak over 30 MiB: True" in actual
    assert "Stream shorter than k: [10, 20, 30]" in actual
    assert "k = 0: []" in actual
    counts = eval(actual.rsplit(":", 1)[1])
    assert sum(counts) == 20000 and all(1900 <= c <= 2100 for c in counts), counts

    # 4. Deliberately wrong result is rejected
    assert expected.replace("99995", "100000") != actual

    # 5. One-operation mutant: draw j from [0, i-1] instead of [0, i]
    mutant_src = function_src.replace("random.randint(0, i)", "random.randint(0, i - 1)")
    assert mutant_src != function_src, "mutation point not found"
    m = subprocess.run([sys.executable, "-I", "-c", mutant_src + "\n" + driver],
                       capture_output=True, text=True, timeout=120)
    mutant = m.stdout.strip()
    crash = m.stderr.strip().splitlines()[-1] if m.returncode else "none"
    log.append(f"== mutant randint(0, i - 1) ==\nexit={m.returncode} error={crash}\n" + mutant)
    assert m.returncode != 0 or mutant != expected, "check cannot tell the mutant apart"

    log.append(f"== tools ==\nPython {sys.version.split()[0]}")
    RESULTS.write_text("\n\n".join(log) + "\n\nRESULT: PASS\n")
    print("R61-T029: all checks passed")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, subprocess.CalledProcessError, ValueError, SyntaxError) as e:
        print(f"R61-T029: CHECK FAILED: {e}", file=sys.stderr)
        if isinstance(e, subprocess.CalledProcessError):
            print(e.stderr, file=sys.stderr)
        sys.exit(1)
