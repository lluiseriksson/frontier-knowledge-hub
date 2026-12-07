# Sweep #16703 — Finite Dushnik-Miller Dimension from Incomparable Height & Principal Width (`arXiv:2612.07407`, Cycle #1366)

- **Date:** 2026-12-07
- **Paper:** *Finite-Dimensional Posets*, `arXiv:2612.07407` (`math.CO`)
- **Contribution:** [#15626 — `contributions/2026-12-07_finite_dimensional_posets/NOTE.md`](../contributions/2026-12-07_finite_dimensional_posets/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16733` | **Lemma ID:** `LEM-2026-12-07-333316725`
- **Verification:** **CLEAN PASS** — 239/239 exact poset height_parallel, principal-segment width & DM-dimension checks pass (SHA-256 `d801701f8125642f3635ed0085eca973286290035aad4f5abeaf3a0c7cb2cf12`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Main Theorem 7 invariant bound dim(X) <= m * binom(m,2) * (k + 2) (m >= 2) and dim(X) <= 2 (m = 1) via exact Dushnik-Miller realizer search on chains, weak orders, diamond B_2, C_3+C_2, and crowns S_3, S_4.
- Verified incomparability transitivity equivalence whenever height_parallel(X) = 1.
- Verified parametric monotonicity of the Lemma 5 and Theorem 7 dimension bounds plus 20 zero-axiom constructive Lean 4.36.0 theorems.
