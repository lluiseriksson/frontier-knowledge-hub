# Sweep #23688 — A Counterexample to a Smoothness Problem for Sums of Ridge Functions (`arXiv:2612.10456`, Cycle #2567)

- **Date:** 2026-12-09
- **Paper:** *A Counterexample to a Smoothness Problem for Sums of Ridge Functions*, `arXiv:2612.10456` (`Classical Analysis, Ridge Function Sums & Additive Derivations (math.CA)`)
- **Contribution:** [#21457 — `contributions/2026-12-09_ridge_sum_cauchy_deriv/NOTE.md`](../contributions/2026-12-09_ridge_sum_cauchy_deriv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23593` | **Verifier SHA-256:** `52575565ecdeeaed49f5f376422b9396227cab22a4757ae2dbd4da0725cc8e21`
- **Verification:** **CLEAN PASS** — `python -W error verify_ridge_sum_cauchy_deriv.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RidgeSumCauchyDeriv.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ridge PDE operator annihilation, Q-linear additive functional, and Q-derivation Leibniz identity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ridge_annihilation_exact, cauchy_map_additive, and cauchy_map_scale (ALL_ZERO_BAD)
