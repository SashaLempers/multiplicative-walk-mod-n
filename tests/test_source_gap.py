#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
obj = json.loads((ROOT / 'SOURCE_GAP.json').read_text(encoding='utf-8'))
expected = {'theory/jordan_form.tex', 'theory/absorption_distribution.tex'}
errors = []
if obj.get('status') != 'BLOCKING_SOURCE_GAP':
    errors.append('SOURCE_GAP status is not blocking')
if set(obj.get('missing_exact_sources', [])) != expected:
    errors.append('missing-source declaration changed')
for rel in expected:
    if (ROOT / rel).exists():
        errors.append(f'{rel} exists; provenance review is required before closing the gap')
report = (ROOT / 'main_report.tex').read_text(encoding='utf-8')
for rel in expected:
    if rel.removesuffix('.tex') not in report and rel not in report:
        errors.append(f'main_report.tex no longer references {rel}')
if (ROOT / 'historical_render/main_report_22_pages.pdf').exists():
    errors.append('historical PDF must remain release-only')
if errors:
    raise SystemExit('\n'.join(f'FAIL: {x}' for x in errors))
print('PASS source gap remains explicit; no source or historical PDF was silently inserted')
