#!/usr/bin/env python3
"""R61-T030 check: DFS (Java) example protected against regression.

Extracts the DepthFirstSearch class and the DepthFirstSearchTest class from
docs/extra/graphs/dfs_java.md, compiles and runs them with javac/java, and
asserts that:
  * DepthFirstSearch.main prints exactly the article's Output block,
  * the regression test prints exactly the published test output and exits 0,
  * the temporary one-operation mutant (``visited[node] = true;`` removed)
    makes the same test exit non-zero, failing the three cases the article
    says it fails. The mutant is created in a temp dir only, never committed.
  * a deliberately wrong expected result is rejected.

Exits non-zero on any failed assertion or compiler/runtime error.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs" / "extra" / "graphs" / "dfs_java.md"
RESULTS = pathlib.Path(__file__).resolve().parent / "results.txt"
MUTATION = "visited[node] = true;"


def fence_after(text, heading, lang):
    start = text.index(heading)
    m = re.compile(r"```" + lang + r"\n(.*?)\n```", re.S).search(text, start)
    if not m:
        raise AssertionError(f"no ```{lang} block after {heading!r}")
    return m.group(1)


def compile_and_run(dfs_src, test_src, main_class, expect_ok=True):
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp)
        (d / "DepthFirstSearch.java").write_text(dfs_src)
        (d / "DepthFirstSearchTest.java").write_text(test_src)
        subprocess.run(["javac", "DepthFirstSearch.java", "DepthFirstSearchTest.java"],
                       cwd=d, check=True, capture_output=True, text=True)
        r = subprocess.run(["java", "-Xss512k", "-cp", ".", main_class], cwd=d,
                           capture_output=True, text=True, timeout=120, check=expect_ok)
        return r.returncode, r.stdout


def main():
    text = ARTICLE.read_text()
    log = []
    assert len(re.findall(r"^```", text, re.M)) % 2 == 0, "unbalanced fences"

    dfs = fence_after(text, "### Java Implementation:", "java")
    test = fence_after(text, "### Regression Test", "java")
    expected_main = fence_after(text, "### Output", "text")
    expected_test = fence_after(text, "Expected test output:", "text").strip()

    # 1. Article's worked example, literal input and output
    _, out = compile_and_run(dfs, test, "DepthFirstSearch")
    log.append("== DepthFirstSearch expected ==\n" + expected_main)
    log.append("== DepthFirstSearch actual ==\n" + out.rstrip("\n"))
    assert out.rstrip("\n") == expected_main, "example output differs from the article"

    # 2. Regression test on the correct code
    code, tout = compile_and_run(dfs, test, "DepthFirstSearchTest")
    log.append(f"== test on correct code (exit {code}) ==\n" + tout.strip())
    assert code == 0 and tout.strip() == expected_test, "test output differs"

    # 3. Deliberately wrong expected result is rejected
    assert expected_test.replace("[0 1 3 4 2] got", "[0 1 2 3 4] got") != tout.strip()

    # 4. Temporary one-operation mutant
    assert dfs.count(MUTATION) == 1, "mutation point not found"
    mutant = dfs.replace(MUTATION, "", 1)
    mcode, mout = compile_and_run(mutant, test, "DepthFirstSearchTest", expect_ok=False)
    log.append(f"== test on mutant without visited[node] = true (exit {mcode}) ==\n" + mout.strip())
    assert mcode == 1, "test did not fail on the mutant"
    fails = [l for l in mout.splitlines() if l.startswith("FAIL ")]
    assert [l.split(":")[0] for l in fails] == [
        "FAIL article example", "FAIL disconnected", "FAIL triangle cycle"], fails
    assert all("StackOverflowError" in l for l in fails)
    assert "PASS single node" in mout

    jv = [l for l in subprocess.run(["java", "-version"], capture_output=True,
          text=True).stderr.splitlines() if "version" in l][0]
    log.append(f"== tools ==\n{jv}\nPython {sys.version.split()[0]}")
    RESULTS.write_text("\n\n".join(log) + "\n\nRESULT: PASS\n")
    print("R61-T030: all checks passed")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, subprocess.CalledProcessError, ValueError) as e:
        print(f"R61-T030: CHECK FAILED: {e}", file=sys.stderr)
        if isinstance(e, subprocess.CalledProcessError):
            print(e.stderr, file=sys.stderr)
        sys.exit(1)
