"""Offline integrity and cross-table checks for the Z5II sample set. Python 3.9+."""
import base64
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
IDS = (7735, 7736, 7737, 7738, 7740, 7741, 7742, 7743, 7744, 7745, 7746)
CC0 = 'https://creativecommons.org/publicdomain/zero/1.0/'


def check(condition, label):
    if not condition:
        raise ValueError(label)


def run():
    with (ROOT / 'manifest.csv').open(encoding='utf-8', newline='') as stream:
        records = list(csv.DictReader(stream))
    check([int(r['id']) for r in records] == list(IDS), 'unexpected sample set')
    raw_paths = {f'nef/{i}.NEF' for i in IDS}
    expected = raw_paths | {'manifest.csv', 'overlay/index.html'}
    digests = {}
    for line in (ROOT / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        digest, path = line.split('  ', 1)
        check(path in expected and path not in digests, 'unexpected checksum entry')
        digests[path] = digest
    check(set(digests) == expected, 'incomplete checksums')
    for name, digest in digests.items():
        check(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
    html = (ROOT / 'overlay/index.html').read_text(encoding='utf-8')
    payload = re.search(r'<script type="application/json" id="payload">(.*?)</script>', html, re.S)
    check(payload is not None, 'missing overlay data')
    photos = json.loads(payload.group(1))
    check(len(photos) == len(IDS), 'unexpected overlay count')
    observations = 0
    for item, photo in zip(records, photos):
        i = int(item['id'])
        path = f'nef/{i}.NEF'
        check(item['path'] == path and item['license'] == CC0, path)
        check(item['source'].startswith(f'https://raw.pixls.us/getfile.php/{i}/nice/'), path)
        check(int(item['bytes']) == (ROOT / path).stat().st_size, path)
        check(photo['id'] == i and photo['sha256'] == digests[path] == item['sha256'], path)
        check(photo['origin'] == 'JpgFromRaw' and photo['crop'] == item['crop'], path)
        check(len(photo['positions']) == int(item['points']), path)
        check(photo['preferred'] in photo['positions'], path)
        jpg = base64.b64decode(photo['img'], validate=True)
        check(jpg.startswith(b'\xff\xd8') and jpg.endswith(b'\xff\xd9'), path)
        observations += len(photo['positions'])
    check(observations == 287, 'unexpected point count')
    print(f'OK: {len(photos)} NEFs, {observations} AF observations, offline viewer and SHA-256 checksums.')


if __name__ == '__main__':
    try:
        run()
    except (ValueError, KeyError, OSError, TypeError, csv.Error) as error:
        sys.exit(f'FAILED: {error}')
