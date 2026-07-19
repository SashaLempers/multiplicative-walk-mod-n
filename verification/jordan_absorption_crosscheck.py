#!/usr/bin/env python3
"""Independent exact cross-checks for the second research campaign.

Uses Python's Fraction and SymPy exact matrices.  No floating-point value is
used to decide any identity.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import platform
import subprocess
import tempfile
import time
from fractions import Fraction
from pathlib import Path
from typing import Iterable, Sequence

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]


def factor_integer(n: int) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            a = 0
            while x % p == 0:
                x //= p
                a += 1
            out.append((p, a))
        p = 3 if p == 2 else p + 2
    if x > 1:
        out.append((x, 1))
    return out


def divisors_from_factorization(fac: Sequence[tuple[int, int]]) -> list[int]:
    ds = [1]
    for p, a in fac:
        old = list(ds)
        power = 1
        for _ in range(a):
            power *= p
            ds.extend(d * power for d in old)
    return sorted(ds)


def euler_phi(n: int) -> int:
    result = n
    for p, _ in factor_integer(n):
        result = result // p * (p - 1)
    return result


def compressed_matrix(n: int) -> sp.Matrix:
    ds = divisors_from_factorization(factor_integer(n))
    return sp.Matrix([
        [d * euler_phi(n // e) if e % d == 0 else 0 for e in ds]
        for d in ds
    ])


def support_rows(n: int) -> list[dict[str, object]]:
    fac = factor_integer(n)
    primes = [p for p, _ in fac]
    exps = {p: a for p, a in fac}
    rows: list[dict[str, object]] = []
    for mask in range(1 << len(primes)):
        support = [primes[i] for i in range(len(primes)) if mask >> i & 1]
        lam = n
        for p in support:
            lam = lam // p * (p - 1)
        alist = [exps[p] for p in support]
        rows.append({
            "support": support,
            "lambda": lam,
            "blocks": predicted_blocks(alist),
        })
    return rows


def poly_mul_int(a: Sequence[int], b: Sequence[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def predicted_blocks(alist: Sequence[int]) -> list[int]:
    if not alist:
        return [1]
    coeff = [1]
    for a in alist:
        coeff = poly_mul_int(coeff, [1] * a)
    degree = sum(a - 1 for a in alist)
    blocks: list[int] = []
    for j in range(degree // 2 + 1):
        multiplicity = coeff[j] - (coeff[j - 1] if j else 0)
        blocks.extend([degree - 2 * j + 1] * multiplicity)
    return sorted(blocks, reverse=True)


def observed_blocks(matrix: sp.Matrix, lam: int, max_size: int) -> list[int]:
    n = matrix.rows
    shifted = matrix - lam * sp.eye(n)
    nullities = [0]
    power = sp.eye(n)
    for _ in range(max_size):
        power = power * shifted
        nullities.append(n - power.rank())
    q = [nullities[k] - nullities[k - 1] for k in range(1, len(nullities))]
    counts = [q[k] - (q[k + 1] if k + 1 < len(q) else 0) for k in range(len(q))]
    blocks: list[int] = []
    for size, count in enumerate(counts, start=1):
        blocks.extend([size] * count)
    return sorted(blocks, reverse=True)


def jordan_check(limit: int) -> tuple[bool, list[dict[str, object]]]:
    failures: list[dict[str, object]] = []
    for n in range(2, limit + 1):
        matrix = compressed_matrix(n)
        for row in support_rows(n):
            predicted = row["blocks"]
            observed = observed_blocks(matrix, int(row["lambda"]), max(predicted))
            if observed != predicted:
                failures.append({
                    "n": n,
                    "support": row["support"],
                    "predicted": predicted,
                    "observed": observed,
                })
                return False, failures
    return True, failures


def rising_binomial_polynomial(t: int, r: int) -> Fraction:
    if r == 0:
        return Fraction(1)
    result = Fraction(1)
    for j in range(r):
        result *= t + j
    return result / math.factorial(r)


def prime_power_survival(p: int, a: int, t: int) -> Fraction:
    return Fraction(p - 1, p) ** t * sum(
        (rising_binomial_polynomial(t, r) / (p**r) for r in range(a)),
        start=Fraction(0),
    )


def survival_closed(n: int, t: int) -> Fraction:
    product = Fraction(1)
    for p, a in factor_integer(n):
        product *= 1 - prime_power_survival(p, a, t)
    return 1 - product


def full_transition_matrix(n: int) -> list[list[Fraction]]:
    counts = [[0] * n for _ in range(n)]
    for b in range(n):
        for a in range(n):
            counts[b][(a * b) % n] += 1
    return [[Fraction(x, n) for x in row] for row in counts]


def row_times_matrix(row: Sequence[Fraction], matrix: Sequence[Sequence[Fraction]]) -> list[Fraction]:
    n = len(row)
    out = [Fraction(0) for _ in range(n)]
    for i, x in enumerate(row):
        if x:
            for j, y in enumerate(matrix[i]):
                out[j] += x * y
    return out


def distribution_check(n_limit: int, t_limit: int) -> tuple[bool, list[dict[str, object]]]:
    failures: list[dict[str, object]] = []
    for n in range(2, n_limit + 1):
        matrix = full_transition_matrix(n)
        row = [Fraction(0)] * n
        row[1] = Fraction(1)
        if survival_closed(n, 0) != 1:
            failures.append({"n": n, "t": 0})
            return False, failures
        for t in range(1, t_limit + 1):
            row = row_times_matrix(row, matrix)
            observed = 1 - row[0]
            predicted = survival_closed(n, t)
            if observed != predicted:
                failures.append({
                    "n": n,
                    "t": t,
                    "observed": str(observed),
                    "predicted": str(predicted),
                })
                return False, failures
    return True, failures


def poly_add_frac(a: Sequence[Fraction], b: Sequence[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mul_frac(a: Sequence[Fraction], b: Sequence[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def q_polynomial(p: int, a: int) -> list[Fraction]:
    q = [Fraction(1)]
    rise = [Fraction(1)]
    fact = 1
    ppow = 1
    for r in range(1, a):
        rise = poly_mul_frac(rise, [Fraction(r - 1), Fraction(1)])
        fact *= r
        ppow *= p
        q = poly_add_frac(q, [x / (fact * ppow) for x in rise])
    return q

_EULERIAN: list[list[int]] = [[1]]


def eulerian_row(k: int) -> list[int]:
    while len(_EULERIAN) <= k:
        n = len(_EULERIAN)
        prev = _EULERIAN[-1]
        cur = []
        for j in range(n):
            cur.append((j + 1) * (prev[j] if j < len(prev) else 0)
                       + (n - j) * (prev[j - 1] if j else 0))
        _EULERIAN.append(cur)
    return _EULERIAN[k]


def moment_sum(k: int, x: Fraction) -> Fraction:
    if k == 0:
        return Fraction(1, 1) / (1 - x)
    row = eulerian_row(k)
    polynomial = sum((Fraction(c) * x**j for j, c in enumerate(row)), start=Fraction(0))
    return x * polynomial / (1 - x) ** (k + 1)


def expected_closed_from_factorization(fac: Sequence[tuple[int, int]]) -> Fraction:
    answer = Fraction(0)
    for mask in range(1, 1 << len(fac)):
        rho = Fraction(1)
        polynomial = [Fraction(1)]
        bits = 0
        for i, (p, a) in enumerate(fac):
            if mask >> i & 1:
                bits += 1
                rho *= Fraction(p - 1, p)
                polynomial = poly_mul_frac(polynomial, q_polynomial(p, a))
        term = sum((c * moment_sum(k, rho) for k, c in enumerate(polynomial)), start=Fraction(0))
        answer += term if bits % 2 else -term
    return answer


def expected_closed(n: int) -> Fraction:
    return expected_closed_from_factorization(factor_integer(n))


def recurrence_expectations(limit: int) -> list[Fraction]:
    values = [Fraction(0)] * (limit + 1)
    values[1] = Fraction(0)
    for n in range(2, limit + 1):
        ds = divisors_from_factorization(factor_integer(n))
        numerator = Fraction(n)
        for d in ds:
            if 1 < d < n:
                numerator += euler_phi(d) * values[d]
        values[n] = numerator / (n - euler_phi(n))
    return values


def expectation_check(limit: int) -> tuple[bool, list[dict[str, object]]]:
    recurrence = recurrence_expectations(limit)
    failures = []
    for n in range(2, limit + 1):
        closed = expected_closed(n)
        if closed != recurrence[n]:
            failures.append({"n": n, "closed": str(closed), "recurrence": str(recurrence[n])})
            return False, failures
    return True, failures


def prime_power_pmf_check(prime_count: int = 20, exponent_limit: int = 6, time_limit: int = 20) -> tuple[bool, list[dict[str, object]]]:
    failures: list[dict[str, object]] = []
    primes = list(sp.primerange(2, 1000))[:prime_count]
    for p in primes:
        for a in range(1, exponent_limit + 1):
            for m in range(1, time_limit + 1):
                observed = prime_power_survival(p, a, m - 1) - prime_power_survival(p, a, m)
                predicted = Fraction(math.comb(m + a - 2, a - 1) * (p - 1) ** (m - 1), p ** (m + a - 1))
                if observed != predicted:
                    failures.append({"p": p, "a": a, "m": m, "observed": str(observed), "predicted": str(predicted)})
                    return False, failures
    return True, failures


def semiprime_formula_check(prime_count: int = 30, exponent_limit: int = 8) -> tuple[bool, int, list[dict[str, object]]]:
    primes = list(sp.primerange(2, 1000))[:prime_count]
    failures: list[dict[str, object]] = []
    cases = 0
    for p in primes:
        for q in primes:
            if p == q:
                continue
            for a in range(1, exponent_limit + 1):
                cases += 1
                observed = expected_closed_from_factorization([(p, a), (q, 1)])
                d = p + q - 1
                predicted = Fraction(a * (p - 1) + 1) + Fraction(q**a * (q - 1), d**a)
                fractional_term = Fraction(q**a * (q - 1), d**a)
                if observed != predicted or fractional_term.denominator == 1:
                    failures.append({
                        "p": p, "q": q, "a": a,
                        "observed": str(observed), "predicted": str(predicted),
                        "fractional_term": str(fractional_term),
                    })
                    return False, cases, failures
    return True, cases, failures



def two_prime_minimum_formula(p: int, alpha: int, q: int, beta: int) -> Fraction:
    """Exact finite formula for E[min(T_{p^alpha}, T_{q^beta})]."""
    d = p + q - 1
    r = (p - 1) * (q - 1)
    answer = Fraction(p * q, d)
    for i in range(1, alpha):
        answer += Fraction(r * q**i, d ** (i + 1))
    for j in range(1, beta):
        answer += Fraction(r * p**j, d ** (j + 1))
    for i in range(1, alpha):
        for j in range(1, beta):
            for k in range(0, min(i, j) + 1):
                numerator = (
                    math.comb(i, k)
                    * math.comb(j, k)
                    * r ** (k + 1)
                    * p ** (j - k)
                    * q ** (i - k)
                )
                answer += Fraction(numerator, d ** (i + j + 1))
    return answer


def two_prime_closed_formula(p: int, alpha: int, q: int, beta: int) -> Fraction:
    return (
        Fraction(alpha * (p - 1) + 1)
        + Fraction(beta * (q - 1) + 1)
        - two_prime_minimum_formula(p, alpha, q, beta)
    )


def two_prime_congruence_check(
    prime_count: int = 12, exponent_limit: int = 5
) -> tuple[bool, int, list[dict[str, object]]]:
    primes = list(sp.primerange(2, 1000))[:prime_count]
    failures: list[dict[str, object]] = []
    cases = 0
    for p in primes:
        for q in primes:
            if p == q:
                continue
            for alpha in range(1, exponent_limit + 1):
                for beta in range(1, exponent_limit + 1):
                    cases += 1
                    observed = expected_closed_from_factorization([(p, alpha), (q, beta)])
                    predicted = two_prime_closed_formula(p, alpha, q, beta)
                    d = p + q - 1
                    m = alpha + beta - 1
                    c = math.comb(alpha + beta - 2, alpha - 1)
                    cleared = predicted * d**m
                    congruence = (cleared.numerator + c * p**beta * q**alpha) % d
                    if observed != predicted or cleared.denominator != 1 or congruence != 0:
                        failures.append({
                            "p": p,
                            "q": q,
                            "alpha": alpha,
                            "beta": beta,
                            "observed": str(observed),
                            "predicted": str(predicted),
                            "cleared": str(cleared),
                            "congruence_residue": congruence,
                        })
                        return False, cases, failures
    return True, cases, failures


def smaller_square_closed_formula(p: int, q: int, beta: int) -> Fraction:
    d = p + q - 1
    bracket = d * (beta * (p - 1) + 2 * p) - beta * p * (p - 1)
    return Fraction(beta * (q - 1) + 1) + Fraction(
        p ** (beta - 1) * (p - 1) * bracket,
        d ** (beta + 1),
    )


def smaller_square_check(
    prime_count: int = 80, beta_limit: int = 12
) -> tuple[bool, int, list[dict[str, object]]]:
    primes = list(sp.primerange(2, 1000))[:prime_count]
    failures: list[dict[str, object]] = []
    cases = 0
    for i, p in enumerate(primes):
        for q in primes[i + 1:]:
            for beta in range(1, beta_limit + 1):
                cases += 1
                observed = two_prime_closed_formula(p, 2, q, beta)
                predicted = smaller_square_closed_formula(p, q, beta)
                if observed != predicted or predicted.denominator == 1:
                    failures.append({
                        "p": p,
                        "q": q,
                        "beta": beta,
                        "observed": str(observed),
                        "predicted": str(predicted),
                    })
                    return False, cases, failures
    return True, cases, failures


def _integrality_search_python(limit: int) -> dict[str, object]:
    # Linear sieve for compact exact recurrence; stores numerator and denominator separately.
    spf = [0] * (limit + 1)
    phi = [0] * (limit + 1)
    phi[1] = 1
    primes: list[int] = []
    for i in range(2, limit + 1):
        if spf[i] == 0:
            spf[i] = i
            phi[i] = i - 1
            primes.append(i)
        for p in primes:
            v = i * p
            if v > limit:
                break
            spf[v] = p
            if i % p == 0:
                phi[v] = phi[i] * p
                break
            phi[v] = phi[i] * (p - 1)

    def divisors_and_factorization(n: int) -> tuple[list[int], list[tuple[int, int]]]:
        x = n
        fac: list[tuple[int, int]] = []
        while x > 1:
            p = spf[x]
            a = 0
            while x % p == 0:
                x //= p
                a += 1
            fac.append((p, a))
        ds = [1]
        for p, a in fac:
            old = list(ds)
            power = 1
            for _ in range(a):
                power *= p
                ds.extend(d * power for d in old)
        return ds, fac

    nums = [0] * (limit + 1)
    dens = [1] * (limit + 1)
    non_prime_power: list[dict[str, object]] = []
    integer_count = 0
    prime_power_count = 0
    for n in range(2, limit + 1):
        ds, fac = divisors_and_factorization(n)
        if len(fac) == 1:
            prime_power_count += 1
        total = Fraction(n)
        for d in ds:
            if 1 < d < n:
                total += phi[d] * Fraction(nums[d], dens[d])
        total /= n - phi[n]
        nums[n], dens[n] = total.numerator, total.denominator
        if dens[n] == 1:
            integer_count += 1
            if len(fac) != 1:
                non_prime_power.append({"n": n, "value": nums[n], "factorization": fac})
                break
    return {
        "engine": "Python fractions.Fraction",
        "exact_arithmetic": True,
        "limit": limit,
        "integer_count": integer_count,
        "prime_power_count": prime_power_count,
        "integer_count_equals_prime_power_count": integer_count == prime_power_count,
        "non_prime_power_integer_values": non_prime_power,
        "examples": {
            str(n): f"{nums[n]}/{dens[n]}" for n in (6, 12, 36, 72, 360) if n <= limit
        },
    }


def integrality_search(limit: int) -> dict[str, object]:
    """Run the exact integrality scan with deterministic scientific metadata."""
    if limit <= 50_000:
        return _integrality_search_python(limit)

    source = ROOT / "verification" / "integrality_scan.cpp"
    stable_compile_command = [
        "g++", "-O3", "-std=c++17", "verification/integrality_scan.cpp",
        "-lgmpxx", "-lgmp", "-o", "${TMPDIR}/integrality_scan",
    ]
    try:
        with tempfile.TemporaryDirectory(prefix="multiplicative_walk_scan_") as tmp:
            binary = Path(tmp) / "integrality_scan"
            compile_cmd = [
                "g++", "-O3", "-std=c++17", str(source),
                "-lgmpxx", "-lgmp", "-o", str(binary),
            ]
            subprocess.run(
                compile_cmd,
                check=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            completed = subprocess.run(
                [str(binary), str(limit)],
                check=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
        result = json.loads(completed.stdout)
        # The C++ engine reports wall-clock time for operator feedback.  It is
        # telemetry, not a scientific value, so remove it from the certificate.
        result.pop("elapsed_seconds", None)
        result["compile_command"] = stable_compile_command
        result["working_directory"] = "repository-root"
        return result
    except (OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        raise RuntimeError(
            "The large exact scan requires g++ and GMP development libraries; "
            "the pure-Python engine is intentionally limited to 50,000."
        ) from exc


def recurrence_order(n: int) -> int:
    fac = factor_integer(n)
    omega = len(fac)
    big_omega = sum(a for _, a in fac)
    return (1 << omega) - 1 + (1 << (omega - 1)) * (big_omega - omega)


def write_example_data() -> None:
    jordan_path = ROOT / "data" / "raw" / "jordan_examples.csv"
    with jordan_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["n", "support", "eigenvalue", "block_sizes", "algebraic_multiplicity", "largest_block"])
        for n in (12, 36, 72, 360):
            for row in support_rows(n):
                blocks = row["blocks"]
                w.writerow([
                    n,
                    "{" + ",".join(map(str, row["support"])) + "}",
                    row["lambda"],
                    ";".join(map(str, blocks)),
                    sum(blocks),
                    max(blocks),
                ])

    absorption_path = ROOT / "data" / "raw" / "absorption_examples.csv"
    with absorption_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["n", "factorization", "expectation", "survival_t5", "minimal_recurrence_order", "largest_prime"])
        for n in (6, 12, 36, 72, 360):
            fac = factor_integer(n)
            w.writerow([
                n,
                " * ".join(f"{p}^{a}" for p, a in fac),
                str(expected_closed(n)),
                str(survival_closed(n, 5)),
                recurrence_order(n),
                max(p for p, _ in fac),
            ])

    two_prime_path = ROOT / "data" / "raw" / "two_prime_integrality_examples.csv"
    with two_prime_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "p", "q", "alpha", "beta", "D", "C_alpha_beta",
            "expectation", "D_power_times_expectation",
            "congruence_residue", "separation_condition",
        ])
        examples = [
            (2, 3, 2, 2),
            (2, 7, 2, 5),
            (3, 5, 2, 3),
            (5, 11, 2, 4),
            (3, 13, 3, 2),
            (5, 29, 3, 3),
        ]
        for p0, q0, alpha0, beta0 in examples:
            d = p0 + q0 - 1
            m = alpha0 + beta0 - 1
            c = math.comb(alpha0 + beta0 - 2, alpha0 - 1)
            value = two_prime_closed_formula(p0, alpha0, q0, beta0)
            cleared = value * d**m
            w.writerow([
                p0, q0, alpha0, beta0, d, c, str(value), str(cleared),
                (cleared.numerator + c * p0**beta0 * q0**alpha0) % d,
                d > c * p0**beta0,
            ])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jordan-limit", type=int, default=120)
    parser.add_argument("--distribution-limit", type=int, default=30)
    parser.add_argument("--time-limit", type=int, default=8)
    parser.add_argument("--expectation-limit", type=int, default=500)
    parser.add_argument("--integrality-limit", type=int, default=1_000_000)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "certificates" / "second_campaign_python_crosscheck.json",
    )
    parser.add_argument("--telemetry-out", type=Path)
    parser.add_argument("--no-write-example-data", action="store_true")
    args = parser.parse_args()

    started = time.perf_counter()
    jordan_ok, jordan_failures = jordan_check(args.jordan_limit)
    distribution_ok, distribution_failures = distribution_check(args.distribution_limit, args.time_limit)
    expectation_ok, expectation_failures = expectation_check(args.expectation_limit)
    pmf_ok, pmf_failures = prime_power_pmf_check()
    semiprime_ok, semiprime_cases, semiprime_failures = semiprime_formula_check()
    two_prime_ok, two_prime_cases, two_prime_failures = two_prime_congruence_check()
    smaller_square_ok, smaller_square_cases, smaller_square_failures = smaller_square_check()
    integrality = integrality_search(args.integrality_limit)
    if not args.no_write_example_data:
        write_example_data()

    result = {
        "certificate_policy": (
            "Scientific values only; telemetry, wall-clock time, runtime versions "
            "and machine-absolute paths are excluded."
        ),
        "distribution": {
            "failures": distribution_failures,
            "n_limit": args.distribution_limit,
            "ok": distribution_ok,
            "time_limit": args.time_limit,
        },
        "exact_arithmetic": True,
        "expectation": {
            "failures": expectation_failures,
            "limit": args.expectation_limit,
            "ok": expectation_ok,
        },
        "integrality": integrality,
        "jordan": {
            "failures": jordan_failures,
            "limit": args.jordan_limit,
            "ok": jordan_ok,
        },
        "prime_power_negative_binomial": {"failures": pmf_failures, "ok": pmf_ok},
        "semiprime_formula": {
            "cases": semiprime_cases,
            "failures": semiprime_failures,
            "ok": semiprime_ok,
        },
        "smaller_square_formula_and_nonintegrality": {
            "cases": smaller_square_cases,
            "failures": smaller_square_failures,
            "ok": smaller_square_ok,
        },
        "two_prime_formula_and_congruence": {
            "cases": two_prime_cases,
            "failures": two_prime_failures,
            "ok": two_prime_ok,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    if args.telemetry_out:
        telemetry = {
            "elapsed_seconds": round(time.perf_counter() - started, 6),
            "python": platform.python_version(),
            "sympy": sp.__version__,
        }
        args.telemetry_out.parent.mkdir(parents=True, exist_ok=True)
        args.telemetry_out.write_text(
            json.dumps(telemetry, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    return 0 if (
        jordan_ok and distribution_ok and expectation_ok and pmf_ok
        and semiprime_ok and two_prime_ok and smaller_square_ok
        and integrality["integer_count_equals_prime_power_count"]
        and not integrality["non_prime_power_integer_values"]
    ) else 1


if __name__ == "__main__":
    raise SystemExit(main())
