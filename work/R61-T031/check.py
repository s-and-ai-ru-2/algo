#!/usr/bin/env python3
"""Execute the article's Python fences and check their published results."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/extra/machine-learning/HierarchialClustering.md"
EVIDENCE = Path(__file__).resolve().parent
VENV_PYTHON = EVIDENCE / ".venv/bin/python"


def extract_python_fences(markdown: str) -> list[str]:
    return re.findall(r"^```python\s*\n(.*?)^```\s*$", markdown, re.MULTILINE | re.DOTALL)


def main() -> None:
    fences = extract_python_fences(ARTICLE.read_text())
    assert len(fences) == 2, f"Expected 2 executable Python fences, got {len(fences)}"

    # Save the actual extracted input so the exact tested source is reviewable.
    source = "\n\n# --- Next Python fence ---\n\n".join(fences)
    (EVIDENCE / "input.py.txt").write_text(source)

    source += "\nimport json as _json\nprint('CHECK_JSON:' + _json.dumps({'point_count': len(data), 'minimum_distance': float(distance_matrix[0]), 'worked_clusters': clusters.tolist(), 'identical_distance': float(identical_distances[0]), 'identical_merge_distance': float(identical_linkage[0, 2]), 'identical_clusters': identical_clusters.tolist()}))\n"
    source_path = EVIDENCE / "extracted.py"
    source_path.write_text(source)
    run_env = dict(__import__("os").environ)
    run_env["MPLBACKEND"] = "Agg"
    result = subprocess.run(
        [str(VENV_PYTHON), str(source_path)],
        cwd=ROOT,
        env=run_env,
        check=True,
        capture_output=True,
        text=True,
    )
    output_lines = result.stdout.splitlines()
    import json
    metadata = json.loads(next(line for line in output_lines if line.startswith("CHECK_JSON:")).removeprefix("CHECK_JSON:"))
    actual = "\n".join(line for line in output_lines if not line.startswith("CHECK_JSON:")) + "\n"
    (EVIDENCE / "actual.txt").write_text(actual)

    expected = (
        "Cluster Assignments: [1 1 1 2 2 2 2]\n"
        "Pairwise Distance: [0.]\n"
        "Merge Distance: 0.0\n"
        "Cluster Assignments: [1 1]\n"
    )
    (EVIDENCE / "expected.txt").write_text(expected)
    assert actual == expected, f"Output mismatch\nExpected:\n{expected}\nActual:\n{actual}"

    # Assert values computed by the extracted article code, not a copied example.
    assert metadata["point_count"] == 7
    assert abs(metadata["minimum_distance"] - 2**0.5) < 1e-12
    assert metadata["worked_clusters"] == [1, 1, 1, 2, 2, 2, 2]
    assert metadata["identical_distance"] == 0.0
    assert metadata["identical_merge_distance"] == 0.0
    assert metadata["identical_clusters"] == [1, 1]

    # Prove the expected-output assertion rejects a deliberate wrong result.
    wrong = actual.replace("[1 1 1 2 2 2 2]", "[1 1 1 2 1 2 2]", 1)
    try:
        assert wrong == expected
    except AssertionError:
        (EVIDENCE / "deliberate-failure.txt").write_text(
            "PASS: assertion rejected deliberately incorrect cluster output.\n"
            f"Incorrect output line: {wrong.splitlines()[0]}\n"
        )
    else:
        raise AssertionError("Deliberately incorrect result unexpectedly passed")

    versions = subprocess.run(
        [str(VENV_PYTHON), "-c", "import sys,numpy,scipy,matplotlib; print('Python',sys.version.split()[0]); print('NumPy',numpy.__version__); print('SciPy',scipy.__version__); print('Matplotlib',matplotlib.__version__)"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    (EVIDENCE / "versions.txt").write_text(
        f"Checker runtime: {sys.version.split()[0]}\n" + versions + f"Node: {subprocess.run(['node', '--version'], check=True, capture_output=True, text=True).stdout.strip()}\n" + f"npm: {subprocess.run(['npm', '--version'], check=True, capture_output=True, text=True).stdout.strip()}\n"
    )
    print("PASS: extracted article code matches expected output and assertions.")
    print("PASS: deliberately incorrect output was rejected.")
    print(actual, end="")


if __name__ == "__main__":
    main()
