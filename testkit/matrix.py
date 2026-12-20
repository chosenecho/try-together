"""Load scripted regression scenarios for the shared test entry."""
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
REGRESSION_DIR = 'scenarios'


class MatrixLookupError(LookupError):
    """A requested case does not exist in its lane."""


@dataclass(frozen=True)
class Entry:
    id: str
    lane: str
    path: Path
    plugin: str | None = None
    text: str = ''
    covers: tuple[str, ...] = ()
    data: dict | None = None


def load_regression(folder):
    """Return scripted engineering regression scenarios from one repository."""
    import yaml

    found, seen = [], set()
    for path in sorted(Path(folder).glob('*.yaml')):
        data = yaml.safe_load(path.read_text(encoding='utf8'))
        if not isinstance(data, dict) or not isinstance(data.get('id'), str) or not data['id']:
            raise ValueError(f'{path}: scenario needs a string id')
        if data['id'] in seen:
            raise ValueError(f'{path}: duplicate regression id {data["id"]}')
        seen.add(data['id'])
        found.append(Entry(id=data['id'], lane='regression', path=path, covers=tuple(data.get('covers') or ()), data=data))
    return found


def _available(entries):
    if not entries:
        return '（暂无）'
    labels = []
    for entry in entries:
        aliases = [cover for cover in entry.covers if cover != entry.id]
        labels.append(f'{entry.id}（别名：{", ".join(aliases)}）' if aliases else entry.id)
    return '、'.join(labels)


def unknown_case(case, entries):
    return f'无此用例：{case}。可用编号：{_available(entries)}'


def select_regression(entries, case):
    matches = [entry for entry in entries if case == entry.id or case in entry.covers]
    if not matches:
        raise MatrixLookupError(unknown_case(case, entries))
    return matches
