"""Offline checks for README navigation, bilingual parity, assets and provenance."""
import hashlib
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
pages = [root / 'README.md', root / 'README.en.md']
anchor_sets = []
feature_targets = []
for page in pages:
    text = page.read_text()
    anchors = set(re.findall(r'<a id="([^"]+)"', text))
    anchor_sets.append(anchors)
    images = set(re.findall(r'(?:src|srcset)="([^"]+)"|!\[[^\]]*\]\(([^)]+)\)', text))
    images = {a or b for a, b in images}
    assert 'wechat-group.png' not in text, page
    assert 'href="#wechat"' in text and 'wechat' in anchors, page
    invite = text.split('<a id="wechat"></a>', 1)[1].split('\n## ', 2)[1]
    assert 'mailto:fxapps@163.com' in invite, page
    assert len(images) == 15, (page, len(images))
    assert sum((root / p).stat().st_size for p in images) < 2_000_000, page
    prefix = 'https://dirdeck.com/' + ('en/' if page == pages[1] else '')
    assert prefix + 'support/#wechat' in invite, page
    store = 'https://apps.apple.com/' + ('cn/' if page == pages[0] else '') + 'app/dirdeck/id6794571378?mt=12'
    assert text.count(store) == 2, page
    assert 'https://apps.apple.com/cn/app/dirdeck/id6794571378?mt=12' in text, page
    for path in ['changelog/#v2-4', 'benchmarks/', 'direct/', 'guide/']:
        assert prefix + path in text, (page, path)
    catalog = text.split('<a id="features"></a>', 1)
    assert len(catalog) == 2 and '24' in catalog[0], page
    zh = page == pages[0]
    intro, updates = catalog[0].split('<a id="whats-new"></a>')
    assert (('2.5 官网版已发布' in intro and '2.5 正在审核中' in intro) if zh
            else ('DirDeck 2.5 Website Edition is now available' in intro and '2.5 is in App Store review' in intro)), page
    for cmp_path in ('compare/', 'compare/dirdeck-vs-qspace/', 'finder-alternative/', 'guide/ofd-to-pdf-mac/', 'guide/heic-to-jpg-mac/'):
        assert prefix + cmp_path in text, (page, cmp_path)
    assert f']({prefix}changelog/#v2-5)' in updates and '](#plugins)' in updates, page
    expected = (['甩一甩', '跨设备传输', '一键分屏', '悬浮玻璃', '开放能力'] if zh else
                ['Shake Drop', 'Cross-Device Transfer', 'One-Click Split', 'floating glass', 'Open Capabilities'])
    assert all(feature in updates for feature in expected), page
    assert '2.4' in catalog[1].split('|', 1)[0], page
    rows = [re.findall(r'\[([^\]]+)\]\(#([\w-]+)\)', row)
            for row in catalog[1].split('\n<a id="', 1)[0].splitlines() if row.startswith('| ')]
    rows = [row for row in rows if row]
    assert [len(row) for row in rows] == [6, 4, 6, 4, 4], (page, rows)
    assert len({label for row in rows for label, _ in row}) == 24, page
    feature_targets.append([target for row in rows for _, target in row])
    assert 'plugins' not in feature_targets[-1], page
    preview = text.split('<a id="plugins"></a>', 1)[1].split('\n## ', 2)[1]
    sdk = 'https://github.com/fuxiaoai/dirdeck-plugins' + ('/blob/main/README.en.md' if page == pages[1] else '')
    assert all(term in preview for term in ['2.5', '2.4', 'SDK', f']({sdk})',
        '](https://github.com/fuxiaoai/dirdeck-plugins/issues/new?template=submit-plugin.yml)',
        '](https://github.com/fuxiaoai/dirdeck-community/issues/new/choose)']), page
    assert f'href="{sdk}"' in intro, page
    for path in ('plugins/', 'plugins/docs/'):
        url = prefix + path
        assert f']({url})' in preview and f'href="{url}"' in intro, (page, url)
    assert ('商店版与 2.4 均不支持' if zh else 'The Mac App Store Edition and 2.4 do not support') in preview, page
    assert 'https://github.com/fuxiaoai/dirdeck-community/issues/new/choose' in intro, page
    sections = {
        'mind-map': 'guide/mind-map/',
        'search': 'guide/search-files/',
        'connect': 'guide/network-sync/',
        'archives': 'articles/edit-zip-7z-without-extracting-mac/',
    }
    for anchor, path in sections.items():
        section = text.split(f'<a id="{anchor}"></a>', 1)[1].split('<a id="', 1)[0]
        assert f']({prefix}{path})' in section, (page, anchor, path)
    for shot in ['disk-cleaner', 'space-management', 'app-uninstaller', 'file-mind-map']:
        assert f'assets/screenshots/{shot}.webp' in images
    for target in re.findall(r'\]\(([^)]+)\)|(?:href|src|srcset)="([^"]+)"', text):
        target = target[0] or target[1]
        if target.startswith(('https://', 'mailto:')):
            continue
        path, _, fragment = target.partition('#')
        if path:
            linked = root / path
            assert linked.is_file(), (page, target)
            if fragment:
                assert f'id="{fragment}"' in linked.read_text(), (page, target)
        else:
            assert fragment in anchors, (page, target)
    assert not re.search(r'<(?:details|summary|picture)\b', text), page
    assert re.search(r'^# <img [^>]+> [^<\n]+ <sup><sub>.*</sub></sup>$', text, re.M), page
    assert 'assets/brand/hero-' not in text, page
    assert any('pdf-tools.webp' in line and 'batch-rename.webp' in line and line.startswith('|') for line in text.splitlines()), page
    assert not re.search(r'https?://[^\s"<>)]*\.(?:dmg|zip)', text)
    assert 'issues/new?template=bug_report.yml' in text
    assert 'issues/new?template=feature_request.yml' in text
    assert 'mailto:fxapps@163.com' in text
assert anchor_sets[0] == anchor_sets[1]
assert feature_targets[0] == feature_targets[1]
assert re.findall(r'assets/screenshots/[^)]+', pages[0].read_text()) == re.findall(r'assets/screenshots/[^)]+', pages[1].read_text())
manifest = json.loads((root / 'assets/sources.json').read_text())
assert re.fullmatch('[0-9a-f]{40}', manifest['sourceCommit'])
assert {asset['output'] for asset in manifest['screenshots']} == images - {'assets/icon.png'}
for asset in manifest['screenshots']:
    data = (root / asset['output']).read_bytes()
    assert hashlib.sha256(data).hexdigest() == asset['outputSha256'], asset['output']
assert '应用源代码' in pages[0].read_text()
assert "does not contain the application's source code" in pages[1].read_text()
print('PASS: 2.5 review and 2.4 availability, 24 built-in tools, Website Edition plugin links, bilingual anchors, links, image parity, <2 MB/page, publication boundaries and asset hashes')
