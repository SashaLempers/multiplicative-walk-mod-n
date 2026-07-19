# Reproducibility

## Environment

- Python 3.13
- SymPy 1.14.0
- a C++17 compiler
- GMP development libraries (`gmpxx`, `gmp`)

Install the pinned Python dependency:

```bash
python3 -m pip install -r requirements.txt
```

## Fast independent check

```bash
python3 verification/python_crosscheck.py
```

## Full corrective Python/C++ certificate

```bash
python3 verification/jordan_absorption_crosscheck.py \
  --output certificates/second_campaign_python_crosscheck.json \
  --telemetry-out runtime_logs/jordan_absorption_telemetry.json
```

`--telemetry-out` is optional. The scientific output deliberately excludes elapsed time, absolute paths and runtime versions.

## Determinism

```bash
python3 tests/test_deterministic_certificate.py
```

The determinism test runs the generator twice with different temporary directories and compares SHA-256 digests.

## Integrity and source gap

```bash
python3 scripts/verify_manifest.py
python3 tests/test_source_gap.py
```

The missing files are not generated or approximated:

- `theory/jordan_form.tex`
- `theory/absorption_distribution.tex`

## Wolfram

The `wolfram/` scripts are retained for provenance. They require a compatible Wolfram installation and are outside the default corrective CI. A future attestation must state the exact engine version, command, logs and output hashes.
