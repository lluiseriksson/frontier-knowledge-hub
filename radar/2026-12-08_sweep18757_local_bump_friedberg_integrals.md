# Sweep #18757 — Bump-Friedberg Conjectures 4 & 5, Open-Orbit Dimension Match & Gamma Factors (`arXiv:2612.07014`, Cycle #1640)

- **Date:** 2026-12-08
- **Paper:** *On local Bump-Friedberg integrals*, `arXiv:2612.07014` (`Automorphic Forms, Rankin-Selberg Periods & Langlands L-Functions (math.NT, math.RT)`)
- **Contribution:** [#17490 — `contributions/2026-12-08_local_bump_friedberg_integrals/NOTE.md`](../contributions/2026-12-08_local_bump_friedberg_integrals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18787` | **Lemma ID:** `LEM-2026-12-08-333316999`
- **Verification:** **CLEAN PASS** — python -W error verify_local_bump_friedberg_integrals.py -> CHECKS=74/74, OVERALL: ALL PASS; lean -DwarningAsError=true LocalBumpFriedbergIntegrals.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `5f10a94a0ceb17575d25d3ebd04708950edaa8ec885d7592e728835211ca0430`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructive algebraic proof that the open H_n = GL_m x GL_{m'} orbit on B_n\G_n x k^m satisfies dim(X_n) = dim(H_n) for all odd n = 2k+1 and even n = 2k, yielding trivial stabilizer
Exact rational audit of the shifted integral exponent (m - m' - 1)/2 (0 for odd n, -1/2 for even n), exterior-square L-factor count r(r+1)/2, and Archimedean gamma factor count m = ceil(n/2)
Exact verification of the dual convergence strip Omega_n^chi under nearly-tempered parameters max Re(lambda) < min Re(lambda) + 1/2 settling Bump-Friedberg Conjectures 4 & 5
