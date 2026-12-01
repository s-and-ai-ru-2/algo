#!/usr/bin/env python3
"""R61-T028 check: Maximum Number of Balloons examples, pitfall and contract.

Everything executed here is extracted from
docs/dsa-problems/easy/maximum-number-of-balloons.md:
  * the C++ Solution + the worked-example driver -> must print the
    article's Output block exactly (examples 1-3 and boundary cases);
  * the "missing / 2" misconception (a one-operation mutant of the C++
    Solution) -> must give 1 for "balon", as the article's table says,
    and must be distinguished from the correct output;
  * the input contract: the article's Java Solution must throw
    ArrayIndexOutOfBoundsException for "BALLOON", and the article's Python
    and JavaScript solutions must return 0 for it.

Exits non-zero on any failed assertion or compiler/runtime error.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs" / "dsa-problems" / "easy" / "maximum-number-of-balloons.md"
WORK = pathlib.Path(__file__).resolve().parent
RESULTS = WORK / "results.txt"
PLACEHOLDER = "// ... paste the C++ Solution class from above here ..."


def fence_after(text, heading, lang):
    start = text.index(heading)
    m = re.compile(r"```" + lang + r"\n(.*?)\n```", re.S).search(text, start)
    if not m:
        raise AssertionError(f"no ```{lang} block after {heading!r}")
    return m.group(1)


def run_cpp(solution, driver):
    program = driver.replace(PLACEHOLDER, solution)
    assert program != driver, "placeholder not found in driver"
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp)
        (d / "main.cpp").write_text(program)
        subprocess.run(["g++", "-std=c++17", "-o", "main", "main.cpp"], cwd=d,
                       check=True, capture_output=True, text=True)
        return subprocess.run(["./main"], cwd=d, check=True, text=True,
                              capture_output=True, timeout=30).stdout.strip()


def main():
    text = ARTICLE.read_text()
    log = []
    assert len(re.findall(r"^```", text, re.M)) % 2 == 0, "unbalanced fences"

    cpp = fence_after(text, "## Solutions", "cpp")
    java = fence_after(text, "## Solutions", "java")
    python = fence_after(text, "## Solutions", "python")
    js = fence_after(text, "## Solutions", "javascript")
    driver = fence_after(text, "### Running the examples", "cpp")
    expected = fence_after(text, "### Running the examples", "text").strip()

    # 1. Article examples (literal inputs/outputs) + boundary cases
    actual = run_cpp(cpp, driver)
    log.append("== expected (article) ==\n" + expected)
    log.append("== actual ==\n" + actual)
    assert actual == expected, "output differs from the article"
    answers = [line.rsplit("= ", 1)[1] for line in actual.splitlines()]
    assert answers == ["1", "2", "0", "0", "0"], answers

    # 2. Deliberately wrong result is rejected
    assert expected.replace(") = 2", ") = 3") != actual

    # 3. Misconception / mutant: drop the "/ 2" on the l term
    mutant_src = cpp.replace("count['l' - 'a'] / 2", "count['l' - 'a']", 1)
    mutant_src = mutant_src.replace("count['o' - 'a'] / 2", "count['o' - 'a']", 1)
    assert mutant_src != cpp, "mutation point not found"
    mutant = run_cpp(mutant_src, driver)
    log.append("== mutant (no / 2) ==\n" + mutant)
    assert mutant != expected, "check cannot tell the mutant apart"
    balon = [l for l in mutant.splitlines() if l.startswith('"balon"')][0]
    assert balon.endswith("= 1"), "article table claims the mutant gives 1"
    first3 = [l.rsplit("= ", 1)[1] for l in mutant.splitlines()[:3]]
    assert first3 == ["1", "2", "0"], "mutant should pass examples 1-3"

    # 4. Input contract: uppercase input
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp)
        (d / "Solution.java").write_text(java)
        (d / "Main.java").write_text(
            "public class Main { public static void main(String[] a) {"
            " System.out.println(new Solution().maxNumberOfBalloons(\"BALLOON\")); } }")
        subprocess.run(["javac", "Solution.java", "Main.java"], cwd=d,
                       check=True, capture_output=True, text=True)
        r = subprocess.run(["java", "-cp", ".", "Main"], cwd=d, text=True,
                           capture_output=True, timeout=60)
    log.append("== Java on \"BALLOON\" ==\nexit %d\n%s" % (r.returncode, [l for l in r.stderr.splitlines() if "Exception" in l][0]))
    assert r.returncode != 0 and "ArrayIndexOutOfBoundsException" in r.stderr

    ns = {}
    exec(python, ns)
    py = ns["Solution"]().maxNumberOfBalloons("BALLOON")
    jsr = subprocess.run(["node", "-e", js + "\nconsole.log(maxNumberOfBalloons('BALLOON'))"],
                         check=True, capture_output=True, text=True).stdout.strip()
    log.append(f"== Python / JavaScript on \"BALLOON\" ==\n{py} / {jsr}")
    assert py == 0 and jsr == "0"

    gpp = subprocess.run(["g++", "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    node = subprocess.run(["node", "--version"], capture_output=True, text=True).stdout.strip()
    jv = [l for l in subprocess.run(["java", "-version"], capture_output=True,
          text=True).stderr.splitlines() if "version" in l][0]
    log.append(f"== tools ==\n{gpp}\n{jv}\nnode {node}\nPython {sys.version.split()[0]}")
    RESULTS.write_text("\n\n".join(log) + "\n\nRESULT: PASS\n")
    print("R61-T028: all checks passed")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, subprocess.CalledProcessError, ValueError, IndexError) as e:
        print(f"R61-T028: CHECK FAILED: {e}", file=sys.stderr)
        if isinstance(e, subprocess.CalledProcessError):
            print(e.stderr, file=sys.stderr)
        sys.exit(1)
