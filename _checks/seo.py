"""Audit the Work catalog and published HTML. No browser or JavaScript required."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
from urllib.robotparser import RobotFileParser
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://mvaneijgen.nl/'
WORK = SITE + 'work/'
BUILDS = {'clip-path': 'dist/client', 'colors': '.output/public', 'dungeon54': 'dist-public',
          'launcher': 'public', 'longboardsetup': 'docs', 'mijn-tic-en-ik': '.output/public'}


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.tags, self.anchors, self.schemas = {}, [], []
        self.h1 = self.grids = 0
        self.cards, self.launches, self.tiles = [], [], []
        self.footer_projects = []
        self.hire_links = []
        self.screen = None
        self.story = False
        self.paragraphs = 0
        self.schema = self.title = False
        self.feed(source.decode())
        self.close()

    def handle_starttag(self, name, attrs):
        a = dict(attrs)
        if name == 'title' and 'title' not in self.tags:
            self.title = True
        elif name == 'html':
            self.tags['lang'] = a.get('lang')
        elif name == 'h1':
            self.h1 += 1
        elif name == 'div' and 'work' in a.get('class', '').split():
            self.grids += 1
        elif name == 'div' and 'tool-tile' in a.get('class', '').split():
            self.tiles.append(a['id'])
        elif name == 'article' and 'case-story' in a.get('class', '').split():
            self.story = True
        elif name == 'p' and self.story:
            self.paragraphs += 1
        elif name == 'img' and a.get('fetchpriority') == 'high' and a.get('src', '').startswith('/img/work/'):
            self.screen = a
        elif name == 'a':
            if 'for-hire' in a.get('class', '').split():
                self.hire_links.append(a.get('href'))
            if 'footer-project' in a.get('class', '').split():
                self.footer_projects.append(urljoin(SITE, a['href']))
            if 'tool-launch' in a.get('class', '').split():
                self.launches.append(a['href'])
            if 'thumb' in a.get('class', '').split():
                self.cards.append(urljoin(SITE, a['href']))
            self.anchors.append((a.get('id'), a.get('href')))
        elif name == 'script':
            self.schema = a.get('type') == 'application/ld+json'
        elif name == 'link' and a.get('rel') == 'canonical':
            assert 'canonical' not in self.tags, 'duplicate canonical'
            self.tags['canonical'] = a['href']
        elif name == 'meta':
            key = a.get('name') or a.get('property', '')
            if key.startswith(('og:', 'twitter:')) or key in ('description', 'robots'):
                assert key not in self.tags, f'duplicate {key}'
                self.tags[key] = a['content']

    def handle_endtag(self, name):
        if name == 'article':
            self.story = False
        if name == 'title':
            self.title = False
        if name == 'script':
            self.schema = False

    def handle_data(self, data):
        if self.title:
            self.tags['title'] = data.strip()
        if self.schema:
            self.schemas.append(json.loads(data))


def asset(url, folder, relative, mime):
    if not args.live:
        return (folder / relative).read_bytes()
    # Restrict the release checker to the portfolio and its HTTPS subdomains.
    host = urlsplit(url)
    assert host.scheme == 'https' and (host.netloc == 'mvaneijgen.nl' or host.netloc.endswith('.mvaneijgen.nl')), url
    result = subprocess.check_output(['curl', '-fsS', '--max-time', '25', '--retry', '2',
                                      '-A', 'WhatsApp/2.24.20.89', '-w', '\n%{http_code} %{content_type}', url])
    data, status = result.rsplit(b'\n', 1)
    assert status.decode().split(';')[0] in ['200 ' + kind for kind in mime.split('|')], (url, status)
    return data


def check_portfolio_pages(folder):
    """Include older landing pages and error pages that sit outside the sitemap."""
    titles, descriptions = set(), set()
    files = list(folder.rglob('*.html'))
    for file in files:
        page = Page(file.read_bytes())
        assert page.hire_links == ['https://at-alloy.nl/'] * 2, f'Check For hire links on {file}'
        tags = page.tags
        if 'noindex' in tags['robots']:
            continue
        url = SITE + file.relative_to(folder).as_posix().removesuffix('index.html')
        assert tags['canonical'] == tags['og:url'] == url, file
        assert page.h1 == 1, file
        assert tags['title'] and tags['title'] not in titles, file
        assert tags['description'] and tags['description'] not in descriptions, file
        titles.add(tags['title'])
        descriptions.add(tags['description'])
    print(len(files), 'portfolio pages checked for hiring links and search metadata')


def check_page(url, folder, file):
    data = asset(url, folder, file, 'text/html')
    page = Page(data)
    t = page.tags
    assert t['canonical'] == t['og:url'] == url, url
    assert t['title'] and t['lang'] and t['description'] and 'noindex' not in t['robots'], url
    assert t['og:site_name'] and t['og:locale'], url
    assert b'og:image' in data[:8192] and t['og:image'].startswith('https://'), url
    assert t['twitter:card'] == 'summary_large_image' and t['og:type'] == 'website', url
    assert (t['og:image:width'], t['og:image:height']) == ('1200', '630'), url
    for name in ('title', 'description', 'image', 'image:alt'):
        assert t['og:' + name] and t['og:' + name] == t['twitter:' + name], (url, name)
    return page


def check_image(page, base, folder):
    image = page.tags['og:image']
    assert image.startswith(base), image
    mime = page.tags['og:image:type']
    data = asset(image, folder, image[len(base):], mime)
    assert len(data) < 300000, image
    if mime == 'image/png':
        assert data.startswith(b'\x89PNG\r\n\x1a\n') and data[16:24] == bytes.fromhex('000004b000000276'), image
    else:
        assert mime == 'image/jpeg' and data.startswith(b'\xff\xd8'), image
        # Read the baseline or progressive JPEG frame dimensions.
        pos = 2
        while data[pos:pos+2] not in (b'\xff\xc0', b'\xff\xc2'):
            assert pos < len(data) and data[pos] == 255, image
            pos += 2 + int.from_bytes(data[pos+2:pos+4], 'big')
        assert data[pos+5:pos+9] == bytes.fromhex('027604b0'), image


def project_url(key):
    return WORK + key + '/'


def check_project(tool):
    key = tool['id']
    url = project_url(key)
    page = check_page(url, args.site, f'work/{key}/index.html')
    check_image(page, SITE, args.site)
    assert page.h1 == 1 and page.tags['lang'] == 'nl' and page.paragraphs, key
    assert page.tags['og:image'].startswith(SITE + 'img/work/' + key + '-case-'), key
    schema, = page.schemas
    assert schema['@type'] == 'CreativeWork' and schema['@id'] == schema['url'] == url, key
    assert schema['name'] == tool['title'] and schema['image'] == page.tags['og:image'], key
    assert schema['description'] == page.tags['description'] and schema['isPartOf']['@id'] == WORK, key
    assert schema['about']['@id'] == tool['url'] + '#app' and schema['about']['url'] == tool['url'], key
    hrefs = {href for _, href in page.anchors}
    assert tool['url'] in hrefs and '/work/#' + key in hrefs, key
    assert page.cards == [project_url(other) for other in tool['related']], key
    assert page.launches == [tools[other]['url'] for other in tool['related']], key
    assert page.screen and page.screen['alt'] and page.screen['src'] in hrefs, key
    path = page.screen['src'].lstrip('/')
    assert asset(SITE + path, args.site, path, 'image/jpeg').startswith(b'\xff\xd8'), key
    return page.tags


def check_tool(tool):
    key, base = tool['id'], tool['url']
    folder = ROOT.parent / key / BUILDS.get(key, '')
    xml = asset(base + 'sitemap.xml', folder, 'sitemap.xml', 'application/xml|text/xml')
    urls = [e.text for e in ElementTree.fromstring(xml).findall('.//{*}loc')]
    assert base in urls and len(set(urls)) == len(urls), key
    if urlsplit(base).path == '/':
        robots = asset(base + 'robots.txt', folder, 'robots.txt', 'text/plain')
        assert (base + 'sitemap.xml').encode() in robots, key
    images = set()
    games = 0
    for url in urls:
        assert url.startswith(base) and url.endswith('/') and '..' not in url, url
        page = check_page(url, folder, url[len(base):] + 'index.html')
        if page.tags['og:image'] not in images:
            check_image(page, base, folder)
            images.add(page.tags['og:image'])
        if url == base:
            assert page.h1 == 1 and len(page.schemas) == 1, key
            schema = page.schemas[0]
            assert schema['@type'] == 'WebApplication' and schema['@id'] == base + '#app', key
            assert schema['name'] == tool['title'] and schema['description'] == tool['description'], key
            assert schema['isPartOf']['@id'] == WORK and schema['inLanguage'] == tool['lang'], key
            assert schema['image'] == page.tags['og:image'] == urljoin(base, tool['image']), key
            hrefs = {href for _, href in page.anchors}
            assert WORK + '#' + key in hrefs, key
            assert all(tools[other]['url'] in hrefs for other in tool['related']), key
        elif key == 'dungeon54' and url != base + 'card-tables/':
            game, = page.schemas
            assert 'VideoGame' in game['@type'] and game['url'] == url and game['image'] == page.tags['og:image'], url
            games += 1
    print(key, len(urls), 'pages,', len(images), 'images,', games, 'games')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live', action='store_true', help='Fetch deployed files instead of local build output')
    parser.add_argument('--site', type=Path, help='Also verify a local Jekyll output directory')
    parser.add_argument('ids', nargs='*', help='Tool IDs. Defaults to all tools.')
    args = parser.parse_args()
    catalog = json.loads(subprocess.check_output([
        'ruby', '-ryaml', '-rjson', '-rdate', '-e',
        'puts JSON.generate(YAML.safe_load_file(ARGV[0], permitted_classes: [Time, Date]))',
        str(ROOT / '_data/tools.yml')]))
    tools = {t['id']: t for t in catalog}
    assert len(tools) == len(catalog) == len({t['url'] for t in catalog})
    if args.site:
        check_portfolio_pages(args.site)
    if args.live or args.site:
        work = check_page(WORK, args.site, 'work/index.html')
        home = check_page(SITE, args.site, 'index.html')
        for page in [work, home]:
            check_image(page, SITE, args.site)
            assert page.h1 == 1
        entries = json.loads(asset(WORK + 'catalog.json', args.site, 'work/catalog.json', 'application/json'))
        assert entries == catalog, 'Work catalog does not match the YAML source'
        listing, = work.schemas
        assert listing['@type'] == 'CollectionPage' and listing['@id'] == WORK
        items = listing['mainEntity']['itemListElement']
        assert work.grids == 1 and home.cards == work.cards[:6], 'Work and homepage grids disagree'
        assert listing['mainEntity']['numberOfItems'] == len(set(work.cards)) == len(work.cards)
        assert [e['item']['url'] for e in items] == work.cards, 'Work schema differs from grid'
        cases = {project_url(key): key for key in tools}
        assert set(cases) <= set(work.cards), 'Missing tool project'
        for page in [work, home]:
            assert page.footer_projects == work.cards[:3], 'Footer should link to the latest three projects'
            assert page.tiles == [cases[url] for url in page.cards if url in cases]
            assert page.launches == [tools[key]['url'] for key in page.tiles], 'Missing or misplaced Open tool link'
        for entry in items:
            item = entry['item']
            if item['url'] in cases:
                assert item['about']['url'] == tools[cases[item['url']]]['url']
        with ThreadPoolExecutor(max_workers=4) as pool:
            previews = list(pool.map(check_project, catalog))
        for field in ['title', 'description', 'og:image']:
            assert len({tags[field] for tags in previews}) == len(catalog), f'Duplicate project {field}'
        sitemap = asset(SITE + 'sitemap.xml', args.site, 'sitemap.xml', 'application/xml|text/xml')
        urls = {e.text for e in ElementTree.fromstring(sitemap).findall('.//{*}loc')}
        assert WORK in urls
        projects = {url for url in urls if url.startswith(WORK) and url != WORK}
        assert projects == {e['item']['url'] for e in items if e['item']['@type'] == 'CreativeWork'}
        robots = asset(SITE + 'robots.txt', args.site, 'robots.txt', 'text/plain')
        rules = RobotFileParser()
        rules.parse(robots.decode().splitlines())
        for path in [WORK, SITE + 'keyboard/', SITE + 'sitemap.xml']:
            assert rules.can_fetch('Googlebot', path), path
        expected = [SITE + 'sitemap.xml', SITE + 'keyboard/sitemap.xml']
        if args.live and b'content signals' in robots.lower() and not rules.site_maps():
            # Cloudflare can serve its previous managed response until the edge TTL expires.
            print('::warning::Cached robots.txt lacks sitemap references. Checking a fresh response.')
            robots = asset(SITE + 'robots.txt?check=work', None, '', 'text/plain')
        assert all(item.encode() in robots for item in expected), 'Missing sitemap reference in robots.txt'
        print(f'Portfolio, Work, {len(previews)} project pages and catalog OK')
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(check_tool, [tools[k] for k in args.ids] if args.ids else catalog))
