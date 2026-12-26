"""Refresh only the three public quantum links in both profile languages."""
from pathlib import Path
from html.parser import HTMLParser
import re
from urllib.request import urlopen, Request
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://joestarzhang.cn/'
LESSON = re.compile(re.escape(SITE) + r'article--quantum-mechanics-lesson-([0-9]{3,5})\.html')
START = '<!-- quantum:start -->'
END = '<!-- quantum:end -->'


def read(url):
    with urlopen(Request(url, headers={'User-Agent':'Kurimi-hutao-profile/1.0'}),timeout=15) as response:
        if response.geturl() != url:
            raise ValueError('Unexpected redirect')
        return response.read(2_000_000).decode('utf-8-sig')


class Titles(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.values = []

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if tag == 'title':
            self.in_title = True
        if tag == 'meta' and props.get('property') == 'og:title':
            self.values.append(props.get('content', ''))

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False

    def handle_data(self, value):
        if self.in_title:
            self.values.append(value)


def entry(number, url, source):
    titles = Titles()
    titles.feed(source)
    for value in titles.values:
        title = re.split(r'\s+[|｜]\s+', ' '.join(value.split()), 1)[0]
        match = re.fullmatch(r'第\s*0*(\d+)\s*课\s*[：:｜|·—-]\s*(.{1,120})', title)
        if match and int(match[1]) == number:
            safe = re.sub(r'([\\\[\]*_<>!&~$"' + chr(96) + r'])', lambda m: '&#%s;' % ord(m[1]), match[2])
            return f'- [{number}　{safe}]({url})'
    raise ValueError(f'Cannot verify title for lesson {number}')


def update(fetch=read, root=ROOT):
    sitemap = ET.fromstring(fetch(SITE+'sitemap.xml'))
    found = {}
    for loc in sitemap.iter():
        if loc.tag.split('}')[-1] != 'loc':
            continue
        url = (loc.text or '').strip()
        m = LESSON.fullmatch(url)
        if m:
            found[int(m[1])] = url
    newest = sorted(found, reverse=True)[:3]
    if len(newest) < 3:
        raise ValueError('Incomplete sitemap')
    pending = {}
    for filename in ('README.md','README.zh-CN.md'):
        path = root / filename
        original = path.read_text(encoding='utf-8')
        if original.count(START) != 1 or original.count(END) != 1:
            raise ValueError('Check the README markers')
        before, rest = original.split(START)
        prior, after = rest.split(END)
        old = [int(n) for n in LESSON.findall(prior)]
        if old and newest[0] < max(old):
            print('Cached sitemap, leaving the current list unchanged.')
            return
        pending[path] = (before,after,original)
    rows = '\n'.join(entry(i, found[i], fetch(found[i])) for i in newest)
    for path,(before,after,original) in pending.items():
        replacement = before+START+'\n'+rows+'\n'+END+after
        if replacement != original:
            path.write_text(replacement, encoding='utf-8')
    print('Verified lessons', *newest)


if __name__ == '__main__':
    update()
