# Status

Release: `v0.1.0-source-audit`  
Date: 2026-07-19

## Reproduced in the corrective builder

- independent Python/SymPy matrix checks: PASS;
- exact Jordan/absorption certificate: PASS;
- C++17/GMP integrality scan through 1,000,000: PASS;
- full scientific certificate generation in two distinct temporary workspaces: byte-identical;
- 22-claim registry and evidence anchors: PASS;
- source-gap and sealed-manifest policies: PASS.

## Explicit limitations

- two exact TeX inclusions are missing, so the historical manuscript is not rebuildable from zero;
- Wolfram scripts are supplied but were not executed by the local corrective builder;
- novelty of several formulas is not verified;
- a finite integrality scan is not an unrestricted proof.
