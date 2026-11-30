#!/usr/bin/env python3
"""Compile and run the C# example extracted from the article itself."""

from pathlib import Path
import os
import re
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/languages/csharp/csharp-9.md"
EVIDENCE = Path(__file__).resolve().parent


def fail(message: str) -> None:
    raise SystemExit(message)


text = ARTICLE.read_text(encoding="utf-8")
section_match = re.search(
    r"(?ms)^## 1\. What is an Interface\?\s*\n(.*?)(?=^## |\Z)", text
)
if not section_match:
    fail("Could not find the assigned article section.")
section = section_match.group(1)
example_match = re.search(
    r"```csharp\s*\n(.*?)\n```\s*\n\s*```text\s*\n(.*?)\n```",
    section,
    re.S,
)
if not example_match:
    fail("Expected a C# example followed by its published output.")
source, published_output = example_match.groups()
expected = (EVIDENCE / "expected.txt").read_text(encoding="utf-8")
if published_output + "\n" != expected:
    fail("expected.txt does not match the output published beside the code.")

dotnet = shutil.which("dotnet")
if not dotnet:
    fail("The .NET SDK is required. Install it, then rerun this checker.")

with tempfile.TemporaryDirectory(prefix="R61-T021-") as temp:
    project = Path(temp)
    runtime_env = {
        **os.environ,
        "DOTNET_NOLOGO": "1",
        "DOTNET_CLI_TELEMETRY_OPTOUT": "1",
        "DOTNET_CLI_HOME": str(project / ".dotnet-home"),
        "NUGET_PACKAGES": str(project / ".nuget"),
    }
    (project / "Program.cs").write_text(source + "\n", encoding="utf-8")
    (project / "Example.csproj").write_text(
        """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <LangVersion>9.0</LangVersion>
    <ImplicitUsings>disable</ImplicitUsings>
    <Nullable>disable</Nullable>
  </PropertyGroup>
</Project>
""",
        encoding="utf-8",
    )
    result = subprocess.run(
        [dotnet, "run", "--project", str(project / "Example.csproj"), "--configuration", "Release"],
        text=True,
        capture_output=True,
        check=False,
        env=runtime_env,
    )
    actual = result.stdout
    (EVIDENCE / "actual.txt").write_text(actual, encoding="utf-8")
    if result.returncode:
        (EVIDENCE / "stderr.txt").write_text(result.stderr, encoding="utf-8")
        fail(f"dotnet run failed with exit code {result.returncode}; see stderr.txt.")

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
dotnet_version = subprocess.run(
    [dotnet, "--version"], text=True, capture_output=True, check=True,
    env={**os.environ, "DOTNET_NOLOGO": "1", "DOTNET_CLI_HOME": str(EVIDENCE / ".dotnet-home")},
).stdout.strip()
python_version = subprocess.run(
    [shutil.which("python3") or "python3", "--version"],
    text=True,
    capture_output=True,
    check=True,
).stdout.strip()
(EVIDENCE / "tool-versions.txt").write_text(
    f"{python_version}\nNode {node_version}\nnpm {npm_version}\n.NET SDK {dotnet_version}\n",
    encoding="utf-8",
)
print("C# article example passed; see actual.txt and tool-versions.txt.")
