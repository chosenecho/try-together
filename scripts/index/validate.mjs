import {marketInstallTarget, parseMarketIndex} from '@deepseek-ai/dsh-plugin-market-index';
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';

const registry = JSON.parse(readFileSync(new URL('./registry.json', import.meta.url), 'utf8'));
const catalog = JSON.parse(readFileSync(process.argv[2] ?? new URL('../../index.json', import.meta.url), 'utf8'));
assert.deepEqual(catalog.title, {zh: '一起试试', en: 'Try Together'});
const domestic = process.argv[3] === '--gitee';
const remaining = new Set(Object.keys(registry));
assert.equal(remaining.size, 13, 'The catalog must contain thirteen registered packages');
const testing = new Map([
  ['dsh-music-together', '一起音乐'], ['dsh-world-together', '一起看世界'], ['dsh-design-together', '一起设计'],
  ['dsh-photography-together', '一起摄影'], ['dsh-experiment-together', '一起实验'], ['dsh-play-together', '一起玩'],
  ['dsh-investigate-together', '一起考察'],
]);
const suffixes = {
  zh: '（测试中）', en: ' (In testing)', ja: '（テスト中）', es: ' (En pruebas)',
  fr: ' (En test)', de: ' (Im Test)', ru: ' (Тестируется)', pt: ' (Em teste)',
};
const repositories = new Set();
const targets = new Map();
for (const plugin of catalog.plugins) {
  const {name, versions, repository} = plugin;
  for (const lang of ['zh', 'en']) {
    assert(plugin.title[lang].trim() && plugin.description[lang].trim(), name);
  }
  assert(remaining.delete(name), 'Unexpected or duplicate package: ' + name);
  if (name === 'dsh-investigate-together') {
    assert.equal(plugin.title.en, 'Investigate Together' + suffixes.en, name);
  }
  if (testing.has(name)) {
    assert.equal(plugin.title.zh, testing.get(name) + suffixes.zh, name);
    for (const [lang, suffix] of Object.entries(suffixes)) {
      const title = plugin.title[lang];
      assert(title?.endsWith(suffix) && title.slice(0, -suffix.length).trim(), name + ' title ' + lang);
      assert(plugin.description[lang]?.trim(), name + ' description ' + lang);
    }
  }
  if (['dsh-clarify-together', 'dsh-voice-input-together'].includes(name)) {
    const prefix = 'data:image/svg+xml;base64,';
    assert(plugin.icon.startsWith(prefix), name);
    const svg = Buffer.from(plugin.icon.slice(prefix.length), 'base64');
    assert.equal(prefix + svg.toString('base64'), plugin.icon, name);
    assert.match(svg.toString('utf8'), /^\s*<svg\s[^>]*>[^]*<\/svg>\s*$/, name);
  } else if (domestic) {
    assert.match(plugin.icon, /^data:image\/png;base64,iVBORw0KGgo/);
  } else {
    assert.equal(plugin.icon, 'https://raw.githubusercontent.com/ChosenEcho/' +
                 registry[name].repo + '/main/icons/icon.png', name);
  }
  const url = (domestic ? 'https://gitee.com/chosenecho/' : 'https://github.com/ChosenEcho/') + registry[name].repo;
  assert.equal(plugin.homepage, url + '#readme');
  assert.equal(repository.url, url, name);
  assert(!repositories.has(url), 'Multiple packages for ' + url);
  repositories.add(url);
  assert.equal(versions.length, 1, name + ' must have exactly one release');
  const release = versions[0];
  assert.match(release.version, /^(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}$/, name);
  assert.equal(release.source.type, 'git', name);
  assert.equal(release.source.url, url, name);
  assert.match(release.source.commit, /^[a-f0-9]{40}$/, name);
  targets.set(name, 'git+' + url + '.git#' + release.source.commit);
  if (testing.has(name) && release.version === '0.1.0') {
    assert.equal(release.engines.dsh, '0.4.0-rc.2', name);
  }
  assert(release.engines.dsh.trim(), 'Missing DSH compatibility: ' + name);
}
assert.equal(remaining.size, 0, 'Missing packages: ' + [...remaining].join(', '));
for (const url of domestic ? ['git+https://gitee.com/chosenecho/try-together.git'] : ['https://raw.githubusercontent.com/ChosenEcho/try-together/main/index.json',
                   'git+https://github.com/ChosenEcho/try-together.git']) {
  const index = parseMarketIndex(catalog, url);
  assert.equal(index.plugins.length, repositories.size);
  for (const {name, versions: [version]} of index.plugins) {
    assert.deepEqual(marketInstallTarget(name, version), {spec: targets.get(name)}, name);
  }
  console.log(url, index.plugins.length);
}
