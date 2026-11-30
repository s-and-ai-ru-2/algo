#!/usr/bin/env python3
"""Compile and run the painters-partition code published in the article."""

from pathlib import Path
import re
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/extra/binary-search-problems/painters-partition.md"
EVIDENCE = Path(__file__).resolve().parent


def fail(message: str) -> None:
    raise SystemExit(message)


text = ARTICLE.read_text(encoding="utf-8")
section_match = re.search(
    r"(?ms)^## Code Implementation\s*(.*?)(?=^## Key Logic)", text
)
if not section_match:
    fail("Could not find the assigned article section.")
example_match = re.search(
    r"```Cpp\s*\n(.*?)\n```.*?```text\s*\n(.*?)\n```",
    section_match.group(1),
    re.S,
)
if not example_match:
    fail("Expected a C++ example followed by its published output.")
source, published_output = example_match.groups()
expected = (EVIDENCE / "expected.txt").read_text(encoding="utf-8")
if published_output + "\n" != expected:
    fail("expected.txt does not match the output published beside the code.")

compiler = shutil.which("c++") or shutil.which("g++") or shutil.which("clang++")
if not compiler:
    fail("A C++17 compiler is required. Install one, then rerun this checker.")

with tempfile.TemporaryDirectory(prefix="R61-T024-") as temp:
    project = Path(temp)
    source_file = project / "example.cpp"
    binary = project / "example"
    source_file.write_text(source + "\n", encoding="utf-8")
    compile_result = subprocess.run(
        [compiler, "-std=c++17", "-Wall", "-Wextra", "-pedantic", str(source_file), "-o", str(binary)],
        text=True,
        capture_output=True,
        check=False,
    )
    if compile_result.returncode:
        (EVIDENCE / "stderr.txt").write_text(compile_result.stderr, encoding="utf-8")
        fail(f"C++ compilation failed with exit code {compile_result.returncode}; see stderr.txt.")
    result = subprocess.run([str(binary)], text=True, capture_output=True, check=False)
    actual = result.stdout
    (EVIDENCE / "actual.txt").write_text(actual, encoding="utf-8")
    if result.returncode:
        (EVIDENCE / "stderr.txt").write_text(result.stderr, encoding="utf-8")
        fail(f"Compiled example failed with exit code {result.returncode}; see stderr.txt.")

if actual != expected:
    fail("The compiled example output differs from expected.txt.")

node = shutil.which("node")
npm_cli = ROOT.parent / "npm/bin/npm-cli.js"
npm_version = "not installed"
if node and npm_cli.exists():
    npm_version = subprocess.run(
        [node, str(npm_cli), "--version"], text=True, capture_output=True, check=True
    ).stdout.strip()
node_version = (
    subprocess.run([node, "--version"], text=True, capture_output=True, check=True).stdout.strip()
    if node
    else "not installed"
)
python_version = subprocess.run(
    [shutil.which("python3") or "python3", "--version"],
    text=True,
    capture_output=True,
    check=True,
).stdout.strip()
compiler_version = subprocess.run(
    [compiler, "--version"], text=True, capture_output=True, check=True
).stdout.splitlines()[0]
(EVIDENCE / "tool-versions.txt").write_text(
    f"{python_version}\nNode {node_version}\nnpm {npm_version}\n{compiler_version}\n",
    encoding="utf-8",
)
print("Painters-partition article example passed across the fixture and six variations.")
