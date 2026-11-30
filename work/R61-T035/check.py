"""Extract and execute the LSTM example published in the Markdown article."""

from __future__ import annotations

import ast
import importlib.util
import json
import math
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/extra/machine-learning/Long_Short_Term_Memory.md"
RESULTS = Path(__file__).resolve().parent / "results.json"

VARIATIONS = [
    {"input": "", "vocabulary_size": 0, "score": 0.119203, "sentiment": "Negative"},
    {"input": "a", "vocabulary_size": 1, "score": 0.519558, "sentiment": "Positive"},
    {"input": "ab", "vocabulary_size": 2, "score": 0.657792, "sentiment": "Positive"},
    {"input": "aaaa", "vocabulary_size": 1, "score": 0.846894, "sentiment": "Positive"},
    {
        "input": "This movie was fantastic",
        "vocabulary_size": 15,
        "score": 0.584898,
        "sentiment": "Positive",
    },
]


def extract_published_example(markdown: str) -> tuple[str, str]:
    heading = re.search(r"(?m)^### Example:\s*$", markdown)
    assert heading, "Could not find the article's Example section"
    section_start = heading.end()
    section_end = len(markdown)
    inside_fence = False
    offset = section_start
    for line in markdown[section_start:].splitlines(keepends=True):
        if line.lstrip().startswith("```"):
            inside_fence = not inside_fence
        elif not inside_fence and re.match(r"^#{1,3} .+$", line.rstrip("\n")):
            section_end = offset
            break
        offset += len(line)
    section = markdown[section_start:section_end]

    code_blocks = re.findall(r"(?ms)^```python\s*\n(.*?)^```\s*$", section)
    output_blocks = re.findall(r"(?ms)^```text\s*\n(.*?)^```\s*$", section)
    assert len(code_blocks) == 1, (
        f"Expected one published Python example, found {len(code_blocks)}"
    )
    assert len(output_blocks) == 1, (
        f"Expected one published output block, found {len(output_blocks)}"
    )
    return code_blocks[0].strip() + "\n", output_blocks[0].strip() + "\n"


def execute(source: str) -> str:
    """Run extracted article code; propagate Python execution failures."""
    with tempfile.TemporaryDirectory(prefix="r61-t035-") as temp_dir:
        program = Path(temp_dir) / "published_lstm_example.py"
        program.write_text(source, encoding="utf-8")
        try:
            result = subprocess.run(
                [sys.executable, str(program)],
                cwd=ROOT,
                check=True,
                capture_output=True,
                text=True,
            )
        except subprocess.CalledProcessError as error:
            if error.stderr:
                print(error.stderr, file=sys.stderr, end="")
            raise
    return result.stdout


def assert_output_matches(actual: str, expected: str) -> None:
    assert actual == expected, (
        "Published LSTM output differs from the article.\n"
        f"Expected:\n{expected}\nActual:\n{actual}"
    )


