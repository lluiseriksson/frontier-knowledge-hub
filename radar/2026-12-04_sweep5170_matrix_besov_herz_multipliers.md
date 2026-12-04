# Sweep #5170 — Matrix-Weighted Besov Herz Multipliers (`arXiv:2612.04924`, Cycle #359)

- **Date:** 2026-12-04
- **Paper:** *Sharp Herz conditions and optimal weight dependence for Fourier multipliers on matrix-weighted Besov spaces*, `arXiv:2612.04924` (`math.FA`)
- **Contribution:** [#5024 — `contributions/2026-12-04_matrix_besov_herz_multipliers/NOTE.md`](../contributions/2026-12-04_matrix_besov_herz_multipliers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5195` | **Lemma ID:** `LEM-2026-12-04-333315719`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float variational/threshold/Vandermonde/Cantor verifier (SHA-256 `3261c746282d7292b14ffd47470f1dd80c94340cb19fa3429b7a703c57b3e2f3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified variational optimality equivalence eq:annular-variational == eq:S across 504 rational parameter & Holder-duality tests.
- Verified strict reverse-Holder improvement 17/30 < 3/5 (n=1, p=u=2, delta=4/5, td=1/5, rho1=6/5, rho2=2), rho=1 reductions, critical-decay equivalences, and Park W=I_N limit across 90 tests.
- Verified quantitative [W]_{A_p}^{1/p} vs [W]_{A_p}^{2/p} exponents, intermediate 2/p-beta range, 3x3 Vandermonde det=27/500 != 0 (N>=3), and 2x2 Cantor weight F(x)F(y)^-1.
