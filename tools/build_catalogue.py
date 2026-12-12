#!/usr/bin/env python3
"""Rebuild the schema explorer's built-in catalogue data from data/catalogue.xlsx.

Usage:
    pip install openpyxl
    python3 tools/build_catalogue.py            # update schema-explorer/index.html
    python3 tools/build_catalogue.py --check    # exit 1 if the page is out of date

The workbook is the master copy. Sheets used: README (version in A1, date in A2),
Datasets, Fields, Identifiers and Agreements. The Linkage matrix sheet is derived
from Fields and is not read.
"""
import json, re, sys
from pathlib import Path
import openpyxl

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / 'data' / 'catalogue.xlsx'
PAGE = ROOT / 'schema-explorer' / 'index.html'
TAG = re.compile(r'(<script id="data" type="application/json">)(.*?)(</script>)', re.S)

def cell(v):
    if v is None:
        return ''
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v)

def rows(ws, width):
    out = []
    for r in ws.iter_rows(min_row=2, max_col=width, values_only=True):
        r = [cell(v) for v in r]
        if any(r):
            out.append(r)
    return out

def build():
    wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=True)
    a1 = cell(wb['README']['A1'].value)
    a2 = cell(wb['README']['A2'].value)
    version = re.search(r'version\s+(\d+(?:\.\d+)*)', a1, re.I)
    asof = re.search(r'\d{4}-\d{2}-\d{2}', a2)
    if not version or not asof:
        sys.exit('README!A1 must say "version N.N" and README!A2 must hold a YYYY-MM-DD date.')
    head = lambda name: [cell(c) for c in next(wb[name].iter_rows(max_row=1, values_only=True))]
    dcols = [h for h in head('Datasets') if h]
    acols = [h for h in head('Agreements') if h]
    data = {
        'version': 'v' + version.group(1),
        'asof': asof.group(0),
        'dcols': dcols,
        'datasets': rows(wb['Datasets'], len(dcols)),
        'fields': rows(wb['Fields'], 7),
        'identifiers': rows(wb['Identifiers'], 7),
        'acols': acols,
        'agreements': rows(wb['Agreements'], len(acols)),
    }
    ids = {d[0] for d in data['datasets']}
    bad = sorted({f[0] for f in data['fields']} - ids)
    if bad:
        sys.exit(f'Fields sheet names datasets that are not in Datasets: {", ".join(bad)}')
    return data

def main():
    data = build()
    js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    page = PAGE.read_text(encoding='utf-8')
    m = TAG.search(page)
    if not m:
        sys.exit('No <script id="data"> block found in the explorer page.')
    if m.group(2) == js:
        print(f'Up to date: catalogue {data["version"]}, {len(data["datasets"])} datasets, {len(data["fields"])} fields.')
        return
    if '--check' in sys.argv:
        sys.exit('The explorer page is out of date. Run: python3 tools/build_catalogue.py')
    PAGE.write_text(page[:m.start(2)] + js + page[m.end(2):], encoding='utf-8')
    print(f'Updated the explorer: catalogue {data["version"]}, {len(data["datasets"])} datasets, '
          f'{len(data["fields"])} fields, {len(data["agreements"])} agreements.')

if __name__ == '__main__':
    main()
