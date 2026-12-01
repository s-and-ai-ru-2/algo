#!/usr/bin/env python3
"""R61-T027 check: Wiggle Sort worked example and step-by-step derivation.

Extracts the published Java code from
docs/basic-data-structures/array/wiggle-sort.md (the WiggleSort class and the
Worked Example driver), compiles and runs them with javac/java, and asserts:
  * the program output equals the article's Output block,
  * every row of the derivation table matches the real array state after
    that loop iteration (traced by instrumenting the article's own code),
  * a deliberately wrong result and a one-operation mutant are rejected.

Exits non-zero on any failed assertion or compiler/runtime error.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs" / "basic-data-structures" / "array" / "wiggle-sort.md"
WORK = pathlib.Path(__file__).resolve().parent
RESULTS = WORK / "results.txt"

SWAP_LINE = "                swap(nums, i, i + 1);\n            }"
TRACE = ('\n            System.out.println("STEP " + i + " "'
         ' + java.util.Arrays.toString(nums));')


def fence_after(text, heading, lang):
    start = text.index(heading)
    m = re.compile(r"```" + lang + r"\n(.*?)\n```", re.S).search(text, start)
    if not m:
        raise AssertionError(f"no ```{lang} block after {heading!r}")
    return m.group(1)


def run_java(wiggle_src, main_src):
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp)
        (d / "WiggleSort.java").write_text(wiggle_src)
        (d / "Main.java").write_text(main_src)
        subprocess.run(["javac", "WiggleSort.java", "Main.java"], cwd=d,
                       check=True, capture_output=True, text=True)
        r = subprocess.run(["java", "-cp", ".", "Main"], cwd=d, check=True,
                           capture_output=True, text=True, timeout=60)
        return r.stdout.strip()


def table_rows(text):
    """Parse (i, array) pairs from the derivation table."""
    section = text[text.index("### Step-by-step derivation"):]
    rows = re.findall(r"^\| (\d) \|.*\| `(\[[^`]*\])` \|$", section, re.M)
    return [(int(i), arr) for i, arr in rows]


def main():
    text = ARTICLE.read_text()
    log = []
    assert len(re.findall(r"^```", text, re.M)) % 2 == 0, "unbalanced fences"

    wiggle = fence_after(text, "## Java Implementation", "java")
    driver = fence_after(text, "## Worked Example", "java")
    expected = fence_after(text, "## Worked Example", "text").strip()

    # 1. Published example + boundary cases give the published output
    actual = run_java(wiggle, driver)
    log.append("== expected (article) ==\n" + expected)
    log.append("== actual ==\n" + actual)
    assert actual == expected, "output differs from the article"
    assert actual.splitlines()[0] == "[3, 5, 1, 6, 2, 4]"

    # 2. Every derivation-table row matches the real intermediate state
    assert SWAP_LINE in wiggle, "instrumentation point not found"
    traced = run_java(wiggle.replace(SWAP_LINE, SWAP_LINE + TRACE), driver)
    steps = [l for l in traced.splitlines() if l.startswith("STEP ")][:5]
    real = [(int(s.split(" ", 2)[1]), s.split(" ", 2)[2]) for s in steps]
    table = table_rows(text)
    log.append("== table rows ==\n" + "\n".join(map(str, table)))
    log.append("== traced states ==\n" + "\n".join(map(str, real)))
    assert len(table) == 5, f"expected 5 table rows, got {len(table)}"
    assert table == real, "derivation table disagrees with execution"

    # 3. Deliberately wrong result is rejected
    wrong = expected.replace("[3, 5, 1, 6, 2, 4]", "[3, 5, 2, 1, 6, 4]")
    assert wrong != actual, "wrong expectation accepted"

    # 4. One-operation mutant (parity flipped) is detected
    mutant_src = wiggle.replace("i % 2 == 0", "i % 2 == 1")
    assert mutant_src != wiggle, "mutation point not found"
    mutant = run_java(mutant_src, driver)
    log.append("== mutant (i % 2 == 1) ==\n" + mutant)
    assert mutant != expected, "check cannot tell the mutant apart"

    jv = subprocess.run(["java", "-version"], capture_output=True, text=True)
    jline = [l for l in jv.stderr.splitlines() if "version" in l][0]
    log.append(f"== tools ==\n{jline}\nPython {sys.version.split()[0]}")
    RESULTS.write_text("\n\n".join(log) + "\n\nRESULT: PASS\n")
    print("R61-T027: all checks passed")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, subprocess.CalledProcessError, ValueError) as e:
        print(f"R61-T027: CHECK FAILED: {e}", file=sys.stderr)
        if isinstance(e, subprocess.CalledProcessError):
            print(e.stderr, file=sys.stderr)
        sys.exit(1)
