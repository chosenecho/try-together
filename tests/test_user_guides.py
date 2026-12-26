"""Guard the public entry points without installing adjacent plugins."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FORMS = ROOT / ".github/ISSUE_TEMPLATE"
ISSUES = "https://github.com/ChosenEcho/try-together/issues/new"
SOURCE = "https://chosenecho.github.io/dsh-plugin-index/index.json"


def read(relative):
    return (ROOT / relative).read_text(encoding="utf8")


def members():
    rows = re.findall(
        r"^\| (一起\S+) · [^|]+ \| \[([\w-]+)\]\(https://github\.com/ChosenEcho/\2\) "
        r"\| `(dsh-[\w-]+)` \|$", read("README.md"), re.M)
    assert len(rows) == 6
    return rows


def test_installation_and_privacy_cover_current_members():
    home = read("README.md")
    guide = read("document/install.md")
    privacy = read("document/privacy.md")
    for slug in ("install", "privacy", "faq"):
        assert f"](document/{slug}.md)" in home
    for text in (home, guide, read("document/faq.md")):
        assert SOURCE in text and ISSUES + "/choose" in text
    for name, repo, package in members():
        link = f"[{name}](https://github.com/ChosenEcho/{repo}#readme)"
        assert link in home and f"{link} | `{package}`" in guide
        assert f"## {name}\n" in privacy
    for old in ("writing", "reading", "drawing", "clarify", "local-dictation", "explore-together"):
        assert f"`dsh-{old}`" in guide


def test_forms_match_faq_and_never_require_file_uploads():
    config = yaml.safe_load((FORMS / "config.yml").read_text(encoding="utf8"))
    assert config["contact_links"][0]["url"].endswith("/document/faq.md")
    faq = read("document/faq.md")
    linked = set(re.findall(re.escape(ISSUES) + r"\?template=([\w-]+\.yml)", faq))
    assert linked == {f.name for f in FORMS.glob("*.yml") if f.name != "config.yml"}
    assert {"problem.yml", "recovery.yml", "suggestion.yml"} <= linked
    for file in linked:
        form = yaml.safe_load((FORMS / file).read_text(encoding="utf8"))
        assert form["name"] and form["description"] and form["title"].strip()
        assert "公开" in form["body"][0]["attributes"]["value"]
        fields = [f for f in form["body"] if f["type"] != "markdown"]
        assert len({f["id"] for f in fields}) == len(fields)
        assert all(f["type"] in {"input", "textarea", "dropdown", "checkboxes"} for f in fields)
        assert all(f["attributes"]["label"] for f in fields)
        products = next(f for f in fields if f["id"] == "product")
        assert products["validations"]["required"] is True
        assert {name for name, _, _ in members()} <= set(products["attributes"]["options"])
        assert fields[-1]["id"] == "redacted"
        assert fields[-1]["attributes"]["options"][0]["required"] is True
