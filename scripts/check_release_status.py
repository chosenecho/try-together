"""Read-only release audit for the public Try Together series and optional local checkouts."""
import argparse
import base64
from concurrent.futures import ThreadPoolExecutor
import fnmatch
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import urllib.request
from xml.etree import ElementTree

from PIL import Image

INDEX_URL = "https://raw.githubusercontent.com/ChosenEcho/try-together/main/index.json"
MEMBERS = {
    "memory-together": "dsh-memory-together",
    "read-together": "dsh-reading-together",
    "write-together": "dsh-writing-together",
    "draw-together": "dsh-drawing-together",
    "dsh-clarify": "dsh-clarify-together",
    "dsh-local-dictation": "dsh-voice-input-together",
    "music-together": "dsh-music-together",
    "world-together": "dsh-world-together",
    "design-together": "dsh-design-together",
    "photography-together": "dsh-photography-together",
    "experiment-together": "dsh-experiment-together",
    "play-together": "dsh-play-together",
    "investigate-together": "dsh-investigate-together",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", "repos/ChosenEcho/" + path], timeout=45))


def content(repo, ref, path):
    return base64.b64decode(api(f"{repo}/contents/{path}?ref={ref}")["content"])


def public(url, limit):
    with urllib.request.urlopen(url, timeout=40) as response:
        data = response.read(limit + 1)
    require(len(data) <= limit, "oversized download")
    return data


def stable(repo):
    versions = {}
    page = 1
    while True:
        entries = api(f"{repo}/releases?per_page=100&page={page}")
        for item in entries:
            tag = item["tag_name"]
            if item["draft"] or item["prerelease"] or not item["published_at"]:
                continue
            if re.fullmatch(r"v?(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", tag):
                key = tuple(map(int, tag.removeprefix("v").split(".")))
                require(key not in versions, "ambiguous stable release")
                versions[key] = item
        if len(entries) < 100:
            break
        page += 1
    require(versions, "no stable release")
    return versions[max(versions)]


def tree(repo, sha):
    data = api(f"{repo}/git/trees/{sha}?recursive=1")
    require(not data["truncated"], "incomplete source tree")
    return {item["path"]: item["sha"] for item in data["tree"] if item["type"] == "blob"}


def runtime_changes(before, after):
    # A separate dictation directory and test-only commits do not ship plugin code.
    def metadata(path):
        return (path.startswith(("tests/", "docs/", ".github/", "testkit/"))
                or path in {"index.json", "README.md", "README.en.md", "CHANGELOG.md",
                            "AGENTS.md", "RELEASING.md", "DEVELOPMENT_PLAN.md"}
                or path.endswith(".test.mjs"))
    return sorted(p for p in before.keys() | after.keys()
                  if before.get(p) != after.get(p) and not metadata(p))


def blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def verify_files(data, files, pkg, *, icon=None):
    seen = set()
    with tarfile.open(fileobj=BytesIO(data), mode="r:gz") as archive:
        for member in archive:
            require(member.name.startswith("package/") and ".." not in member.name.split("/"),
                    "unexpected archive path")
            path = member.name[8:]
            if member.isdir():
                continue
            require(member.isfile() and path not in seen, "invalid or duplicate file: " + path)
            seen.add(path)
            if path.startswith("node_modules/"):
                continue
            require(member.size <= 64 * 1024**2, "oversized member")
            raw = archive.extractfile(member).read()
            if icon and path == icon[0]:
                require(raw == icon[1], "index icon differs from release: " + path)
            require(files.get(path) in (blob(raw), blob(raw.replace(b"\r\n", b"\n"))),
                    "archive differs from tag: " + path)
    for path in ["package.json", pkg["exports"]["."], pkg["exports"]["./client"],
                 pkg["dsh"]["bundle"]["patch"]]:
        require(path.removeprefix("./") in seen, "missing entry: " + path)
    for pattern in pkg.get("files", []):
        pattern = pattern.removeprefix("./").rstrip("/")
        required = {path for path in files if path.startswith(pattern + "/")
                    or fnmatch.fnmatchcase(path, pattern)}
        require(required and required <= seen, "missing packaged resource: " + pattern)
    if icon:
        require(icon[0] in seen, "icon missing from release: " + icon[0])
    return len(seen)


def public_icon(repo, pkg, source):
    if repo in {"dsh-clarify", "dsh-local-dictation"}:
        path = "icon.svg"
        prefix = "data:image/svg+xml;base64,"
        require(source.startswith(prefix), "expected inline SVG")
        data = base64.b64decode(source[len(prefix):], validate=True)
        require(len(data) <= 1024**2 and b"<!" not in data, "invalid SVG data")
        root = ElementTree.fromstring(data.decode("utf8"))
        require(root.tag == "{http://www.w3.org/2000/svg}svg" and
                root.get("viewBox") == "0 0 48 48" and len(root), "invalid SVG geometry")
    else:
        path = "icons/icon.png"
        url = f"https://raw.githubusercontent.com/ChosenEcho/{repo}/main/{path}"
        require(source == url, "wrong PNG URL")
        data = public(url, 1024**2)
        with Image.open(BytesIO(data), formats=["PNG"]) as image:
            require(image.size == (360, 360) and image.mode == "RGBA", "expected 360 px RGBA PNG")
            alpha = image.getchannel("A")
            require(alpha.getextrema()[0] == 0 and alpha.getbbox() is not None,
                    "icon needs transparent background and visible artwork")
            require(all(alpha.getpixel((x, y)) == 0 for x in (0, 359) for y in (0, 359)),
                    "icon corners must be transparent")
    declared = pkg.get("icon") or pkg["exports"].get("./icon")
    require(declared == "./" + path, "wrong icon declaration")
    return path, data


def verify_assets(repo, release, files, pkg, entry):
    filename = f"{pkg['name']}-{pkg['version']}.tgz"
    assets = {a["name"]: a for a in release["assets"]}
    require([f for f in assets if f.endswith(".tgz")] == [filename], "wrong release archive")
    url = f"https://github.com/ChosenEcho/{repo}/releases/download/{release['tag_name']}/"
    raw = public(url + filename, 64 * 1024**2)
    digest = hashlib.sha256(raw).hexdigest()
    require(assets[filename]["digest"] == "sha256:" + digest, "asset digest mismatch")
    sums = public(url + "SHA256SUMS.txt", 65536).decode("utf-8-sig").splitlines()
    require(any(line.split() == [digest, filename] for line in sums), "checksum mismatch")
    icon = public_icon(repo, pkg, entry["icon"])
    return {"files": verify_files(raw, files, pkg, icon=icon), "sha256": digest,
            "iconSha256": hashlib.sha256(icon[1]).hexdigest()}


def ci(repo, sha):
    runs = api(f"{repo}/actions/workflows/test.yml/runs?event=push&head_sha={sha}")["workflow_runs"]
    matches = [run for run in runs if run["head_sha"] == sha and run["head_branch"] == "main"]
    require(matches and matches[0]["conclusion"] == "success", "no successful main CI for " + sha)
    run = matches[0]
    jobs = api(f"{repo}/actions/runs/{run['id']}/jobs")["jobs"]
    require(any(step["name"] == "L0-L2 regression and baseline comparison"
                and step["conclusion"] == "success"
                for job in jobs for step in job["steps"]), "regression step missing or skipped")
    return run["html_url"]


def verify_index(entry, pkg, repo, sha):
    url = "https://github.com/ChosenEcho/" + repo
    require(entry["name"] == pkg["name"] and entry["repository"]["url"] == url, "wrong index identity")
    require(len(entry["versions"]) == 1, "expected one release")
    version = entry["versions"][0]
    if repo in {"music-together", "world-together", "design-together",
                "photography-together", "experiment-together", "play-together",
                "investigate-together"} and pkg["version"] == "0.1.0":
        require(pkg["engines"]["dsh"] == "0.4.0-rc.2", "unexpected first release DSH compatibility")
    require(version["version"] == pkg["version"] and version["engines"]["dsh"] == pkg["engines"]["dsh"]
            and version["source"] == dict(type="git", url=url, commit=sha), "stale index or wrong source")


def inspect_public(row, entry):
    repo = row["repo"]
    release = stable(repo)
    tag = release["tag_name"]
    obj = api(f"{repo}/git/ref/tags/{tag}")["object"]
    if obj["type"] == "tag":
        obj = api(f"{repo}/git/tags/{obj['sha']}")["object"]
    require(obj["type"] == "commit", "release tag must resolve to a commit")
    sha = obj["sha"]
    main = api(f"{repo}/commits/main")["sha"]
    row.update(tag=tag, release=sha, main=main)
    pkg = json.loads(content(repo, sha, "package.json"))
    require((pkg["name"], pkg["version"]) == (MEMBERS[repo], tag.removeprefix("v"))
            and not pkg.get("private"), "unexpected tagged manifest")
    verify_index(entry, pkg, repo, sha)
    files = tree(repo, sha)
    if main != sha:
        changed = runtime_changes(files, tree(repo, main))
        row["unreleased"] = changed
        if changed:
            row["issues"].append("unreleased main changes")
    for ref in dict.fromkeys([sha, main]):
        row.setdefault("ci", {})[ref] = ci(repo, ref)
        flow = content(repo, ref, ".github/workflows/test.yml").decode()
        require(re.search(r"^\s*(?:- )?run:\s*npm run regression\s*$", flow, re.M),
                "missing regression job")
        baseline = json.loads(content(repo, ref, "tests/regression/baseline.json"))
        require(baseline["package"] == pkg["name"] and baseline["cases"], "wrong baseline")
    row.update(verify_assets(repo, release, files, pkg, entry))


def git(path, *args):
    return subprocess.check_output(["git", "-C", path, *args], timeout=25).decode().rstrip()


def workspace_paths(workspace):
    result = {}
    for folder in json.loads(workspace.read_bytes())["folders"]:
        path = (workspace.parent / folder["path"]).resolve()
        if not (path / ".git").exists() or "origin" not in git(path, "remote").splitlines():
            continue
        repo = re.split(r"[:/]", git(path, "remote", "get-url", "origin"))[-1].removesuffix(".git")
        if repo in MEMBERS or repo == "try-together":
            require(repo not in result, "duplicate checkout " + repo)
            result[repo] = path
    return result


def inspect_local(row, path):
    head = git(path, "rev-parse", "HEAD")
    pending = git(path, "status", "--porcelain", "--untracked-files=all").splitlines()
    row.update(head=head, pending=len(pending))
    if pending:
        row["issues"].append("uncommitted files")
    if head != row.get("main"):
        row["issues"].append("local HEAD differs from remote main")
    if row["repo"] not in MEMBERS:
        return
    pkg = json.loads((path / "package.json").read_bytes())
    row["version"] = pkg["version"]
    if (pkg["name"], pkg["version"]) != (MEMBERS[row["repo"]], row.get("tag", "").removeprefix("v")):
        row["issues"].append("local manifest differs from release")
    report = path / ".regression/report.json"
    if not report.exists():
        row["localReport"] = "absent"
        return
    data = json.loads(report.read_bytes())
    baseline = json.loads((path / "tests/regression/baseline.json").read_bytes())
    expected = sorted((file, case) for file, cases in baseline["cases"].items() for case in cases)
    actual = sorted((case["file"], case["name"]) for case in data["cases"])
    row["localReport"] = {"status": data.get("status"), "cases": len(actual),
                          "commit": data.get("commit")}
    if data.get("commit") and data["commit"] != head:
        row["issues"].append("report belongs to a different commit")
    def passed(case):
        return case.get("status") == "PASS" or (
            case.get("status") == "SKIP" and row["repo"] == "memory-together"
            and data.get("platform") == "win32" and case["file"] == "memory-store.test.mjs"
            and case["name"] == "file symlink cannot be read, indexed, captured or overwritten"
            and "EPERM" in case.get("reason", ""))
    if not all(passed(case) for case in data["cases"]):
        row["issues"].append("local case did not pass")
    if actual != expected:
        row["issues"].append("report case list differs from baseline")
    if (data.get("status") != "PASS" or data.get("version") != pkg["version"]
            or data.get("package") != pkg["name"] or not data.get("cases")
            or any(data["delta"].values()) or not data["steps"] or any(data["steps"].values())):
        row["issues"].append("failed or stale local regression report")


def inspect(repo, entries, paths):
    row = {"repo": repo, "issues": []}
    try:
        if repo in MEMBERS:
            inspect_public(row, entries[MEMBERS[repo]])
            check_installation_links(content(repo, row["main"], "README.md").decode())
        else:
            row["main"] = api(repo + "/commits/main")["sha"]
    except Exception as exc:
        row["issues"].append("public: " + str(exc))
    if paths is not None:
        try:
            inspect_local(row, paths[repo])
        except Exception as exc:
            row["issues"].append("local: " + str(exc))
    return row


def check_installation_links(text):
    require("https://github.com/ChosenEcho/try-together/blob/main/document/install-ai.md" in text, "missing AI guide")
    require("添加索引源" not in text, "obsolete installation path")


def audit(paths):
    catalog = json.loads(public(INDEX_URL, 4 * 1024**2))
    entries = {p["name"]: p for p in catalog["plugins"]}
    require(set(entries) == set(MEMBERS.values()) and len(catalog["plugins"]) == len(MEMBERS),
            "wrong plugin set or duplicate entries")
    require(catalog == json.loads(content("try-together", "main", "index.json")),
            "Public index differs from try-together main")
    require(INDEX_URL in content("try-together", "main", "document/install-ai.md").decode(),
            "AI guide is missing the current installation source")

    repos = list(MEMBERS)
    if paths is not None:
        repos.append("try-together")
    with ThreadPoolExecutor(max_workers=3) as pool:
        return list(pool.map(lambda repo: inspect(repo, entries, paths), repos))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, help="also check local Git worktrees in a .code-workspace")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        rows = audit(workspace_paths(args.workspace) if args.workspace else None)
    except Exception as exc:
        rows = [{"repo": "series", "issues": [str(exc)]}]
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        for row in rows:
            result = "; ".join(row["issues"]) or "CURRENT"
            print(f"{row['repo']:22} {row.get('tag', '-'):10} tag={row.get('release', '-')[:8]} "
                  f"main={row.get('main', '-')[:8]} "
                  f"pending={row.get('pending', '-')}  {result}")
    return int(any(row["issues"] for row in rows))


if __name__ == "__main__":
    sys.exit(main())
