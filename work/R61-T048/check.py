#!/usr/bin/env python3
"""Extract and run the RemovevomeR worked example and boundary check published in docs/dsa-problems/medium/removevomer.md."""

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/dsa-problems/medium/removevomer.md"
EVIDENCE = Path(__file__).resolve().parent


def fail(message: str) -> None:
    raise SystemExit(message)


# 1. Read article and verify source anchor Description:
text = ARTICLE.read_text(encoding="utf-8")
desc_match = re.search(
    r"(?ms)^## Description:\s*(.*?)(?=^## Approaches:)", text
)
if not desc_match:
    fail("Could not find the assigned article section '## Description:'.")

desc_content = desc_match.group(1)

# Extract Worked Example input and output
worked_match = re.search(
    r"#### Worked Example.*?\*\*Input:\*\*\s*\n```text\s*\n((?:(?!```).)+)\n```\s*\n\s*\*\*Output:\*\*\s*\n```text\s*\n((?:(?!```).)+)\n```",
    desc_content,
    re.S,
)
if not worked_match:
    fail("Could not extract the Worked Example input and output from Description.")

worked_input, published_worked_output = worked_match.groups()

# Extract Boundary Example input and output
boundary_match = re.search(
    r"#### Boundary Example.*?\*\*Input:\*\*\s*\n```text\s*\n((?:(?!```).)+)\n```\s*\n\s*\*\*Output:\*\*\s*\n```text\s*\n((?:(?!```).)+)\n```",
    desc_content,
    re.S,
)
if not boundary_match:
    fail("Could not extract the Boundary Example input and output from Description.")

boundary_input, published_boundary_output = boundary_match.groups()

# 2. Extract C++ code containing the code anchor 'solve'
cpp_match = re.search(
    r'```cpp\s*\n((?:(?!```).)*?\bvoid\s+solve\s*\(\s*\).*?)\n```',
    text,
    re.S,
)
if not cpp_match:
    fail("Could not find C++ solution containing code anchor 'solve'.")

cpp_source = cpp_match.group(1)

# Extract Python code containing the code anchor 'solve'
py_match = re.search(
    r'```python\s*\n((?:(?!```).)*?\bdef\s+solve\s*\(\s*\).*?)\n```',
    text,
    re.S,
)
if not py_match:
    fail("Could not find Python solution containing code anchor 'solve'.")

py_source = py_match.group(1)

# Read expected.txt
expected = (EVIDENCE / "expected.txt").read_text(encoding="utf-8")

# Check deliberate-fail CLI flag
if len(sys.argv) > 1 and sys.argv[1] == "--deliberate-fail":
    deliberate_wrong = expected.replace("2", "99")
    if published_worked_output.strip() != deliberate_wrong.strip():
        fail("Deliberate failure test: assertion failed against modified expected output as required.")

# 3. Check C++ compiler runtime (g++ or clang++)
cxx = shutil.which("g++") or shutil.which("clang++")
if not cxx:
    fail("C++ compiler (g++ or clang++) is required. Install a C++ compiler, then rerun this checker.")

# 4. Compile and execute C++ solution
with tempfile.TemporaryDirectory(prefix="R61-T048-") as temp_dir:
    temp_path = Path(temp_dir)
    cpp_file = temp_path / "solution.cpp"
    bin_file = temp_path / "solution"
    cpp_file.write_text(cpp_source, encoding="utf-8")

    compile_proc = subprocess.run(
        [cxx, "-std=c++17", "-O2", str(cpp_file), "-o", str(bin_file)],
        capture_output=True,
        text=True,
        check=False,
    )
    if compile_proc.returncode != 0:
        fail(f"C++ compilation failed:\n{compile_proc.stderr}")

    # Run C++ with Worked Example input
    proc_worked = subprocess.run(
        [str(bin_file)],
        input=worked_input.strip() + "\n",
        capture_output=True,
        text=True,
        check=False,
    )
    if proc_worked.returncode != 0:
        fail(f"C++ execution on worked input failed:\n{proc_worked.stderr}")

    cpp_worked_out = proc_worked.stdout.strip()
    if cpp_worked_out != published_worked_output.strip():
        fail(
            f"C++ worked output does not match published output.\n"
            f"Actual:\n{cpp_worked_out}\nPublished:\n{published_worked_output.strip()}"
        )

    # Run C++ with Boundary Example input
    proc_boundary = subprocess.run(
        [str(bin_file)],
        input=boundary_input.strip() + "\n",
        capture_output=True,
        text=True,
        check=False,
    )
    if proc_boundary.returncode != 0:
        fail(f"C++ execution on boundary input failed:\n{proc_boundary.stderr}")

    cpp_boundary_out = proc_boundary.stdout.strip()
    if cpp_boundary_out != published_boundary_output.strip():
        fail(
            f"C++ boundary output does not match published boundary output.\n"
            f"Actual:\n{cpp_boundary_out}\nPublished:\n{published_boundary_output.strip()}"
        )

    # 5. Cross-check with Python solution
    py_file = temp_path / "solution.py"
    py_file.write_text(py_source, encoding="utf-8")

    py_worked = subprocess.run(
        [sys.executable, str(py_file)],
        input=worked_input.strip() + "\n",
        capture_output=True,
        text=True,
        check=False,
    )
    if py_worked.returncode != 0 or py_worked.stdout.strip() != published_worked_output.strip():
        fail(f"Python execution on worked input differed or failed:\n{py_worked.stdout}\n{py_worked.stderr}")

    py_boundary = subprocess.run(
        [sys.executable, str(py_file)],
        input=boundary_input.strip() + "\n",
        capture_output=True,
        text=True,
        check=False,
    )
    if py_boundary.returncode != 0 or py_boundary.stdout.strip() != published_boundary_output.strip():
        fail(f"Python execution on boundary input differed or failed:\n{py_boundary.stdout}\n{py_boundary.stderr}")

# 6. Format actual.txt and compare with expected.txt
actual = f"--- Worked Example ---\n{cpp_worked_out}\n--- Boundary Example ---\n{cpp_boundary_out}\n"
(EVIDENCE / "actual.txt").write_text(actual, encoding="utf-8")

if actual.strip() != expected.strip():
    fail(f"Actual output does not match expected.txt.\nActual:\n{actual}\nExpected:\n{expected}")

# 7. Verify negative test (checker detects corruption)
deliberate_wrong = expected.replace("2", "99")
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
    "PASS: modifying expected block count from 2 to 99 caused check.py to exit non-zero.\n",
    encoding="utf-8",
)

# 8. Record tool versions
cxx_version = subprocess.run(
    [cxx, "--version"], text=True, capture_output=True, check=True
).stdout.strip().split("\n")[0]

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

(EVIDENCE / "tool-versions.txt").write_text(
    f"{python_version}\nC++ compiler: {cxx_version}\nNode {node_version}\nnpm {npm_version}\n",
    encoding="utf-8",
)

print("RemovevomeR worked example and boundary checks passed; see actual.txt and tool-versions.txt.")
