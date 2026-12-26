"""Repository-local navigation checks. No sibling checkouts or network access."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "document"


def read(path):
    return path.read_text(encoding="utf-8-sig")


def table(text):
    return [[cell.strip() for cell in line.strip("|").split("|")]
            for line in text.splitlines() if line.startswith("| ")]


def member_rows():
    return [r for r in table(read(ROOT / "README.md")) if len(r) == 3 and r[2].startswith("`")]


def test_member_directory():
    rows = member_rows()
    names = [r[0] for r in rows]
    products = read(DOCS / "product-requirements.md").split("## 正式产品\n", 1)[1].split("\n## ", 1)[0]
    expected = [r[0] for r in table(products)[2:]]
    assert names and sorted(names) == sorted(expected)
    assert len(names) == len(set(names)) == len({r[1] for r in rows}) == len({r[2] for r in rows})
    for _, repo, package in rows:
        assert re.fullmatch(r"\[([\w-]+)\]\(https://github\.com/ChosenEcho/\1\)", repo)
        assert re.fullmatch(r"`dsh-[a-z0-9-]+`", package)
    assert len(names) == 6


def test_package_migration():
    home = read(ROOT / "README.md")
    rows = member_rows()
    upgrades = home.split("### 安装与升级\n", 1)[1].split("\n## ", 1)[0]
    pending = read(DOCS / "onboarding.md").split("## 当前准备范围\n", 1)[1].split("\n## ", 1)[0]
    members = {name: (repo, package) for name, repo, package in rows}
    for name, repo, package in [
        ("一起说清 · Clarify Together", "dsh-clarify", "dsh-clarify-together"),
        ("一起听写 · Dictate Together", "dsh-local-dictation", "dsh-voice-input-together"),
    ]:
        assert members[name] == (f"[{repo}](https://github.com/ChosenEcho/{repo})", f"`{package}`")

        assert f"`{repo}`" not in pending
        assert any(name.split(" · ")[0] in line and f"`{repo}`" in line
                   for line in upgrades.splitlines())

    for name, old in [("一起写作", "dsh-writing"), ("一起阅读", "dsh-reading"),
                      ("一起画画", "dsh-drawing"), ("一起记忆", "dsh-explore-together")]:
        assert any(name in line and f"`{old}`" in line for line in upgrades.splitlines())
    for name, repo, package in rows:
        assert name.split(" · ")[0] not in pending
        assert repo.split("](")[1][:-1] not in pending
        assert package not in pending
    for row in table(pending):
        if len(row) == 3 and row[1].startswith("`dsh-"):
            assert row[0] in read(ROOT / "README.md"), f"Missing from directory: {row[0]}"


def test_document_directory():
    contents = read(DOCS / "README.md")
    for path in DOCS.glob("*.md"):
        if path.name != "README.md":
            assert f"]({path.name})" in contents, f"Unlisted document: {path.name}"


def test_maintained_links():
    for page in [ROOT / "README.md", ROOT / "AGENTS.md", *DOCS.glob("*.md")]:
        for link in re.findall(r"\]\(([^)\n]+)\)", read(page)):
            url = urlsplit(link)
            if url.scheme in ("http", "https", "mailto"):
                continue
            assert not url.scheme and not url.netloc and not url.path.startswith("/"), link
            target = page if not url.path else (page.parent / unquote(url.path)).resolve()
            assert target.is_relative_to(ROOT) and target.exists(), (page.name, link)
            if url.fragment:
                anchor = unquote(url.fragment)
                headings = re.findall(r"^#+\s+(.+)$", read(target), re.M)
                ids = re.findall(r'<a\s+id="([^"]+)"', read(target))
                ids += [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
                assert anchor in ids, (page.name, link)
