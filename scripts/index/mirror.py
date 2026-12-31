"""Fast-forward public mirrors first, then publish the derived catalog without checking out plugin code."""
import base64
import copy
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import time

from sync import REGISTRY, RENAMES, ROOT, stable, validate

GH = 'https://github.com/ChosenEcho/'
CN = 'https://gitee.com/chosenecho/'
MAIN = 'refs/heads/main'
SERIES = 'try-together'
ALLOWED = {'write-together', 'read-together', 'draw-together', 'memory-together',
           'dsh-local-dictation', 'dsh-clarify', SERIES}


def domestic(catalog, icons):
    validate(catalog['plugins'])
    result = copy.deepcopy(catalog)
    for p in result['plugins']:
        repo = REGISTRY[p['name']]['repo']
        if repo not in ALLOWED - {SERIES}:
            raise ValueError(repo)
        p['repository']['url'] = p['versions'][0]['source']['url'] = CN + repo
        p['homepage'] = CN + repo + '#readme'
        data = icons[p['name']]
        if not 0 < len(data) <= 32768:
            raise ValueError('Invalid inline icon size for ' + repo)
        mime = 'png' if data.startswith(b'\x89PNG') else 'svg+xml'
        p['icon'] = 'data:image/' + mime + ';base64,' + base64.b64encode(data).decode()
    return result


def git(*args, cwd=ROOT, data=None):
    return subprocess.check_output(['git', '-c', 'credential.helper=', *args],
                                   cwd=cwd, input=data, timeout=150).decode().strip()


def remote(repo):
    if repo not in ALLOWED:
        raise ValueError(repo)
    return 'ssh://git@ssh.gitee.com:443/chosenecho/' + repo + '.git'


def refs(url, *patterns):
    for attempt in range(3):
        try:
            lines = git('ls-remote', url, *patterns).splitlines()
            return {ref: sha for sha, ref in map(str.split, lines)}
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))


def release_refs(upstream, version, sha):
    for name in ('v' + version, version):
        tag = 'refs/tags/' + name
        if upstream.get(tag + '^{}', upstream.get(tag)) == sha:
            return {MAIN: upstream[MAIN], tag: upstream[tag]}
    raise ValueError('GitHub tag does not match published commit ' + sha)


def sync_plugin(repo, release):
    target = remote(repo)
    src, public = GH + repo + '.git', CN + repo + '.git'
    want = release_refs(refs(src, MAIN, 'refs/tags/*'), release['version'], release['source']['commit'])
    actual = refs(public, *want)
    changes = []
    for ref, sha in want.items():
        if actual.get(ref) == sha:
            continue
        if ref != MAIN and ref in actual:
            raise ValueError('Conflicting tag on ' + repo + ' ' + ref)
        changes.append(ref)
    if changes:
        with TemporaryDirectory() as tmp:
            git('init', '-q', '--bare', tmp)
            git('fetch', '--no-tags', src, *changes, cwd=tmp)
            git('push', target, *(want[r] + ':' + r for r in changes), cwd=tmp)
        if refs(public, *want) != want:
            raise ValueError('Public refs did not converge for ' + repo)
    print(repo, release['version'], release['source']['commit'], 'updated' if changes else 'current', flush=True)


def check_previous(old, new):
    versions = {p['name']: p['versions'][0] for p in new['plugins']}
    for plugin in old['plugins']:
        before = plugin['versions'][0]
        name = RENAMES.get(plugin['name'], plugin['name'])
        if name not in versions:
            raise ValueError('Unknown package: ' + name)
        after = versions[name]
        if stable(before['version']) > stable(after['version']) or (
            before['version'] == after['version'] and before['source']['commit'] != after['source']['commit']
        ):
            raise ValueError('Refusing rollback or moved release: ' + plugin['name'])


def verify_default(public, expected):
    lines = git('ls-remote', '--symref', public, 'HEAD', MAIN).splitlines()
    if not {f'ref: {MAIN}\tHEAD', expected + '\tHEAD', expected + '\t' + MAIN} <= set(lines):
        raise ValueError('Anonymous default branch does not match expected main: ' + expected)


MARKER = 'Sync domestic catalog from '


