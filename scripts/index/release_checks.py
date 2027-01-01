"""Independent series and release checks. Never run code from a release archive."""
from hashlib import sha256
from io import BytesIO
import json
import re
import subprocess
import tarfile
from xml.etree import ElementTree


# This list is deliberately independent of the migration registry.
PACKAGES = {
    'dsh-writing-together': 'write-together',
    'dsh-reading-together': 'read-together',
    'dsh-drawing-together': 'draw-together',
    'dsh-memory-together': 'memory-together',
    'dsh-clarify-together': 'dsh-clarify',
    'dsh-voice-input-together': 'dsh-local-dictation',
    'dsh-music-together': 'music-together',
    'dsh-world-together': 'world-together',
    'dsh-design-together': 'design-together',
    'dsh-photography-together': 'photography-together',
    'dsh-experiment-together': 'experiment-together',
    'dsh-play-together': 'play-together',
    'dsh-investigate-together': 'investigate-together',
}


def check_registry(registry):
    if ({name: spec['repo'] for name, spec in registry.items()} != PACKAGES
            or len(set(PACKAGES.values())) != len(PACKAGES)):
        raise ValueError('Registry does not contain the thirteen official package and repository pairs')
    previous = [s['previous'] for s in registry.values() if 'previous' in s]
    if set(previous) & PACKAGES.keys() or len(set(previous)) != len(previous):
        raise ValueError('Conflicting historical package names')


def check_directory(registry, text):
    check_registry(registry)
    rows = re.findall(
        r'^\|[^|]+\|\s*\[[^\]]+\]\(https://github\.com/ChosenEcho/([\w-]+)\)\s*\|'
        r'\s*`(dsh-[\w-]+)`\s*\|[ \t]*$', text, re.M)
    if sorted(rows) != sorted((s['repo'], name) for name, s in registry.items()):
        raise ValueError('Series directory and registry disagree on repositories or names')


def download(path):
    return subprocess.check_output(['gh', 'api', '-H', 'Accept: application/octet-stream', path],
                                   timeout=45)


def packaged_icon(archive, pkg):
    inline = pkg['name'] in {'dsh-clarify-together', 'dsh-voice-input-together'}
    path = 'icon.svg' if inline else 'icons/icon.png'
    declared = pkg.get('icon') or pkg.get('exports', {}).get('./icon')
    if declared != './' + path:
        raise ValueError('Unexpected icon declaration: ' + pkg['name'])
    members = [f for f in archive if f.name == 'package/' + path]
    if len(members) != 1 or not members[0].isfile() or not 0 < members[0].size <= 1024**2:
        raise ValueError('Missing or ambiguous icon: ' + pkg['name'])
    data = archive.extractfile(members[0]).read()
    if inline:
        # Only static geometry belongs in the public data URL.
        ns = '{http://www.w3.org/2000/svg}'
        if b'<!' in data or b'<?' in data:
            raise ValueError('Unexpected XML declaration in icon')
        try:
            root = ElementTree.fromstring(data.decode('utf-8'))
        except (ElementTree.ParseError, UnicodeError) as exc:
            raise ValueError('Malformed SVG icon') from exc
        shapes = {ns + tag for tag in ('path', 'circle', 'ellipse', 'rect', 'line', 'polyline', 'polygon')}
        if (root.tag != ns + 'svg' or root.get('viewBox') != '0 0 48 48'
                or not any(node.tag in shapes for node in root.iter())):
            raise ValueError('Expected a 48-unit SVG icon with geometry')
        for node in root.iter():
            if node.tag not in shapes | {ns + 'svg', ns + 'g', ns + 'title', ns + 'desc'}:
                raise ValueError('Unexpected SVG element')
            for key, value in node.attrib.items():
                if key.lower().startswith('on') or key in ('href', 'style') or '}' in key or 'url(' in value.lower():
                    raise ValueError('Unexpected SVG reference or event')
    elif (not data.startswith(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR')
          or data[16:24] != (360).to_bytes(4, 'big') * 2 or data[25:26] != b'\x06'):
        raise ValueError('Expected a 360 px RGBA PNG icon')
    return data


def check_archive(repo, release, pkg, fetch=download):
    expected = f"{pkg['name']}-{pkg['version']}.tgz"
    assets = [a for a in release['assets'] if a['name'].endswith('.tgz')]
    if len(assets) != 1 or assets[0]['name'] != expected:
        raise ValueError('Expected one release archive named ' + expected)
    asset = assets[0]
    if not 0 < asset['size'] <= 64 * 1024**2:
        raise ValueError('Unexpected archive size: ' + expected)
    raw = fetch(f"{repo}/releases/assets/{int(asset['id'])}")
    if len(raw) != asset['size'] or asset['digest'] != 'sha256:' + sha256(raw).hexdigest():
        raise ValueError('Release asset digest mismatch: ' + expected)
    with tarfile.open(fileobj=BytesIO(raw), mode='r:gz') as archive:
        manifests = [f for f in archive if f.name == 'package/package.json']
        if len(manifests) != 1 or not manifests[0].isfile() or manifests[0].size > 1024**2:
            raise ValueError('Missing or ambiguous package manifest: ' + expected)
        packed = json.load(archive.extractfile(manifests[0]))
        if (packed.get('private') or packed.get('name') != pkg['name']
                or packed.get('version') != pkg['version']
                or packed.get('engines', {}).get('dsh') != pkg['engines']['dsh']):
            raise ValueError('Archive disagrees with release source: ' + expected)
        return packaged_icon(archive, packed)