def main() -> None:
    markdown = ARTICLE.read_text(encoding="utf-8")
    source, expected_output = extract_published_example(markdown)

    # The example has no random or framework dependency; its only import is math.
    imported_modules = {
        alias.name.split(".", 1)[0]
        for node in ast.walk(ast.parse(source))
        if isinstance(node, (ast.Import, ast.ImportFrom))
        for alias in (node.names if isinstance(node, ast.Import) else [node])
    }
    assert imported_modules == {"math"}, (
        f"Unexpected example dependencies: {sorted(imported_modules)}"
    )
    assert "sorted(set(text))" in source, "Character vocabulary must have a stable order"
    assert "hidden_state = 0.0" in source and "cell_state = 0.0" in source, (
        "Each invocation must initialize its recurrent state locally"
    )
    assert all(
        marker not in source
        for marker in ("random.", "np.random", "tf.random", "os.environ")
    ), "The example must not rely on hidden random or environment state"

    actual_output = execute(source)
    assert_output_matches(actual_output, expected_output)
    print("The extracted original input and empty-sequence boundary match the published output.")

    # Run the exact published program in separate processes to catch process-level drift.
    repeated_outputs = [execute(source) for _ in range(2)]
    assert all(output == actual_output for output in repeated_outputs), (
        "Identical executions produced different output"
    )
    print("Three separate executions produced byte-for-byte identical output.")

    # Append assertions that call the published function; this does not reimplement it.
    fixture_data = json.dumps(VARIATIONS)
    harness = f"""
import json
fixtures = {fixture_data}
variation_results = []
for fixture in fixtures:
    text = fixture["input"]
    first = run_lstm(text)
    second = run_lstm(text)
    assert first == second, f"Repeated call changed state for {{text!r}}"
    vocabulary_size, first_state, final_state, score, sentiment = first
    assert vocabulary_size == fixture["vocabulary_size"]
    assert math.isclose(score, fixture["score"], abs_tol=0.000001)
    assert sentiment == fixture["sentiment"]
    assert math.isfinite(score) and 0.0 <= score <= 1.0
    assert math.isfinite(first_state[0]) and math.isfinite(first_state[1])
    assert math.isfinite(final_state[0]) and math.isfinite(final_state[1])
    assert -1.0 <= first_state[0] <= 1.0
    assert -1.0 <= final_state[0] <= 1.0
    variation_results.append({{"input": text, "score": score, "sentiment": sentiment}})

assert run_lstm("")[1] == (0.0, 0.0)
before = run_lstm("This movie was fantastic")
run_lstm("another sequence")
after = run_lstm("This movie was fantastic")
assert before == after, "A previous input leaked shared state"
print("VARIATION_RESULTS=" + json.dumps(variation_results, sort_keys=True))
"""
    extended_output = execute(source + "\n" + harness)
    published_prefix, marker, variation_json = extended_output.partition(
        "VARIATION_RESULTS="
    )
    assert marker, "The bounded-input assertion harness did not report its results"
    assert_output_matches(published_prefix, expected_output)
    actual_variations = json.loads(variation_json.strip().splitlines()[-1])
    print(f"Boundary and {len(VARIATIONS) - 1} additional bounded inputs passed.")
    print("Repeated calls and call-order checks found no shared mutable state.")

    # Confirm the output matcher rejects an intentionally incorrect published result.
    try:
        assert_output_matches(actual_output, expected_output + "Incorrect result\n")
    except AssertionError:
        wrong_result_rejected = True
    else:
        raise AssertionError("The checker accepted an intentionally incorrect output")
    print("The checker rejected a deliberately incorrect expected output.")

    previous_report = json.loads(RESULTS.read_text(encoding="utf-8")) if RESULTS.exists() else {}
    dependencies = {
        "required": {"math": "Python standard library"},
        "numpy_installed": importlib.util.find_spec("numpy") is not None,
        "tensorflow_installed": importlib.util.find_spec("tensorflow") is not None,
    }
    report = {
        "article": str(ARTICLE.relative_to(ROOT)),
        "python_version": platform.python_version(),
        "dependencies": dependencies,
        "process_global_state": {
            "modified": False,
            "restoration_required": False,
            "result": "not_applicable_no_global_settings_changed",
        },
        "original_example": {
            "input": "This movie was fantastic",
            "expected_output": expected_output,
            "actual_output": actual_output,
            "passed": True,
        },
        "boundary_example": {
            "input": "",
            "expected_state": {"hidden": 0.0, "cell": 0.0},
            "expected_sentiment": "Negative",
            "actual_result": actual_variations[0],
            "passed": True,
        },
        "bounded_variations": {
            "fixtures": VARIATIONS,
            "actual_results": actual_variations,
            "passed": True,
        },
        "reproducibility": {
            "separate_process_runs": 3,
            "outputs_identical": True,
            "same_input_after_other_input_identical": True,
        },
        "deliberately_incorrect_expected_output_rejected": wrong_result_rejected,
        "documentation_build": previous_report.get("documentation_build", "not_run"),
        "checker_passed": True,
    }
    RESULTS.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"All LSTM checks passed. Evidence: {RESULTS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
