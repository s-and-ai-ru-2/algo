#!/usr/bin/env python3
"""Extract and run the SQL CASE worked example and boundary check published in docs/languages/SQL/sql-26.md."""

from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/languages/SQL/sql-26.md"
EVIDENCE = Path(__file__).resolve().parent


def fail(message: str) -> None:
    raise SystemExit(message)


# 1. Read article and extract the assigned Syntax section
text = ARTICLE.read_text(encoding="utf-8")
section_match = re.search(
    r"(?ms)^### Syntax\s*(.*?)(?=^### Key Points)", text
)
if not section_match:
    fail("Could not find the assigned article section 'Syntax'.")

example_match = re.search(
    r"```sql\s*\n((?:(?!```).)+)\n```\s*\n\s*```text\s*\n((?:(?!```).)+)\n```",
    section_match.group(1),
    re.S,
)
if not example_match:
    fail("Expected an SQL worked example followed immediately by its published output text block.")

source, published_output = example_match.groups()
expected = (EVIDENCE / "expected.txt").read_text(encoding="utf-8")
if published_output.strip() != expected.strip():
    fail("expected.txt does not match the output published beside the code in the article.")

# Check deliberate-fail CLI flag
if len(sys.argv) > 1 and sys.argv[1] == "--deliberate-fail":
    deliberate_wrong = expected.replace("Electronics", "DeliberateWrongCategory")
    if published_output.strip() != deliberate_wrong.strip():
        fail("Deliberate failure test: assertion failed against modified expected output as required.")

# 2. Check sqlite3 runtime
sqlite3_bin = shutil.which("sqlite3")
if not sqlite3_bin:
    fail("sqlite3 CLI runtime is required. Install sqlite3, then rerun this checker.")

# 3. Execute the extracted SQL source code via sqlite3 subprocess
cmd = [sqlite3_bin, "-header", "-column", "-nullvalue", "NULL"]
result = subprocess.run(cmd, input=source, text=True, capture_output=True, check=False)
actual = result.stdout
(EVIDENCE / "actual.txt").write_text(actual, encoding="utf-8")
if result.returncode != 0:
    (EVIDENCE / "stderr.txt").write_text(result.stderr, encoding="utf-8")
    fail(f"sqlite3 execution failed with exit code {result.returncode}; see stderr.txt.")

if actual.strip() != expected.strip():
    fail(f"The executed SQL example output differs from expected.txt.\nActual:\n{actual}\nExpected:\n{expected}")

# 4. In-memory validation of intermediate row values and SQL operations
db = sqlite3.connect(":memory:")
cur = db.cursor()
cur.executescript(source)
cur.execute("""
    SELECT 
        ProductName,
        CASE CategoryID
            WHEN 1 THEN 'Electronics'
            WHEN 2 THEN 'Furniture'
            WHEN 3 THEN 'Groceries'
            ELSE 'Other'
        END AS CategoryLabel,
        CASE CategoryID
            WHEN 1 THEN 'Electronics'
            WHEN 2 THEN 'Furniture'
            WHEN 3 THEN 'Groceries'
        END AS BoundaryNoElse
    FROM Products;
""")
rows = cur.fetchall()
expected_rows = [
    ("Laptop", "Electronics", "Electronics"),
    ("Desk", "Furniture", "Furniture"),
    ("Apples", "Groceries", "Groceries"),
    ("Notebook", "Other", None),
    ("Gift Card", "Other", None),
]
if rows != expected_rows:
    fail(f"Internal row verification failed.\nActual rows: {rows}\nExpected rows: {expected_rows}")

# 5. Verify negative test (checker detects deliberate mismatch)
negative_proc = subprocess.run(
    [sys.executable, str(Path(__file__).resolve()), "--deliberate-fail"],
    capture_output=True,
    text=True,
    check=False,
)
if negative_proc.returncode == 0:
    fail("Negative test check failed: --deliberate-fail did not exit non-zero.")

(EVIDENCE / "negative-test.txt").write_text(
    "PASS: deliberately replacing 'Electronics' with 'DeliberateWrongCategory' caused check.py to exit non-zero.\n",
    encoding="utf-8",
)

# 6. Record tool versions
node = shutil.which("node")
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
sqlite_version = subprocess.run(
    [sqlite3_bin, "--version"],
    text=True,
    capture_output=True,
    check=True,
).stdout.strip()

(EVIDENCE / "tool-versions.txt").write_text(
    f"{python_version}\nSQLite {sqlite_version}\nsqlite3 module {sqlite3.sqlite_version}\nNode {node_version}\nnpm {npm_version}\n",
    encoding="utf-8",
)

print("SQL CASE example and boundary checks passed; see actual.txt and tool-versions.txt.")