def check_history(prev, upstream):
    # The installation guide may have been published via the web before SSH was ready.
    # Only adopt documentation already identical to GitHub, never other local changes.
    tip = prev
    subject = git('log', '-1', '--format=%s', tip)
    if not subject.startswith(MARKER):
        last = git('log', '-1', '--first-parent', '--format=%H', '--grep=^' + MARKER, tip)
        if last:
            paths = git('diff', '--name-only', last, tip).splitlines()
            if not set(paths) <= {'README.md', 'document/install-ai.md'}:
                raise ValueError('Unexpected changes on Gitee')
            if paths:
                git('diff', '--quiet', upstream, tip, '--', *paths)
            tip = last
            subject = git('log', '-1', '--format=%s', tip)
    base = subject.removeprefix(MARKER) if subject.startswith(MARKER) else tip
    if not re.fullmatch('[a-f0-9]{40}', base):
        raise ValueError('Unknown domestic history')
    git('merge-base', '--is-ancestor', base, upstream)
    if tip != base and base not in git('show', '-s', '--format=%P', tip).split():
        raise ValueError('Unexpected mirror parent')


def publish(path):
    source = json.loads((ROOT / 'index.json').read_bytes())
    catalog = json.loads(path.read_bytes())
    icons = {p['name']: base64.b64decode(p['icon'].split(',', 1)[1], validate=True) for p in catalog['plugins']}
    if domestic(source, icons) != catalog:
        raise ValueError('Domestic catalog differs from verified release data')
    for p in source['plugins']:
        sync_plugin(REGISTRY[p['name']]['repo'], p['versions'][0])

    public = CN + SERIES + '.git'
    upstream = git('rev-parse', 'HEAD')
    if refs(GH + SERIES + '.git', MAIN).get(MAIN) != upstream:
        raise ValueError('GitHub main advanced. Retry on latest main.')
    git('fetch', '--no-tags', public, MAIN)
    prev = git('rev-parse', 'FETCH_HEAD')
    verify_default(public, prev)
    # One-time withdrawal of Write Together v0.9.0. Only accept the exact
    # public catalog preceding that release, including all other plugins.
    if prev == '167ef741a617705c0dc960c9d1af4ddf8aa53744':
        original = json.loads(git('show', '2c5740ddcba1e8a8bf5e356b492db845fedc5db0:index.json'))
        if catalog != original:
            raise ValueError('Expected the exact pre-0.9.0 catalog')
    else:
        check_previous(json.loads(git('show', prev + ':index.json')), catalog)
    check_history(prev, upstream)
    tag = 'refs/tags/v0.9.0'
    withdrawn = 'ff4b55249a1229cdb080e301e9089d022645d8db'
    writing = CN + 'write-together.git'
    if refs(writing, tag).get(tag) == withdrawn and not refs(GH + 'write-together.git', tag):
        git('push', '--force-with-lease=' + tag + ':' + withdrawn, remote('write-together'), ':' + tag)
    with TemporaryDirectory() as tmp:
        os.environ['GIT_INDEX_FILE'] = str(Path(tmp) / 'index')
        try:
            git('read-tree', upstream)
            readme = git('show', upstream + ':README.md') + '\n'
            readme = readme.replace(GH, CN).replace('https://raw.githubusercontent.com/ChosenEcho/', CN)
            readme = re.sub(r'(https://gitee.com/chosenecho/[\w-]+)/main/', r'\1/raw/main/', readme)
            readme = readme.replace(CN + 'try-together/raw/main/index.json',
                                    'https://raw.githubusercontent.com/ChosenEcho/try-together/main/index.json')
            readme = readme.replace(CN + 'try-together/raw/main/document/install-ai.md',
                                    'https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/install-ai.md')
            for name, content in [('index.json', path.read_bytes()), ('README.md', readme.encode())]:
                blob = git('hash-object', '-w', '--stdin', data=content)
                git('update-index', '--add', '--cacheinfo', '100644', blob, name)
            tree = git('write-tree')
        finally:
            del os.environ['GIT_INDEX_FILE']
    if git('rev-parse', prev + '^{tree}') == tree:
        print('Domestic catalog current', prev)
        return
    # Keep both histories. Never reset Gitee main or update a divergent plugin branch.
    parents = ['-p', prev] + (['-p', upstream] if upstream != prev else [])
    commit = git('commit-tree', tree, *parents, '-m', MARKER + upstream)
    git('push', remote(SERIES), commit + ':' + MAIN)
    verify_default(public, commit)
    print('Domestic catalog published', commit)


if __name__ == '__main__':
    publish(Path(sys.argv[1]))
