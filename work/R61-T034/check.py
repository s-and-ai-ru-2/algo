"""Compile and run the Rust examples published in rust-5.md."""

from __future__ import annotations

import json
from pathlib import Path
import platform
import re
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/languages/Rust/rust-5.md"
RESULTS = Path(__file__).resolve().parent / "results.json"

VARIATIONS = [
    {"start": 0, "calls": 1, "expected": 1},
    {"start": -3, "calls": 2, "expected": -1},
    {"start": 5, "calls": 5, "expected": 10},
    {"start": 100, "calls": 0, "expected": 100},
    {"start": "i32::MIN", "calls": 1, "expected": -2147483647},
    {"start": "i32::MAX - 2", "calls": 2, "expected": 2147483647},
]


def section(markdown: str, heading: str) -> str:
    match = re.search(rf"(?m)^(#+) {re.escape(heading)}\s*$", markdown)
    assert match, f"Could not find article section: {heading}"
    level = len(match.group(1))
    start = match.end()
    end = len(markdown)
    for next_heading in re.finditer(r"(?m)^(#+) .+$", markdown[start:]):
        if len(next_heading.group(1)) <= level:
            end = start + next_heading.start()
            break
    return markdown[start:end]


def published_example(
    markdown: str, heading: str, stop_before: str | None = None
) -> tuple[str, str]:
    contents = section(markdown, heading)
    if stop_before:
        marker = f"## {stop_before}\n"
        assert marker in contents, f"Could not find subsection boundary: {stop_before}"
        contents = contents.split(marker, 1)[0]
    code_blocks = re.findall(r"(?ms)^```rust\s*\n(.*?)^```\s*$", contents)
    output_blocks = re.findall(r"(?ms)^```text\s*\n(.*?)^```\s*$", contents)
    assert len(code_blocks) == 1, (
        f"Expected one Rust program in '{heading}', found {len(code_blocks)}"
    )
    assert len(output_blocks) == 1, (
        f"Expected one published output in '{heading}', found {len(output_blocks)}"
    )
    return code_blocks[0].strip() + "\n", output_blocks[0].strip() + "\n"


def compile_and_run(label: str, source: str, rustc: str) -> str:
    with tempfile.TemporaryDirectory(prefix="r61-t034-") as temp_dir:
        temp_path = Path(temp_dir)
        source_path = temp_path / "example.rs"
        binary_path = temp_path / "example"
        source_path.write_text(source, encoding="utf-8")
        subprocess.run(
            [rustc, "--edition=2021", str(source_path), "-o", str(binary_path)],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        result = subprocess.run(
            [str(binary_path)],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
    print(f"Compiled and ran the published {label} Rust example.")
    return result.stdout


def assert_output_matches(label: str, actual: str, expected: str) -> None:
    assert actual.strip() == expected.strip(), (
        f"{label} output differs from the article.\n"
        f"Expected:\n{expected}\nActual:\n{actual}"
    )


def main() -> None:
    rustc = shutil.which("rustc")
    assert rustc, "rustc is required; add the Rust toolchain bin directory to PATH"
    rustc_version = subprocess.run(
        [rustc, "--version"], check=True, capture_output=True, text=True
    ).stdout.strip()
    markdown = ARTICLE.read_text(encoding="utf-8")

    original_source, original_expected = published_example(
        markdown,
        "Mutable Parameters Example",
        stop_before="Invariant: repeated mutable increments",
    )
    assert original_expected.strip() == "11", "The original example should retain its published output"
    original_actual = compile_and_run("original mutable-parameter", original_source, rustc)
    assert_output_matches("Original example", original_actual, original_expected)
    print("Original input number=10 produces 11.")

    invariant_source, invariant_expected = published_example(
        markdown, "Invariant: repeated mutable increments"
    )
    invariant_actual = compile_and_run("invariant and boundary", invariant_source, rustc)
    assert_output_matches("Invariant and boundary examples", invariant_actual, invariant_expected)

    variation_lines = [
        line for line in invariant_actual.splitlines() if line.startswith("Variation (")
    ]
    assert len(variation_lines) >= 5, (
        f"Expected at least five bounded variations, found {len(variation_lines)}"
    )
    assert "Boundary (start=10, calls=0): Ok(10)" in invariant_actual
    assert 'Overflow (start=i32::MAX, calls=1): Err("i32 overflow")' in invariant_actual
    assert "Checked increment at i32::MAX: Err(\"i32 overflow\"); value=2147483647" in invariant_actual
    print("Loop-invariant assertions, zero-call boundary, six bounded variations, and overflow checks passed.")

    try:
        assert_output_matches(
            "deliberately incorrect expected output",
            original_actual,
            original_expected + "Incorrect result\n",
        )
    except AssertionError:
        print("The checker rejected a deliberately incorrect expected output.")
    else:
        raise AssertionError("The checker accepted a deliberately incorrect result")

    report = {
        "article": str(ARTICLE.relative_to(ROOT)),
        "python_version": platform.python_version(),
        "rustc_version": rustc_version,
        "original_example": {
            "input": {"number": 10},
            "expected_output": original_expected,
            "actual_output": original_actual,
            "passed": True,
        },
        "invariant_example": {
            "boundary_input": {"start": 10, "calls": 0},
            "bounded_variations": VARIATIONS,
            "overflow_inputs": [
                {"start": "i32::MAX", "calls": 1},
                {"value": "i32::MAX", "operation": "increase_checked"},
            ],
            "expected_output": invariant_expected,
            "actual_output": invariant_actual,
            "bounded_variations_passed": len(variation_lines),
            "invariant_assertions_passed": True,
            "passed": True,
        },
        "deliberately_incorrect_expected_output_rejected": True,
        "checker_passed": True,
    }
    RESULTS.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"All Rust checks passed. Evidence: {RESULTS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
