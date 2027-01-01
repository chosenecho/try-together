"""Offline controls for the public release audit."""
import base64
from pathlib import Path
from io import BytesIO
import json
import tarfile
from unittest.mock import patch

import pytest
from PIL import Image

from scripts import check_release_status as audit


REPO = "write-together"
NAME = "dsh-writing-together"
SHA = "a" * 40
PKG = {"name": NAME, "version": "0.6.0", "engines": {"dsh": "rc"},
       "exports": {".": "./index.mjs", "./client": "./bundle.js"},
       "dsh": {"bundle": {"patch": "./cordis.patch.yml"}}}


def test_names_are_the_thirteen_documented_products():
    text = (Path(audit.__file__).parents[1] / "README.md").read_text(encoding="utf8")
    assert len(set(audit.MEMBERS.values())) == len(audit.MEMBERS) == 13
    for repo, name in audit.MEMBERS.items():
        assert f"[{repo}](https://github.com/ChosenEcho/{repo}) | `{name}`" in text


def test_select_numeric_release_not_backport_or_draft():
    def item(tag, **kw):
        return dict({"tag_name": tag, "prerelease": False, "draft": False, "published_at": "date"}, **kw)
    releases = [item("v0.9.0"), item("v0.10.0"), item("v1.0.0", draft=True),
                item("v3.0.0", prerelease=True), item("v1.2.0-rc.1")]
    with patch.object(audit, "api", return_value=releases):
        assert audit.stable(REPO)["tag_name"] == "v0.10.0"


def test_runtime_change_even_without_version_bump():
    before = {"index.json": "old", "client.js": "one", "deleted.mjs": "old"}
    after = {"index.json": "new", "client.js": "two", "ui.mjs": "new"}
    assert audit.runtime_changes(before, after) == ["client.js", "deleted.mjs", "ui.mjs"]
    assert not audit.runtime_changes(before, dict(before, **{"index.json": "new", "tests/a.py": "1"}))


def test_documentation_changes_do_not_require_a_plugin_release():
    assert not audit.runtime_changes({"DEVELOPMENT_PLAN.md": SHA}, {})
    before = {"README.md": "old", "README.en.md": "old"}
    after = {"README.md": "new", "README.en.md": "new"}
    assert audit.runtime_changes(before, after) == []
    assert audit.runtime_changes(before, {**after, "client.js": "new"}) == ["client.js"]


def test_index_and_commit_are_both_required():
    url = "https://github.com/ChosenEcho/" + REPO
    version = {"version": "0.6.0", "engines": PKG["engines"],
               "source": {"url": url, "type": "git", "commit": SHA}}
    entry = {"repository": {"url": url}, "name": NAME, "versions": [version]}
    audit.verify_index(entry, PKG, REPO, SHA)
    for change in ({"name": "dsh-writing"}, {"versions": [version, version]},
                   {"versions": [dict(version, version="0.5.1")]}):
        with pytest.raises(ValueError):
            audit.verify_index(dict(entry, **change), PKG, REPO, SHA)
    with pytest.raises(ValueError):
        audit.verify_index(entry, PKG, REPO, "b" * 40)


@pytest.mark.parametrize("key", ["music", "world", "design", "photography", "experiment", "play", "investigate"])
def test_initial_release_pins_exact_host_even_if_index_matches_manifest(key):
    repo = key + "-together"
    name = "dsh-" + repo
    assert audit.MEMBERS[repo] == name
    url = "https://github.com/ChosenEcho/" + repo
    pkg = dict(PKG, name=name, version="0.1.0", engines={"dsh": "0.4.0-rc.2"})
    release = {"version": pkg["version"], "engines": pkg["engines"],
               "source": {"url": url, "type": "git", "commit": SHA}}
    entry = {"repository": {"url": url}, "name": name, "versions": [release]}
    audit.verify_index(entry, pkg, repo, SHA)
    pkg["engines"]["dsh"] = ">=0.4.0-rc.2"
    with pytest.raises(ValueError, match="first release"):
        audit.verify_index(entry, pkg, repo, SHA)


def test_green_run_with_skipped_regression_or_wrong_sha_fails():
    run = {"head_sha": SHA, "head_branch": "main", "conclusion": "success", "id": 1, "html_url": "ok"}
    step = {"name": "L0-L2 regression and baseline comparison", "conclusion": "success"}
    with patch.object(audit, "api", side_effect=lambda url: {"jobs": [{"steps": [step]}]}
                      if url.endswith("/jobs") else {"workflow_runs": [run]}):
        assert audit.ci(REPO, SHA) == "ok"
        with pytest.raises(ValueError):
            audit.ci(REPO, "b" * 40)
        step["conclusion"] = "skipped"
        with pytest.raises(ValueError):
            audit.ci(REPO, SHA)


