# Sweep #4702 — The `(1 + 1.745928)` Bound in Goldbach via Quadratic Chen Weight (`arXiv:2612.04863`, Cycle #328)

- **Date:** 2026-12-04
- **Authors & Paper:** Jianzhao Wang, Taoyu Zhu & Xidan Song, *The (1+1.745928) Bound in Goldbach's Problem via a Quadratic Refinement of Chen's Weight*, `arXiv:2612.04863` (`math.NT`)
- **Contribution:** [#4600 — `contributions/2026-12-04_goldbach_1745928_quad_chen/NOTE.md`](../contributions/2026-12-04_goldbach_1745928_quad_chen/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4727` | **Lemma ID:** `LEM-2026-12-04-333315688`
- **Verification:** **CLEAN PASS** — pure-stdlib zero-float `Fraction` verifier `OVERALL: ALL PASS` (`9 ms`, SHA-256 `328011ebfd3c89c9c19b0910f977353905f9bf31ab943259695c73952804c4d9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Quadratic Chen Weight & Decomposition (`Lemma 5.1`, `Eq 5.5`, `T1`–`T5`):** Exhaustively verified across all `4,368` occupation tuples (`Omega <= 11`) that `W = 6 + 1_{r=0} - 2t - d - s + r(d+s-r-1) + binom(d-r, 2)` satisfies `W - E <= 7 * 1_{Omega<=2}` and equals `(6 S1 + S2 - 4 S3 - 2(S4+S5+S6) - S7 + 2 S8 + 2 S9 + S10 + S_BB)/7`; audited Table 1 outward-rounded endpoints (`5.200252857`) vs full rational endpoints (`L > 5.20025515`).
2. **Exact Certificate Bounds & Directed `b = 0.745928` (`Sections 4, 7, 8`, `T6`–`T11`):** Verified exact `Fraction` certificates `U_* - G_4 < 6.78273257 = K`, `J < 0.473563690`, `D_{1,2}/H_N >= L - KJ > 1.988199 > 1.98819`, and `D_b/H_N >= L - K*(J + log_hi(1/b)) > 2.67e-6 > 1/400000`, confirming the unrounded zero crossing inside `(0.745927704, 0.745927705)`.
3. **Lichtman Margins, Boundary Tightness & Eulerian Volumes (`Sections 3, 4, 7`, `T12`–`T20`):** Verified all coarse/below-half BV exponent limits, exact `v(rho) = 3*rho` endpoint equality at `rho = 19/96`, and Eulerian slice identities `A(m, j)` summing to `m!` across all `10` dimensions `k = 2..11`.
