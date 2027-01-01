import copy
from hashlib import sha256
from io import BytesIO
import json
import tarfile
import unittest

from release_checks import check_archive, check_directory, check_registry
from sync import REGISTRY, RENAMES


class SeriesTests(unittest.TestCase):
    def test_drawing_migration_is_required(self):
        self.assertEqual(RENAMES['dsh-drawing'], 'dsh-drawing-together')
        self.assertEqual(REGISTRY['dsh-drawing-together']['repo'], 'draw-together')

    def test_registry_cannot_approve_its_own_typo(self):
        for bad in ('dsh-drawing', 'dsh-draw-together'):
            registry = copy.deepcopy(REGISTRY)
            registry[bad] = registry.pop('dsh-drawing-together')
            self.assertRaises(ValueError, check_registry, registry)

    def test_new_repositories_cannot_be_swapped(self):
        for left, right in (('music', 'world'), ('photography', 'experiment'), ('experiment', 'play'),
                            ('play', 'investigate')):
            with self.subTest(left=left, right=right):
                registry = copy.deepcopy(REGISTRY)
                first, second = registry[f'dsh-{left}-together'], registry[f'dsh-{right}-together']
                first['repo'], second['repo'] = second['repo'], first['repo']
                self.assertRaises(ValueError, check_registry, registry)

    def test_reject_ambiguous_alias(self):
        registry = copy.deepcopy(REGISTRY)
        for bad in ('dsh-writing', 'dsh-reading-together'):
            registry['dsh-drawing-together']['previous'] = bad
            self.assertRaises(ValueError, check_registry, registry)

    def test_series_directory(self):
        def verify(text):
            check_directory(REGISTRY, text)
        rows = [f"| Plugin | [repo](https://github.com/ChosenEcho/{spec['repo']}) | `{name}` |"
                for name, spec in REGISTRY.items()]
        directory = '\n'.join(rows)
        verify(directory)
        for bad in (directory.replace('dsh-drawing-together', 'dsh-drawing'),
                    directory.replace('/draw-together', '/read-together'),
                    directory + '\n' + rows[0], '\n'.join(rows[:-1])):
            self.assertRaises(ValueError, verify, bad)


class ArchiveTests(unittest.TestCase):
    pkg = dict(name='dsh-clarify-together', version='2.0.1', engines=dict(dsh='>=0.3.0'),
               exports={'./icon': './icon.svg'})
    svg = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="M1 2H5"/></svg>'

    def verify(self, manifests, *, asset=None, duplicate=False, icons=(svg,)):
        buf = BytesIO()
        with tarfile.open(mode='w:gz', fileobj=buf) as f:
            for manifest in manifests:
                data = json.dumps(manifest).encode()
                entry = tarfile.TarInfo('package/package.json')
                entry.size = len(data)
                f.addfile(entry, BytesIO(data))
            for icon in icons:
                entry = tarfile.TarInfo('package/icon.svg')
                entry.size = len(icon)
                f.addfile(entry, BytesIO(icon))
        data = buf.getvalue()
        info = dict(id=123, name='dsh-clarify-together-2.0.1.tgz', size=len(data),
                    digest='sha256:' + sha256(data).hexdigest())
        info.update(asset or {})

        def fetch(path):
            self.assertEqual(path, 'repo/releases/assets/123')
            return data
        return check_archive('repo', dict(assets=[info] * (2 if duplicate else 1)), self.pkg, fetch)

    def test_valid_archive(self):
        self.assertEqual(self.verify([self.pkg]), self.svg)

    def test_missing_duplicate_or_invalid_icon(self):
        for icons in ([], [self.svg] * 2, [b'broken'], [self.svg.replace(b'48', b'32')],
                      [self.svg.replace(b'<path', b'<script/><path')],
                      [self.svg.replace(b'<path', b'<path onload="load()"')]):
            with self.subTest(icons=icons):
                self.assertRaises(ValueError, self.verify, [self.pkg], icons=icons)

    def test_wrong_package_inside_correct_filename(self):
        for diff in (dict(name='dsh-drawing'), dict(version='0.4.4'),
                     dict(engines=dict(dsh='other')), dict(private=True)):
            self.assertRaises(ValueError, self.verify, [dict(self.pkg, **diff)])

    def test_missing_or_duplicate_manifest(self):
        for manifests in ([], [self.pkg, self.pkg]):
            self.assertRaises(ValueError, self.verify, manifests)

    def test_archive_metadata(self):
        self.assertRaises(ValueError, self.verify, [self.pkg], duplicate=True)
        for bad in (dict(name='dsh-drawing-0.5.0.tgz'), dict(digest='sha256:bad'), dict(size=0)):
            self.assertRaises(ValueError, self.verify, [self.pkg], asset=bad)
