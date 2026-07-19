#!/usr/bin/env python3
from __future__ import annotations
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


claims = rows(ROOT / 'claims/PRIME_SCIENTIFIC_CLAIMS_22.csv')
anchors = rows(ROOT / 'claims/PROOF_ANCHORS.csv')
protocols = rows(ROOT / 'claims/PROTOCOLS_22.csv')
ids = {row['claim_id'] for row in claims}

if len(claims) != 22:
    errors.append(f'claim count {len(claims)}')
if {row['claim_id'] for row in anchors} != ids:
    errors.append('anchor IDs mismatch')
if {row['claim_id'] for row in protocols} != ids:
    errors.append('protocol IDs mismatch')

anchor_by_id = {row['claim_id']: row for row in anchors}
protocol_by_id = {row['claim_id']: row for row in protocols}

for claim in claims:
    claim_id = claim['claim_id']
    raw = claim.get('evidence_paths', '') or claim.get('evidence_path', '')
    evidence_paths = [item.strip() for item in raw.split(';') if item.strip()]
    if not evidence_paths:
        errors.append(f'missing evidence declaration {claim_id}')
    for rel in evidence_paths:
        if not (ROOT / rel).is_file():
            errors.append(f'missing evidence {claim_id}: {rel}')

    anchor = anchor_by_id.get(claim_id)
    if anchor:
        path = ROOT / anchor['evidence_path']
        if not path.is_file():
            errors.append(f'missing anchor evidence {claim_id}: {anchor["evidence_path"]}')
        else:
            actual = sha256(path)
            if actual != anchor['sha256']:
                errors.append(
                    f'anchor hash mismatch {claim_id}: {actual} != {anchor["sha256"]}'
                )
            protocol = protocol_by_id.get(claim_id)
            if protocol and protocol.get('input_hashes') != anchor['sha256']:
                errors.append(f'protocol input hash mismatch {claim_id}')

obj = {
    'schema': 'multiplicative_walk.claim_linter.v0.1',
    'status': 'PASS' if not errors else 'FAIL',
    'claims': len(claims),
    'anchors': len(anchors),
    'protocols': len(protocols),
    'errors': errors,
}
print(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True))
raise SystemExit(0 if not errors else 1)
