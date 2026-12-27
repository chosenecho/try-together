"""Offline checks for the inaugural series snapshot and its media kit."""
from pathlib import Path
import re
from zipfile import ZipFile

from scripts.build_media_kit import build

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "document"
TAG = "series-2026-12-27"


def test_series_snapshot():
    note = (DOCS / "releases" / f"{TAG}.md").read_text("utf8")
    rows = re.findall(
        r"^\| (一起\S+) \| `(dsh-[\w-]+)` \| \[(v\d+\.\d+\.\d+)\]"
        r"\(https://github\.com/ChosenEcho/([\w-]+)/releases/tag/\3\) \|$", note, re.M)
    assert len(rows) == 6
    home = (ROOT / "README.md").read_text("utf8")
    assert f"document/releases/{TAG}.md" in home
    for column in (0, 1, 3):
        assert len({row[column] for row in rows}) == len(rows)
    for title, package, _, repo in rows:
        assert any(line.startswith(f"| {title} · ") and f"/{repo}) | `{package}`" in line
                   for line in home.splitlines())
    assert "https://github.com/ChosenEcho/try-together/blob/main/document/install-ai.md" in note
    assets = re.findall(rf"/releases/download/{TAG}/([^)]+)", note)
    assert sorted(assets) == [
        "SHA256SUMS.txt", "together.mp4", "try-together-media-2026-12-27.zip", "try-together.png"]


def test_feedback_forms():
    guide = (DOCS / "feedback.md").read_text("utf8")
    forms = ROOT / ".github" / "ISSUE_TEMPLATE"
    expected = {f.name for f in forms.glob("*.yml") if f.name != "config.yml"}
    assert set(re.findall(r"issues/new\?template=([\w-]+\.yml)", guide)) == expected


def test_offline_kit(tmp_path):
    dest = tmp_path / "media.zip"
    build(dest)
    with ZipFile(dest) as archive:
        assert archive.testzip() is None
        page = archive.read("index.html").decode()
        refs = set(re.findall(r'(?:href|src|poster)="([^"]+)"', page))
        local = {ref for ref in refs if not ref.startswith("https://github.com/ChosenEcho/")}
        assert len(archive.namelist()) == len(local) + 1
        assert set(archive.namelist()) == local | {"index.html"}
        assert all(".." not in Path(path).parts and not Path(path).is_absolute() for path in local)
        assert len(re.findall(r'<video\b', page)) == 7
        assert len([p for p in local if p.endswith(".mp4")]) == 7
        assert len([p for p in local if p.endswith(".png")]) == 20
        assert {"share.md", "try-together.png", "showcase/riverside.pdf",
                "showcase/riverside.txt", "showcase/riverside.svg"} <= local