def test_tampered_archive_or_missing_entry():
    files = {name: b"test\n" for name in ["package.json", "index.mjs", "bundle.js", "cordis.patch.yml"]}
    tree = {name: audit.blob(raw) for name, raw in files.items()}

    def pack():
        buff = BytesIO()
        with tarfile.open(mode="w:gz", fileobj=buff) as archive:
            for name, data in files.items():
                member = tarfile.TarInfo("package/" + name)
                member.size = len(data)
                archive.addfile(member, BytesIO(data))
        return buff.getvalue()

    assert audit.verify_files(pack(), tree, PKG) == 4
    with pytest.raises(ValueError, match="icon missing"):
        audit.verify_files(pack(), tree, PKG, icon=("icon.svg", b"old"))
    files["icon.svg"] = b"new"
    tree["icon.svg"] = audit.blob(b"new")
    assert audit.verify_files(pack(), tree, PKG, icon=("icon.svg", b"new")) == 5
    with pytest.raises(ValueError, match="icon differs"):
        audit.verify_files(pack(), tree, PKG, icon=("icon.svg", b"old"))
    with pytest.raises(ValueError, match="missing packaged"):
        audit.verify_files(pack(), tree, dict(PKG, files=["locale/*.json"]))
    files["bundle.js"] = b"modified"
    with pytest.raises(ValueError, match="differs"):
        audit.verify_files(pack(), tree, PKG)
    del files["bundle.js"]
    with pytest.raises(ValueError, match="missing"):
        audit.verify_files(pack(), tree, PKG)


def test_png_url_dimensions_and_transparency():
    url = f"https://raw.githubusercontent.com/ChosenEcho/{REPO}/main/icons/icon.png"
    pkg = dict(PKG, icon="./icons/icon.png")
    with patch.object(audit, "public") as fetch:
        with pytest.raises(ValueError, match="wrong PNG URL"):
            audit.public_icon(REPO, pkg, url.replace(REPO, "draw-together"))
        fetch.assert_not_called()
        for side, background, ink, valid in [(360, 0, True, True), (48, 0, True, False),
                                              (360, 255, True, False), (360, 0, False, False)]:
            image = Image.new("RGBA", (side, side), (0, 0, 0, background))
            if ink:
                image.putpixel((5, 5), (0, 50, 200, 255))
            buf = BytesIO()
            image.save(buf, format="PNG")
            fetch.return_value = buf.getvalue()
            if valid:
                assert audit.public_icon(REPO, pkg, url) == ("icons/icon.png", fetch.return_value)
            else:
                with pytest.raises(ValueError):
                    audit.public_icon(REPO, pkg, url)


def test_inline_icon_uses_package_export_and_strict_base64():
    pkg = dict(PKG, exports={"./icon": "./icon.svg"})
    svg = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="M0 0H1"/></svg>'
    src = "data:image/svg+xml;base64," + base64.b64encode(svg).decode()
    assert audit.public_icon("dsh-clarify", pkg, src) == ("icon.svg", svg)
    for source in (src + "#", "data:image/png;base64,abc", "https://example.org/icon.svg"):
        with pytest.raises(ValueError):
            audit.public_icon("dsh-clarify", pkg, source)
    with pytest.raises(ValueError, match="declaration"):
        audit.public_icon("dsh-local-dictation", PKG, src)


def test_local_dirty_divergent_and_stale_report(tmp_path):
    (tmp_path / "package.json").write_text(json.dumps(PKG))
    (tmp_path / "tests/regression").mkdir(parents=True)
    (tmp_path / "tests/regression/baseline.json").write_text('{"cases":{"x":["case"]}}')
    (tmp_path / ".regression").mkdir()
    report = dict(package=NAME, version="0.5.1", commit="b"*40, cases=[], status="PASS",
                  steps={"test": 0}, delta={})
    (tmp_path / ".regression/report.json").write_text(json.dumps(report))
    row = dict(repo=REPO, issues=[], main=SHA, tag="v0.6.0")
    with patch.object(audit, "git", side_effect=["b"*40, " M client.js"]):
        audit.inspect_local(row, tmp_path)
    assert row["pending"] == 1
    assert len(row["issues"]) == 4


def test_public_index_lag_fails():
    plugins = [dict(name=name) for name in audit.MEMBERS.values()]
    with patch.object(audit, "public", return_value=json.dumps({"plugins": plugins}).encode()), \
            patch.object(audit, "content", return_value=b"{}"):
        with pytest.raises(ValueError, match="Public index"):
            audit.audit(None)


def test_installation_entry_points():
    links = "https://github.com/ChosenEcho/try-together/blob/main/document/install-ai.md"
    audit.check_installation_links(links)
    for bad in ("", audit.INDEX_URL, links + " 添加索引源"):
        with pytest.raises(ValueError):
            audit.check_installation_links(bad)
