"""Measure public mobile pages in a fresh Chrome profile. Requires Lighthouse CLI."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
catalog = json.loads(subprocess.check_output([
    'ruby', '-ryaml', '-rjson', '-rdate', '-e',
    'puts JSON.generate(YAML.safe_load_file(ARGV[0], permitted_classes: [Time, Date]))',
    str(root / '_data/tools.yml')]))
pages = {tool['id']: tool['url'] for tool in catalog}
pages.update({'work/' + tool['id']: 'https://mvaneijgen.nl/work/' + tool['id'] + '/' for tool in catalog})
pages.update(home='https://mvaneijgen.nl/', work='https://mvaneijgen.nl/work/')
print('Page                 SEO  Perf   LCP ms     CLS  TBT ms   Review', flush=True)
failed = []
with tempfile.TemporaryDirectory() as tmp:
    report = Path(tmp) / 'report.json'
    for key in sys.argv[1:] or pages:
        subprocess.run(['lighthouse', pages[key], '--quiet', '--only-categories=seo,performance',
                        '--chrome-flags=--headless --disable-extensions', '--output=json',
                        '--output-path=' + str(report)], check=True)
        result = json.loads(report.read_text())
        audits = result['audits']
        scores = result['categories']
        seo = round(scores['seo']['score'] * 100)
        perf = round(scores['performance']['score'] * 100)
        lcp = audits['largest-contentful-paint']['numericValue']
        cls = audits['cumulative-layout-shift']['numericValue']
        tbt = audits['total-blocking-time']['numericValue']
        flags = [label for label, over in [('SEO', seo < 100), ('LCP', lcp > 2500),
                                           ('CLS', cls > .1), ('TBT', tbt > 200)] if over]
        print(f'{key:20} {seo:3} {perf:5} {lcp:8.0f} {cls:7.3f} {tbt:7.0f}   {" ".join(flags)}', flush=True)
        if seo < 100:
            failed.append(key)
            for ref in scores['seo']['auditRefs']:
                item = audits[ref['id']]
                if item['score'] == 0:
                    print('  ', ref['id'], item['title'], flush=True)
if failed:
    sys.exit('Review Lighthouse SEO for ' + ', '.join(failed))
