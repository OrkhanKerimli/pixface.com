#!/usr/bin/env python3
"""Check Jekyll's built SEO output using only Python's standard library."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urljoin, urlsplit


class Element:
    def __init__(self, tag, attrs=()):
        self.tag, self.attrs, self.children = tag, dict(attrs), []

    def find(self, tag):
        result = []
        for child in self.children:
            if isinstance(child, Element):
                if child.tag == tag:
                    result.append(child)
                result.extend(child.find(tag))
        return result

    def text(self):
        return ''.join(c.text() if isinstance(c, Element) else c for c in self.children)


class Document(HTMLParser):
    void = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
            'link', 'meta', 'param', 'source', 'track', 'wbr'}

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = Element('document')
        self.stack = [self.root]
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        node = Element(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in self.void:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.void:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else '_site').resolve()
    origin = 'https://pixface.app'
    files = sorted(root.rglob('*.html'))
    check(files, f'No built HTML found in {root}')
    docs = {p: Document(p.read_text()).root for p in files}
    canonicals, titles, descriptions = set(), set(), set()
    stylesheets = set()

    def resolve(value, page_url):
        url = urlsplit(urljoin(page_url, value))
        if url.scheme not in ('http', 'https') or url.netloc != 'pixface.app':
            return None
        path = root / unquote(url.path).lstrip('/')
        if path.is_dir():
            path /= 'index.html'
        check(path.is_file(), f'{page_url}: missing target {value}')
        if url.fragment and path.suffix == '.html':
            ids = {n.attrs.get('id') for n in docs[path].find('a')}
            # IDs can belong to any element, including main, headings and sections.
            ids.update(re.findall(r'\bid="([^"]+)"', path.read_text()))
            check(unquote(url.fragment) in ids, f'{page_url}: missing fragment {value}')
        return path

    for path, doc in docs.items():
        relative = path.relative_to(root).as_posix()
        page_url = origin + '/' + relative.removesuffix('index.html')
        check(len(doc.find('h1')) == 1, f'{relative}: expected one H1')
        title = doc.find('title')[0].text().strip()
        check(0 < len(title) <= 60 and title not in titles, f'{relative}: invalid/duplicate title')
        titles.add(title)
        metas = {n.attrs.get('name', n.attrs.get('property')): n.attrs.get('content')
                 for n in doc.find('meta')}
        description = metas.get('description', '')
        check(0 < len(description) <= 155 and description not in descriptions,
              f'{relative}: invalid/duplicate description')
        descriptions.add(description)
        canonical = [n.attrs['href'] for n in doc.find('link') if n.attrs.get('rel') == 'canonical']
        check(canonical == [page_url], f'{relative}: incorrect canonical {canonical}')
        canonicals.add(page_url)
        check(metas.get('og:url') == page_url, f'{relative}: incorrect Open Graph URL')
        check(metas.get('og:image') == metas.get('twitter:image'), f'{relative}: social image mismatch')
        resolve(metas['og:image'], page_url)
        check('1560982234' in metas.get('apple-itunes-app', ''), f'{relative}: missing smart banner')
        check('noindex' not in metas.get('robots', ''), f'{relative}: unexpected noindex')
        local_styles = [n.attrs['href'] for n in doc.find('link')
                        if n.attrs.get('rel') == 'stylesheet'
                        and urlsplit(n.attrs.get('href', '')).path == '/main.css']
        check(len(local_styles) == 1, f'{relative}: expected one main stylesheet')
        version = parse_qs(urlsplit(local_styles[0]).query).get('v', [''])[0]
        check(bool(re.fullmatch(r'[a-f0-9]{40}|\d{10,}', version)),
              f'{relative}: missing CSS deployment version; returning visitors may see stale styles')
        stylesheets.add(local_styles[0])
        for tag, attr in [('a', 'href'), ('link', 'href'), ('img', 'src'), ('script', 'src')]:
            for node in doc.find(tag):
                if attr in node.attrs:
                    check(node.attrs[attr], f'{relative}: empty {tag} {attr}')
                    resolve(node.attrs[attr], page_url)
                if tag == 'img':
                    check('alt' in node.attrs, f'{relative}: missing image alt')
                    check(int(node.attrs.get('width', 0)) > 0 and int(node.attrs.get('height', 0)) > 0,
                          f'{relative}: missing image dimensions')
        for script in doc.find('script'):
            if script.attrs.get('type') == 'application/ld+json':
                json.loads(script.text())

    check(len(stylesheets) == 1, 'Pages use different stylesheet versions')
    css = (root / 'main.css').read_text()
    check('.landingContent' in css and '.heroHeading' in css,
          'Built stylesheet is missing landing-page styles')
    home = docs[root / 'index.html']
    graphs = [json.loads(n.text()) for n in home.find('script')
              if n.attrs.get('type') == 'application/ld+json']
    graph = graphs[0]['@graph']
    schema = next(n for n in graph if n['@type'] == 'FAQPage')
    visible = [(d.find('summary')[0].text().strip(),
                next(p for p in d.find('p') if p.attrs.get('class') == 'faqAnswer').text().strip())
               for d in home.find('details')]
    structured = [(q['name'], q['acceptedAnswer']['text']) for q in schema['mainEntity']]
    check(visible == structured and len(visible) == 8, 'Visible FAQ and JSON-LD differ')
    app = next(n for n in graph if n['@type'] == 'SoftwareApplication')
    check('aggregateRating' not in app, 'Unexpected rating markup')
    for path in files:
        check('jquery' not in path.read_text().lower(), f'{path}: client-side content dependency')
    sitemap = ET.parse(root / 'sitemap.xml')
    locations = [n.text for n in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    check(len(locations) == len(set(locations)), 'Duplicate sitemap entries')
    check(set(locations) == canonicals, f'Sitemap differs from page canonicals: {locations}')
    for location in locations:
        resolve(location, origin + '/')
    robots = (root / 'robots.txt').read_text()
    check('Sitemap: https://pixface.app/sitemap.xml' in robots, 'Missing robots sitemap')
    check('Disallow: /' not in robots, 'Crawling is blocked')
    check(not (root / 'app.md').exists(), 'Research document leaked into public build')
    check(not (root / 'assets/store/full').exists(), 'Original screenshots leaked into public build')
    check(not (root / 'assets/screenshot').exists(), 'Original hero leaked into public build')
    print(f'PASS: {len(files)} pages, unique metadata, H1s, canonicals, social tags, '
          f'JSON-LD, {len(visible)} FAQ pairs, local assets/anchors, sitemap and robots.')


if __name__ == '__main__':
    main()
