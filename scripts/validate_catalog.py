"""Validate catalog metadata and optionally probe upstream URL reachability."""
import argparse
import csv
import datetime
import json
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = set('network leak acoustic demand pump quality treatment cyber sewer drainage wastewater asset context'.split())
PROVENANCE = set('field experimental synthetic model mixed derived administrative unspecified'.split())
ACCESS = {'public', 'portal', 'request'}
FIELDS = set('category id name_en name_zh provenance access url related_url description_en description_zh format tasks license source_reviewed'.split())

def probe(url):
    try:
        req = urllib.request.Request(url, method='HEAD', headers={'User-Agent': 'SmartWaterCatalogLinkCheck/1.0'})
        with urllib.request.urlopen(req, timeout=12) as res:
            return url, str(res.status)
    except urllib.error.HTTPError as exc:
        return url, f'HTTP {exc.code} (manual review; may be rate limited or HEAD blocked)'
    except Exception as exc:
        return url, f'{type(exc).__name__}: {exc}'

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--links', action='store_true')
    args = parser.parse_args()
    rows = json.loads((ROOT/'data/datasets.json').read_text(encoding='utf-8'))
    with (ROOT/'data/datasets.csv').open(encoding='utf-8-sig', newline='') as f:
        csv_rows = list(csv.DictReader(f))
    assert rows == csv_rows, 'CSV and JSON differ'
    assert len({r['id'] for r in rows}) == len(rows), 'Duplicate IDs'
    assert len({r['url'] for r in rows}) == len(rows), 'Duplicate primary links'
    languages = {'README.md': 'English', 'README.zh-CN.md': '简体中文',
                 'README.zh-TW.md': '繁體中文', 'README.ja.md': '日本語'}
    readmes = [(ROOT/f).read_text(encoding='utf-8') for f in languages]
    for (filename, label), doc in zip(languages.items(), readmes):
        nav = '**Language**: ' + ' | '.join(
            f'**{name}**' if path == filename else f'[{name}]({path})'
            for path, name in languages.items()
        )
        assert nav in doc, f'Invalid language navigation: {filename}'
        anchors = set(re.findall(r'<a id="([^"]+)"></a>', doc))
        assert CATEGORIES | {'related', 'quick-start'} <= anchors, filename
        for target in re.findall(r'\]\(([^)]+)\)', doc):
            if target.startswith('#'):
                assert target[1:] in anchors, (filename, target)
            elif not urlparse(target).scheme:
                assert (ROOT/target).is_file(), (filename, target)
    external_links = [set(re.findall(r'\]\((https://[^)]+)\)', doc)) for doc in readmes]
    assert all(links == external_links[0] for links in external_links), 'README external link sets differ'
    for r in rows:
        assert set(r) == FIELDS, r['id']
        assert all(r[k].strip() for k in FIELDS - {'related_url'}), r['id']
        assert re.fullmatch(r'[a-z0-9-]+', r['id']), r['id']
        assert r['category'] in CATEGORIES and r['provenance'] in PROVENANCE and r['access'] in ACCESS, r['id']
        datetime.date.fromisoformat(r['source_reviewed'])
        for k in ('url', 'related_url'):
            if r[k]:
                p = urlparse(r[k]); assert p.scheme == 'https' and p.netloc, r['id']
        assert all(f']({r["url"]})' in doc for doc in readmes), r['id']
    print(f'PASS: {len(rows)} records; CSV/JSON parity, unique IDs/URLs, metadata, four-language README links and navigation')
    if args.links:
        urls = sorted({r[k] for r in rows for k in ('url','related_url') if r[k]})
        with ThreadPoolExecutor(max_workers=6) as pool:
            for url, status in pool.map(probe, urls):
                print(status, url)
        print('HTTP results are advisory; verify failures manually. No raw files were downloaded.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
