# Sweep #28390 — Period functions of quasilinear equations involving the p-Laplace operator (`arXiv:2612.08582`, Cycle #3264)

- **Date:** 2026-12-10
- **Paper:** *Period functions of quasilinear equations involving the p-Laplace operator*, `arXiv:2612.08582` (`Dynamical Systems (math.DS)`)
- **Contribution:** [#25519 — `contributions/2026-12-10_plaplace_period_monotone/NOTE.md`](../contributions/2026-12-10_plaplace_period_monotone/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28295` | **Verifier SHA-256:** `ac1a81a3a1a5568d12901037995f8bea681f5fc0c3c0941066d355f1e10aa59c`
- **Verification:** **CLEAN PASS** — `python -W error verify_plaplace_period_monotone.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PlaplacePeriodMonotone.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q p-Laplace period-function suites confirming rationalized center/orbit Hamiltonians, involution projection self-adjoint pairing 12, and exponent ordering
- Formalized 20 Init-only Lean 4.36.0 theorems including pairing_self_adjoint_two_point, involution_projection_antisym, and exponent_pq_ordering (ALL_ZERO_BAD)
