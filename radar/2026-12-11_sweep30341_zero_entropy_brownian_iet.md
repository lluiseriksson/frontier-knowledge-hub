# Sweep #30341 — Gaussian and Brownian limits in real-analytic dynamics of zero topological entropy (`arXiv:2612.15404`, Cycle #3435)

- **Date:** 2026-12-11
- **Paper:** *Gaussian and Brownian limits in real-analytic dynamics of zero topological entropy*, `arXiv:2612.15404` (`Dynamical Systems (math.DS)`)
- **Contribution:** [#27190 — `contributions/2026-12-11_zero_entropy_brownian_iet/NOTE.md`](../contributions/2026-12-11_zero_entropy_brownian_iet/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30246` | **Verifier SHA-256:** `6be1edec7c2fb5f816b470b13127c60a9797b4ede9d15e198420c8cc298aa1ed`
- **Verification:** **CLEAN PASS** — `python -W error verify_zero_entropy_brownian_iet.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ZeroEntropyBrownianIet.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q interval-exchange suites confirming 5x5 Rauzy period matrix word counts, 3x3 unimodularity & 2x2 char poly, and sublinear Birkhoff ratio decay
- Formalized 20 Init-only Lean 4.36.0 theorems including unimodular_3x3_det_one, char_poly_2x2_cayley_hamilton, and invariant_2x2_det_two (ALL_ZERO_BAD)
