# Sweep #30408 — Nonvarying and varying strata of Abelian differentials (`arXiv:2612.17279`, Cycle #3502)

- **Date:** 2026-12-11
- **Paper:** *Nonvarying and varying strata of Abelian differentials*, `arXiv:2612.17279` (`Algebraic Geometry (math.AG); Geometric Topology (math.GT)`)
- **Contribution:** [#27257 — `contributions/2026-12-11_varying_strata_abelian_differentials/NOTE.md`](../contributions/2026-12-11_varying_strata_abelian_differentials/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30313` | **Verifier SHA-256:** `b452fb2041f2e8131634526fbc0915e0de950c9ec8623a442ef4d9e83ddc7f87`
- **Verification:** **CLEAN PASS** — `python -W error verify_varying_strata_abelian_differentials.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VaryingStrataAbelianDifferentials.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q algebraic-geometry suites confirming Gauss-Bonnet zero orders, hook character polynomials (eq:hook-character) & palindromic w_r, and 3-variations bound
- Formalized 20 Init-only Lean 4.36.0 theorems including minimal_hyp_stratum_zero_sum, cmsz_asymptotic_below_half, and hook_degree_total (ALL_ZERO_BAD)
