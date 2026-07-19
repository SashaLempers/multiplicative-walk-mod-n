#!/usr/bin/env python3
from __future__ import annotations
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def run(copy_root: Path, temp_root: Path) -> bytes:
    certificate = temp_root / 'certificate.json'
    env = os.environ.copy()
    env['TMPDIR'] = str(temp_root)
    command = [
        sys.executable,
        'verification/jordan_absorption_crosscheck.py',
        '--jordan-limit', '30',
        '--distribution-limit', '20',
        '--time-limit', '6',
        '--expectation-limit', '100',
        '--integrality-limit', '50000',
        '--no-write-example-data',
        '--output', str(certificate),
    ]
    subprocess.run(command, cwd=copy_root, env=env, check=True, stdout=subprocess.DEVNULL)
    return certificate.read_bytes()

with tempfile.TemporaryDirectory(prefix='prime-determinism-a-') as a, tempfile.TemporaryDirectory(prefix='prime-determinism-b-') as b:
    ca, cb = Path(a) / 'repo', Path(b) / 'different-workspace-name'
    ignore = shutil.ignore_patterns('.git', '__pycache__', '.pytest_cache', 'runtime_logs')
    shutil.copytree(ROOT, ca, ignore=ignore)
    shutil.copytree(ROOT, cb, ignore=ignore)
    ba, bb = run(ca, Path(a)), run(cb, Path(b))
    if ba != bb:
        raise SystemExit(
            f'certificate mismatch: {hashlib.sha256(ba).hexdigest()} != {hashlib.sha256(bb).hexdigest()}'
        )
    print(f'PASS deterministic certificate {hashlib.sha256(ba).hexdigest()}')
