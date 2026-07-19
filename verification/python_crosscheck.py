#!/usr/bin/env python3
"""Independent exact cross-check with a deterministic scientific certificate."""
from __future__ import annotations

import argparse
import json
import math
import platform
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

ROOT = Path(__file__).resolve().parents[1]


def K(n: int) -> sp.Matrix:
    matrix = [[0] * n for _ in range(n)]
    for b in range(n):
        for a in range(n):
            matrix[b][(a * b) % n] += 1
    return sp.Matrix(matrix)


def predicted_smith(n: int) -> list[int]:
    factors = sp.factorint(n)
    tau = int(sp.divisor_count(n))
    return [
        math.prod(int(p) ** ((k * (e + 1)) // tau) for p, e in factors.items())
        for k in range(tau)
    ]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '--output',
        type=Path,
        default=ROOT / 'certificates' / 'python_crosscheck.json',
    )
    parser.add_argument('--telemetry-out', type=Path)
    args = parser.parse_args()

    x = sp.symbols('x')
    rank_ok = True
    smith_ok = True
    char_ok = True
    for n in range(2, 25):
        matrix = K(n)
        rank_ok &= matrix.rank() == sp.divisor_count(n)
        if n <= 16:
            smith = smith_normal_form(matrix, domain=ZZ)
            diagonal = [int(abs(smith[i, i])) for i in range(n) if smith[i, i] != 0]
            smith_ok &= diagonal == predicted_smith(n)
        if n <= 12:
            expected = x ** (n - sp.divisor_count(n))
            for d in sp.divisors(n):
                expected *= x - d * sp.totient(n // d)
            char_ok &= sp.expand(matrix.charpoly(x).as_expr() - expected) == 0

    certificate = {
        'certificate_policy': (
            'Scientific values only; runtime versions, telemetry and absolute paths are excluded.'
        ),
        'characteristic_polynomial_n_2_12': bool(char_ok),
        'exact_arithmetic': True,
        'rank_equals_tau_n_2_24': bool(rank_ok),
        'smith_formula_n_2_16': bool(smith_ok),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(certificate, indent=2, sort_keys=True, ensure_ascii=False) + '\n',
        encoding='utf-8',
    )
    if args.telemetry_out:
        telemetry = {
            'python': platform.python_version(),
            'sympy': sp.__version__,
        }
        args.telemetry_out.parent.mkdir(parents=True, exist_ok=True)
        args.telemetry_out.write_text(
            json.dumps(telemetry, indent=2, sort_keys=True) + '\n', encoding='utf-8'
        )
    print(json.dumps(certificate, indent=2, sort_keys=True, ensure_ascii=False))
    return 0 if rank_ok and smith_ok and char_ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
