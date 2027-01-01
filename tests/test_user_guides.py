"""Guard the public entry points without installing adjacent plugins."""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FORMS = ROOT / ".github/ISSUE_TEMPLATE"
ISSUES = "https://github.com/ChosenEcho/try-together/issues/new"
SOURCE = "https://raw.githubusercontent.com/ChosenEcho/try-together/main/index.json"


def read(relative):
    return (ROOT / relative).read_text(encoding="utf8")


def members():
    rows = re.findall(
        r"^\| (一起\S+) · [^|]+ \| \[([\w-]+)\]\(https://github\.com/ChosenEcho/\2\) "
        r"\| `(dsh-[\w-]+)` \|$", read("README.md"), re.M)
    assert len(rows) == 13
    return rows


def test_installation_and_privacy_cover_current_members():
    home = read("README.md")
    privacy = read("document/privacy.md")
    for slug in ("privacy", "faq"):
        assert f"](document/{slug}.md)" in home
    for name, repo, _ in members():
        link = f"[{name}](https://github.com/ChosenEcho/{repo}#readme)"
        assert link in home
        assert f"## {name}\n" in privacy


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


def test_desktop_showcase_covers_inaugural_six_plugins():
    folder = ROOT / "document/showcase"
    gallery = read("document/showcase/README.md")
    assert "](document/showcase/README.md)" in read("README.md")
    assert "](showcase/README.md)" in read("document/README.md")
    assert set(re.findall(r"^## (.+)$", gallery, re.M)) == {
        "一起听写", "一起说清", "一起写作", "一起画画", "一起阅读", "一起记忆",
    }
    for section in gallery.split("\n## ")[1:]:
        assert len(set(re.findall(r"\]\(([\w-]+\.png)\)", section))) >= 2
        assert section.count(".mp4)") == 1
    for target in ("cover.png", "riverside.pdf", "riverside.txt", "riverside.svg", "together.mp4"):
        assert target in gallery
    for name in set(re.findall(r"([\w-]+\.(?:png|mp4|pdf|svg|txt))\)", gallery)):
        data = (folder / name).read_bytes()
        assert len(data) > 0
        if name.endswith(".mp4"):
            assert data[4:8] == b"ftyp" and b"moov" in data and b"mdat" in data
        if name.endswith(".png"):
            assert data.startswith(b"\x89PNG\r\n\x1a\n")


def test_installation_paths():
    home = read("README.md")
    ai = read("document/install-ai.md")
    prompt = home.split("## 开始使用")[0]
    assert "https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/install-ai.md" in prompt
    domestic = "https://gitee.com/chosenecho/try-together.git"
    example = prompt.split("**让 AI 安装**")[1].split("```text")[1].split("```")[0]
    assert domestic in example and "document/install-ai.md" in example and "github" not in example.lower()
    assert "国内优先用 Gitee" in ai and "git+" + domestic in ai and "git clone --depth 1 " + domestic in ai
    assert "git+<source.url>.git#<source.commit>" in ai
    assert SOURCE in prompt.splitlines() and "添加索引源" in prompt
    assert SOURCE in ai and "dsh plugin --profile" in ai and "source.commit" in ai
    for field in ("dsh.profile.bundles", "@deepseek-ai/dsh-experimental-plugin-market-bundle",
                  "cordis.patch.yml", "id: plugin-market", "@deepseek-ai/dsh-plugin-market", "config.indexes"):
        assert field in ai
    assert not (ROOT / "document/install.md").exists()
    assert not (ROOT / "document/installation").exists()
    entries = json.loads(read("index.json"))["plugins"]
    testing = {"dsh-music-together", "dsh-world-together", "dsh-design-together",
               "dsh-photography-together", "dsh-experiment-together", "dsh-play-together",
               "dsh-investigate-together"}
    expected = [(title + ("（测试中）" if name in testing else ""), repo, name)
                for title, repo, name in members()]
    assert sorted((p["title"]["zh"], p["repository"]["url"].split("/")[-1], p["name"])
                  for p in entries) == sorted(expected)
    for entry in entries:
        if entry["name"] in testing:
            assert entry["title"]["en"].endswith(" (In testing)")
            assert f'{entry["repository"]["url"]}#readme) **测试中**' in home
