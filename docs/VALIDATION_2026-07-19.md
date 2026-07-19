# Validation - 19 July 2026

## Executed checks

- independent Python/SymPy certificate: **PASS**, SHA-256 `0ff7f6a86bd2b014b87e3ba053af109641dc590e0ecdbaae3967a8e9f413d869`;
- exact Jordan/absorption campaign: **PASS**;
- C++17/GMP integrality scan through 1,000,000: **PASS**;
- observed integer expectations: 78,734;
- prime powers through the same bound: 78,734;
- non-prime-power integer counterexamples found: none;
- full default certificate in two distinct `TMPDIR` workspaces: byte-identical, SHA-256 `e70464928fe121484506815ffae6cf16c68b1f4d2d97419d084a699216374352`;
- reduced two-workspace determinism test: **PASS**, SHA-256 `d206c4ff745a84a2e47d78157c3d1c156a0719eef705d52b542f809e70f3e3c3`;
- 22-claim registry and evidence anchors: **PASS**;
- source-gap policy: **BLOCKING_SOURCE_GAP**, not converted into PASS.

## Not executed

Wolfram Engine was unavailable in the local corrective builder. The scripts remain supplied for an independently versioned attestation.

## Interpretation

These PASS results establish consistency of the executed exact procedures and deterministic serialization. They do not establish unrestricted conjectures, novelty, or reconstructibility of the historical manuscript.
