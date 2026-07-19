# Multiplicative Walk Modulo n

[![verification](https://github.com/SashaLempers/multiplicative-walk-mod-n/actions/workflows/verify.yml/badge.svg)](https://github.com/SashaLempers/multiplicative-walk-mod-n/actions/workflows/verify.yml)

Exact computations and source material for the random walk obtained by repeatedly multiplying by uniformly sampled residues modulo `n`.

> **Corrective source-gap release.** The historical 22-page PDF uses two exact LaTeX source files that are absent from every inspected archive: `theory/jordan_form.tex` and `theory/absorption_distribution.tex`. They have not been reconstructed from the PDF. Consequently, this repository is auditable and its finite checks can be rerun, but the historical manuscript is **not rebuildable from zero** from this source tree.

## Scientific scope

The repository studies

\[
K_n(b,c)=\#\{a\pmod n:ab\equiv c\pmod n\},
\]

whose normalization by `n` is the transition matrix of the multiplicative walk. The supplied sources and exact checks cover Smith invariants, spectral/Jordan calculations, absorption distributions, expectations, two-prime formulas, and searches for counterexamples to naive scalar Frobenius criteria.

## Mandatory non-claims

- No exact, natural, efficient generator of all prime numbers is claimed.
- No absence of prior literature is claimed for the Smith, degenerate Jordan, or full absorption-distribution results.
- Finite scans do not prove an unrestricted statement unless a separate proof is supplied.
- The historical PDF is an immutable release asset, not a source artifact.
- Wolfram scripts are supplied, but the corrective CI does not claim to execute Wolfram Engine.

## Start here

1. [`docs/STATUS.md`](docs/STATUS.md)
2. [`SOURCE_GAP.md`](SOURCE_GAP.md)
3. [`docs/NONCLAIMS.md`](docs/NONCLAIMS.md)
4. [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md)
5. [`results/strongest_result.md`](results/strongest_result.md)
6. [`literature/literature_map.md`](literature/literature_map.md)

## Verification

```bash
python3 -m pip install -r requirements.txt
python3 scripts/verify_manifest.py
python3 scripts/verify_claims.py
python3 tests/test_source_gap.py
python3 verification/python_crosscheck.py
python3 verification/jordan_absorption_crosscheck.py
python3 tests/test_deterministic_certificate.py
python3 scripts/verify_manifest.py
```

The scientific JSON certificates exclude wall-clock time, absolute paths, temporary paths, and runtime version strings. Optional telemetry is written separately and is not covered by the scientific manifest.

## Historical manuscript

The historical PDF and selected renderings are published with release `v0.1.0-source-audit`. The branch contains only a pointer under `historical_render/`.

## License and citation

Code and repository material are released under the MIT License. Cite the exact tag and use [`CITATION.cff`](CITATION.cff).
