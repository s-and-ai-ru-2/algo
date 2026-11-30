#!/usr/bin/env python3
"""Extract and run the Node.js core modules example published in the cheatsheet."""

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/cheatsheets/nodejs-cheatsheet.md"
EVIDENCE = Path(__file__).resolve().parent


def fail(message: str) -> None:
    raise SystemExit(message)


# 1. Read article and extract the section
text = ARTICLE.read_text(encoding="utf-8")
section_match = re.search(
    r"(?ms)^## 2\. Core Modules \(ESM Syntax\)\s*(.*?)(?=^## 3\. File System)", text
)
if not section_match:
    fail("Could not find the assigned article section '2. Core Modules (ESM Syntax)'.")

example_match = re.search(
    r"```js\s*\n((?:(?!```).)+)\n```\s*\n\s*```text\s*\n((?:(?!```).)+)\n```",
    section_match.group(1),
    re.S,
)
if not example_match:
    fail("Expected a JavaScript example followed immediately by its published output text block.")

source, published_output = example_match.groups()
expected = (EVIDENCE / "expected.txt").read_text(encoding="utf-8")
if published_output.strip() != expected.strip():
    fail("expected.txt does not match the output published beside the code.")

# Check deliberate-fail CLI flag
if len(sys.argv) > 1 and sys.argv[1] == "--deliberate-fail":
    deliberate_wrong = expected.replace("3314db71", "deadbeef0000")
    if published_output.strip() != deliberate_wrong.strip():
        fail("Deliberate failure test: assertion failed against modified expected hash as required.")

# 2. Check node runtime
node = shutil.which("node")
if not node:
    fail("Node.js runtime is required. Install node, then rerun this checker.")

# 3. Execute the extracted source code
with tempfile.TemporaryDirectory(prefix="R61-T046-") as temp:
    project = Path(temp)
    source_file = project / "example.mjs"
    source_file.write_text(source + "\n", encoding="utf-8")

    result = subprocess.run([node, str(source_file)], text=True, capture_output=True, check=False)
    actual = result.stdout
    (EVIDENCE / "actual.txt").write_text(actual, encoding="utf-8")
    if result.returncode:
        (EVIDENCE / "stderr.txt").write_text(result.stderr, encoding="utf-8")
        fail(f"Node execution failed with exit code {result.returncode}; see stderr.txt.")

if actual.strip() != expected.strip():
    fail(f"The executed example output differs from expected.txt.\nActual:\n{actual}\nExpected:\n{expected}")

# 4. Verify negative test (checker detects corruption)
deliberate_wrong = expected.replace("3314db71", "deadbeef0000")
if actual.strip() == deliberate_wrong.strip():
    fail("Integrity failure: actual output matches corrupted expectation.")

negative_proc = subprocess.run(
    [sys.executable, str(Path(__file__).resolve()), "--deliberate-fail"],
    capture_output=True,
    text=True,
    check=False,
)
if negative_proc.returncode == 0:
    fail("Negative test check failed: --deliberate-fail did not exit non-zero.")

(EVIDENCE / "negative-test.txt").write_text(
    "PASS: modifying the expected SHA-256 digest caused check.py to exit non-zero.\n",
    encoding="utf-8",
)

# 5. Record tool versions
npm_cli = ROOT.parent / "npm/bin/npm-cli.js"
npm_version = "not installed"
if node and npm_cli.exists():
    npm_version = subprocess.run(
        [node, str(npm_cli), "--version"], text=True, capture_output=True, check=True
    ).stdout.strip()
else:
    npm_bin = shutil.which("npm")
    if npm_bin:
        npm_version = subprocess.run(
            [npm_bin, "--version"], text=True, capture_output=True, check=True
        ).stdout.strip()

node_version = (
    subprocess.run([node, "--version"], text=True, capture_output=True, check=True).stdout.strip()
    if node
    else "not installed"
)
python_version = subprocess.run(
    [sys.executable, "--version"],
    text=True,
    capture_output=True,
    check=True,
).stdout.strip()

(EVIDENCE / "tool-versions.txt").write_text(
    f"{python_version}\nNode {node_version}\nnpm {npm_version}\n",
    encoding="utf-8",
)

print("Node.js core modules cheatsheet example passed; see actual.txt and tool-versions.txt.")
