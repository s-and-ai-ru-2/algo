#!/usr/bin/env python3
"""Check the article's actual HTML forms against one shared fixture."""

from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import urlencode


ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/languages/php/php-12.md"
EVIDENCE = Path(__file__).resolve().parent


class FormParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.forms = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "form":
            self.current = {
                "method": attrs.get("method", "get").lower(),
                "action": attrs.get("action", ""),
                "fields": [],
            }
        elif tag == "input" and self.current is not None and attrs.get("name"):
            self.current["fields"].append(attrs["name"])

    def handle_endtag(self, tag):
        if tag == "form" and self.current is not None:
            self.forms.append(self.current)
            self.current = None


def fail(message: str) -> None:
    raise SystemExit(message)


text = ARTICLE.read_text(encoding="utf-8")
section_match = re.search(
    r"(?ms)^## A Simple HTML Form\s*(.*?)(?=^## Processing Form Data)", text
)
if not section_match:
    fail("Could not find the assigned article section.")
section = section_match.group(1)
html_blocks = re.findall(r"```html\s*\n(.*?)\n```", section, re.S)
output_match = re.search(r"```text\s*\n(.*?)\n```", section, re.S)
if len(html_blocks) != 2 or not output_match:
    fail("Expected the published POST form, GET alternative, and encoded output.")

forms = []
for source in html_blocks:
    parser = FormParser()
    parser.feed(source)
    if len(parser.forms) != 1:
        fail("Each published HTML example must contain exactly one form.")
    forms.append(parser.forms[0])
post_form, get_form = forms
expected_names = ["name", "email"]
for form, method in ((post_form, "post"), (get_form, "get")):
    if form["method"] != method or form["action"] != "welcome.php":
        fail(f"Expected the {method.upper()} form to submit to welcome.php.")
    if form["fields"] != expected_names:
        fail(f"The {method.upper()} form fields do not match the shared fixture.")

fixture = json.loads((EVIDENCE / "fixture.json").read_text(encoding="utf-8"))
if list(fixture) != expected_names:
    fail("fixture.json must contain the form fields in the published order.")
encoded = urlencode([(name, fixture[name]) for name in expected_names])
expected = (
    f"POST /welcome.php body: {encoded}\n"
    f"GET /welcome.php?{encoded}\n"
)
published = output_match.group(1) + "\n"
recorded_expected = (EVIDENCE / "expected.txt").read_text(encoding="utf-8")
if published != expected or recorded_expected != expected:
    fail("Published output or expected.txt differs from the serialized fixture.")
(EVIDENCE / "actual.txt").write_text(expected, encoding="utf-8")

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
python_version = subprocess.run(
    [shutil.which("python3") or "python3", "--version"],
    text=True,
    capture_output=True,
    check=True,
).stdout.strip()
(EVIDENCE / "tool-versions.txt").write_text(
    f"{python_version}\nNode {node_version}\nnpm {npm_version}\nHTML parser: Python standard library\n",
    encoding="utf-8",
)
print("POST and GET forms passed against the same fixture; see actual.txt.")
