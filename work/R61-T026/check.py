#!/usr/bin/env python3
"""R61-T026 check: Fenwick Tree traced example.

Extracts the C++ code blocks published in
docs/extra/Fenwick Tree/FenwickTree.md, compiles and runs them, and asserts
that the output matches what the article displays. Nothing is retyped here:
the code and the expected output both come from the article itself.

Exits non-zero if any assertion fails or if compiling/running fails.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs" / "extra" / "Fenwick Tree" / "FenwickTree.md"
WORK = pathlib.Path(__file__).resolve().parent
RESULTS = WORK / "results.txt"


def fence_after(text, heading, lang):
    """Return the first ```lang fenced block that follows `heading`."""
    start = text.index(heading)
    m = re.compile(r"```" + lang + r"\n(.*?)\n```", re.S).search(text, start)
    if not m:
        raise AssertionError(f"no ```{lang} block after {heading!r}")
    return m.group(1)


def compile_and_run(source, name):
    with tempfile.TemporaryDirectory() as tmp:
        src = pathlib.Path(tmp) / f"{name}.cpp"
        exe = pathlib.Path(tmp) / name
        src.write_text(source)
        # check=True propagates compiler/runtime failures as a non-zero exit
        subprocess.run(["g++", "-std=c++17", "-O0", "-o", str(exe), str(src)],
                       check=True, capture_output=True, text=True)
        run = subprocess.run([str(exe)], check=True, capture_output=True,
                             text=True, timeout=30)
        return run.stdout.strip()


def main():
    text = ARTICLE.read_text()
    log = []

    # 0. Page sanity: every code fence is closed so the page renders correctly
    fences = re.findall(r"^```", text, re.M)
    assert len(fences) % 2 == 0, "unbalanced code fences in article"

    # 1. Original article example (literal input/output from the article)
    original = fence_after(text, "## Example Code in C++", "cpp")
    out = compile_and_run(original, "original")
    log.append("== original example output ==\n" + out)
    assert "Sum from 1 to 5: 7" in out, out
    assert "Range Sum from 3 to 5: 7" in out, out

    # 2. Traced example: must print exactly the published Output block
    traced = fence_after(text, "### Traced Example", "cpp")
    expected = fence_after(text, "### Traced Example", "text").strip()
    actual = compile_and_run(traced, "traced")
    log.append("== traced expected ==\n" + expected)
    log.append("== traced actual ==\n" + actual)
    assert actual == expected, "traced output differs from the article"

    # Behaviour preserved: the traced version gives the original answers
    assert "Sum from 1 to 5: 7" in actual
    assert "Range Sum from 3 to 5: 7" in actual
    # Boundary examples
    assert "Empty prefix: 0" in actual
    assert "update(10, 4): BITree[10]=4\n" in actual + "\n"
    assert "Sum from 1 to 10: 11" in actual

    # 3. Deliberate wrong result must be rejected by the same comparison
    wrong = expected.replace("Sum from 1 to 5: 7", "Sum from 1 to 5: 8")
    assert wrong != actual, "wrong expectation was accepted"

    # 4. One-operation mutant (lowbit always 1) must change the output
    mutant_src = traced.replace("return i & -i;", "return 1;")
    assert mutant_src != traced, "mutation point not found"
    mutant = compile_and_run(mutant_src, "mutant")
    log.append("== mutant (lowbit=1) output ==\n" + mutant)
    assert mutant != expected, "check cannot tell the mutant apart"

    versions = subprocess.run(["g++", "--version"], capture_output=True,
                              text=True, check=True).stdout.splitlines()[0]
    log.append(f"== tools ==\n{versions}\nPython {sys.version.split()[0]}")
    RESULTS.write_text("\n\n".join(log) + "\n\nRESULT: PASS\n")
    print("R61-T026: all checks passed")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, subprocess.CalledProcessError, ValueError) as e:
        print(f"R61-T026: CHECK FAILED: {e}", file=sys.stderr)
        if isinstance(e, subprocess.CalledProcessError):
            print(e.stderr, file=sys.stderr)
        sys.exit(1)
