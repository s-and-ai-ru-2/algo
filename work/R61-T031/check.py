"""Execute the Python examples and compare them with their published output."""

from __future__ import annotations

import importlib.metadata
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/extra/machine-learning/HierarchialClustering.md"
RESULTS = Path(__file__).resolve().parent / "results.json"


def section_text(markdown: str, heading: str) -> str:
    """Return one named example section from the actual Markdown source."""
    pattern = rf"(?ms)^#### {re.escape(heading)}\s*\n(.*?)(?=^#### |^### |^## |\Z)"
    match = re.search(pattern, markdown)
    assert match, f"Could not find the '{heading}' section in {ARTICLE}"
    return match.group(1)


def published_example(markdown: str, heading: str) -> tuple[str, str]:
    section = section_text(markdown, heading)
    fences = re.findall(r"(?ms)^```([A-Za-z0-9_-]*)\s*\n(.*?)^```\s*$", section)
    python_blocks = [body for language, body in fences if language == "python"]
    text_blocks = [body for language, body in fences if language == "text"]
    assert len(python_blocks) == 1, (
        f"Expected one executable Python block in '{heading}', got {len(python_blocks)}"
    )
    assert len(text_blocks) == 1, (
        f"Expected one published text output block in '{heading}', got {len(text_blocks)}"
    )
    return python_blocks[0].strip() + "\n", text_blocks[0].strip() + "\n"


def execute_example(label: str, code: str) -> str:
    """Execute the extracted Markdown code and return its standard output."""
    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"  # Keep the documented plots runnable without a GUI.
    try:
        completed = subprocess.run(
            [sys.executable, "-c", code],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            check=True,
        )
    except subprocess.CalledProcessError as error:
        if error.stdout:
            print(error.stdout, end="")
        if error.stderr:
            print(error.stderr, end="", file=sys.stderr)
        raise
    print(f"Executed {label} from the Markdown source.")
    return completed.stdout


def assert_published_output(label: str, actual: str, expected: str) -> None:
    assert actual.strip() == expected.strip(), (
        f"{label} output differs from its published expected output.\n"
        f"Expected:\n{expected}\nActual:\n{actual}"
    )


def main() -> None:
    markdown = ARTICLE.read_text(encoding="utf-8")

    original_code, original_expected = published_example(markdown, "Original worked example")
    boundary_code, boundary_expected = published_example(markdown, "Boundary example: two observations at the cut distance")

    original_actual = execute_example("original worked example", original_code)
    assert_published_output("Original worked example", original_actual, original_expected)
    print("Original example output and two-cluster structure match.")

    boundary_actual = execute_example("boundary example", boundary_code)
    assert_published_output("Boundary example", boundary_actual, boundary_expected)
    print("Boundary example verifies the below-threshold and exact-threshold cases.")

    # Prove the assertion used above rejects an intentionally wrong result.
    try:
        assert_published_output(
            "Deliberate wrong-result check",
            original_actual,
            original_expected + "Deliberately incorrect result\n",
        )
    except AssertionError:
        print("Deliberately incorrect expected output is rejected.")
    else:
        raise AssertionError("The checker accepted a deliberately incorrect result")

    versions = {
        "python": platform.python_version(),
        "numpy": importlib.metadata.version("numpy"),
        "scipy": importlib.metadata.version("scipy"),
        "matplotlib": importlib.metadata.version("matplotlib"),
    }
    report = {
        "article": str(ARTICLE.relative_to(ROOT)),
        "tool_versions": versions,
        "original_example": {
            "input_code": original_code,
            "expected_output": original_expected,
            "actual_output": original_actual,
            "passed": True,
        },
        "boundary_example": {
            "input_code": boundary_code,
            "expected_output": boundary_expected,
            "actual_output": boundary_actual,
            "passed": True,
        },
        "deliberately_incorrect_result_rejected": True,
    }
    RESULTS.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"All documented examples passed. Tool versions and evidence: {RESULTS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
