# Brown-Halmos characterization of Toeplitz operators on generalized tetrablock (`arXiv:2612.09935`)

- **Cycle:** `#2771` | **Contrib:** `#22791` | **Sweep:** `#25227`
- **Opportunity ID:** `OPP-2026-12-09-25132`
- **Domain:** `Operator Theory & Complex Geometry, Generalized Tetrablock Toeplitz Operators (math.FA)`
- **Python Verifier (`-W error`):** [`verify_tetrablock_brown_halmos.py`](./verify_tetrablock_brown_halmos.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f6e102f98548e0c2619b257923f0c8fad583f2f8dcd490776e53af68951fcada`
- **Lean 4.36.0 Module:** [`lean/TetrablockBrownHalmos.lean`](./lean/TetrablockBrownHalmos.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies multilinear tetrablock R-factorization ([28/25, 539/360]), 4x4 Toeplitz shift compression & normal commuting, and projection value (3/10).

- Verified 3 exact-Q suites covering multilinear R_{j(a)} polynomial factorization ([28/25, 539/360]), 4x4 Toeplitz block compression, and pi(a)=3/10
- Formalized 20 Init-only Lean 4.36.0 theorems including polyR_factors_on_embedding, toeplitzEntry_shift_inv, and toeplitzEntry_step_row (ALL_ZERO_BAD)
