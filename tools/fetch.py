import json
import os
import sys
import urllib.request


def main():
    with open('source.json', encoding='utf-8') as f:
        data = json.load(f)
    items = data.get('items', [])
    if not items:
        print('source.json 里没有 items')
        return 1
    for it in items:
        src, dest = it['src'], it['dest']
        d = os.path.dirname(dest)
        if d:
            os.makedirs(d, exist_ok=True)
        req = urllib.request.Request(src, headers={'User-Agent': 'courseware-bot/1.0'})
        with urllib.request.urlopen(req, timeout=120) as r:
            body = r.read()
        with open(dest, 'wb') as out:
            out.write(body)
        print('saved', dest, len(body), 'bytes')
    return 0


if __name__ == '__main__':
    sys.exit(main())
