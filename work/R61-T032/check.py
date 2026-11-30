"""Execute the Priority Scheduling examples published in the Markdown article."""

from __future__ import annotations

import json
from pathlib import Path
import platform
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/extra/algorithms/Scheduling Algorithms/PriorityScheduling.md"
RESULTS = Path(__file__).resolve().parent / "results.json"


def section(markdown: str, heading: str) -> str:
    pattern = rf"(?ms)^#+ {re.escape(heading)}\s*\n(.*?)(?=^#+ |\Z)"
    match = re.search(pattern, markdown)
    assert match, f"Missing Markdown section: {heading}"
    return match.group(1)


def code_block(markdown: str, heading: str) -> str:
    blocks = re.findall(r"(?ms)^```python\s*\n(.*?)^```\s*$", section(markdown, heading))
    assert len(blocks) == 1, f"Expected one Python block in '{heading}', found {len(blocks)}"
    return blocks[0].strip() + "\n"


def expected_output(markdown: str, heading: str) -> str:
    blocks = re.findall(r"(?ms)^```text\s*\n(.*?)^```\s*$", section(markdown, heading))
    assert len(blocks) == 1, f"Expected one text output in '{heading}', found {len(blocks)}"
    return blocks[0].strip() + "\n"


def execute(label: str, implementation: str, example: str) -> str:
    # Both pieces come directly from the article; the checker contains no scheduler copy.
    source = implementation + "\n" + example
    result = subprocess.run(
        [sys.executable, "-c", source],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    print(f"Executed published {label} example.")
    return result.stdout


def assert_output_matches(label: str, actual: str, expected: str) -> None:
    assert actual.strip() == expected.strip(), (
        f"{label} output does not match the article.\n"
        f"Expected:\n{expected}\nActual:\n{actual}"
    )


def main() -> None:
    markdown = ARTICLE.read_text(encoding="utf-8")
    implementation = code_block(markdown, "Reusable implementation")

    examples = {
        "original": ("Original worked example", "Example Output"),
        "boundary": ("Boundary case: one process", "Boundary case: one process"),
        "equal_priority_tie": ("Equal-priority tie case", "Equal-priority tie case"),
    }
    results = {}
    for name, (code_heading, output_heading) in examples.items():
        example = code_block(markdown, code_heading)
        expected = expected_output(markdown, output_heading)
        actual = execute(name.replace("_", " "), implementation, example)
        assert_output_matches(name, actual, expected)
        results[name] = {
            "input_code": example,
            "expected_output": expected,
            "actual_output": actual,
            "passed": True,
        }
        print(f"{name}: execution order, waiting/turnaround times, and averages match.")

    # Confirm that the comparison fails if an incorrect expected result is supplied.
    try:
        assert_output_matches(
            "deliberately incorrect expected result",
            results["original"]["actual_output"],
            results["original"]["expected_output"] + "Incorrect result\n",
        )
    except AssertionError:
        print("Deliberately incorrect expected output was rejected.")
    else:
        raise AssertionError("Checker accepted a deliberately incorrect expected result")

    report = {
        "article": str(ARTICLE.relative_to(ROOT)),
        "python_version": platform.python_version(),
        "reusable_implementation_from_markdown": implementation,
        "examples": results,
        "deliberately_incorrect_expected_result_rejected": True,
        "checker_passed": True,
    }
    RESULTS.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"All examples passed. Evidence written to {RESULTS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
