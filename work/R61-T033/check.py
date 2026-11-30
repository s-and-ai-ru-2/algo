"""Run both published insertion-sort examples and check their documented results."""

from __future__ import annotations

import json
from pathlib import Path
import platform
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/extra/basic-dsa/array/arrays-insertionsort.md"
RESULTS = Path(__file__).resolve().parent / "results.json"

ORIGINAL_INPUT = [12, 11, 13, 5, 6]
EXPECTED_SORTED = [5, 6, 11, 12, 13]
EXPECTED_PASS_STATES = [
    [11, 12, 13, 5, 6],
    [11, 12, 13, 5, 6],
    [5, 11, 12, 13, 6],
    [5, 6, 11, 12, 13],
]
EXPECTED_CASES = {
    "empty": [],
    "single": [42],
    "alreadySorted": [1, 2, 3, 4],
    "reverseSorted": [1, 2, 3, 4],
    "duplicates": [-1, 2, 2, 3, 3],
}


def section(markdown: str, heading: str) -> str:
    pattern = rf"(?ms)^#+ {re.escape(heading)}\s*\n(.*?)(?=^#+ |\Z)"
    match = re.search(pattern, markdown)
    assert match, f"Could not find article section: {heading}"
    return match.group(1)


def published_example(markdown: str, heading: str) -> tuple[str, str]:
    contents = section(markdown, heading)
    code_blocks = re.findall(
        r"(?ms)^```javascript\s*\n(.*?)^```\s*$", contents
    )
    output_blocks = re.findall(r"(?ms)^```json\s*\n(.*?)^```\s*$", contents)
    assert len(code_blocks) == 1, (
        f"Expected one JavaScript example in '{heading}', got {len(code_blocks)}"
    )
    assert len(output_blocks) == 1, (
        f"Expected one JSON expected-output block in '{heading}', got {len(output_blocks)}"
    )
    return code_blocks[0].strip() + "\n", output_blocks[0].strip() + "\n"


def execute(label: str, source: str) -> str:
    result = subprocess.run(
        ["node", "-e", source],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    print(f"Executed the published {label} JavaScript example.")
    return result.stdout


def assert_output_matches(label: str, actual: str, expected: str) -> None:
    try:
        matches = json.loads(actual) == json.loads(expected)
    except json.JSONDecodeError:
        matches = actual.strip() == expected.strip()
    assert matches, (
        f"{label} output differs from the article.\n"
        f"Expected:\n{expected}\nActual:\n{actual}"
    )


def main() -> None:
    markdown = ARTICLE.read_text(encoding="utf-8")
    method_sources = {
        "key_and_shift": "Method 1: key and shift (existing implementation)",
        "adjacent_swaps": "Method 2: adjacent swaps",
    }
    outputs = {}
    evidence = {}

    for name, heading in method_sources.items():
        source, expected = published_example(markdown, heading)
        actual = execute(name.replace("_", " "), source)
        assert_output_matches(name, actual, expected)
        observed = json.loads(actual)
        documented = json.loads(expected)
        assert observed == documented, f"{name} JSON output does not match its published result"
        assert observed["original"]["input"] == ORIGINAL_INPUT
        assert observed["original"]["sorted"] == EXPECTED_SORTED
        assert observed["original"]["passStates"] == EXPECTED_PASS_STATES
        assert observed["cases"] == EXPECTED_CASES
        outputs[name] = observed
        evidence[name] = {
            "source_code": source,
            "expected_output": expected,
            "actual_output": actual,
            "passed": True,
        }
        print(f"{name}: original fixture and all five boundary cases passed.")

    assert outputs["key_and_shift"]["original"]["input"] == outputs["adjacent_swaps"]["original"]["input"]
    assert outputs["key_and_shift"]["original"]["sorted"] == outputs["adjacent_swaps"]["original"]["sorted"]
    assert outputs["key_and_shift"]["cases"] == outputs["adjacent_swaps"]["cases"]
    print("Both methods produce identical outputs for every shared input.")

    try:
        assert_output_matches(
            "deliberately incorrect expected output",
            evidence["key_and_shift"]["actual_output"],
            evidence["key_and_shift"]["expected_output"] + "Incorrect result\n",
        )
    except AssertionError:
        print("The checker rejected a deliberately incorrect expected output.")
    else:
        raise AssertionError("The checker accepted a deliberately incorrect result")

    node_version = subprocess.run(
        ["node", "--version"], capture_output=True, text=True, check=True
    ).stdout.strip()
    report = {
        "article": str(ARTICLE.relative_to(ROOT)),
        "python_version": platform.python_version(),
        "node_version": node_version,
        "original_input": ORIGINAL_INPUT,
        "expected_sorted_output": EXPECTED_SORTED,
        "expected_pass_states": EXPECTED_PASS_STATES,
        "expected_boundary_cases": EXPECTED_CASES,
        "methods": evidence,
        "methods_match_on_all_cases": True,
        "deliberately_incorrect_expected_output_rejected": True,
        "checker_passed": True,
    }
    RESULTS.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"All insertion-sort checks passed. Evidence: {RESULTS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
