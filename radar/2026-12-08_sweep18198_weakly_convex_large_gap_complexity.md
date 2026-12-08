# Sweep #18198 — Large Initial Gaps in Weakly Convex Optimization (`arXiv:2612.06342`, Cycle #1526)

- **Date:** 2026-12-08
- **Paper:** *Large Initial Gaps in Weakly Convex Optimization*, `arXiv:2612.06342` (`Optimization / Nonconvex Oracle & Query Complexity (math.OC)`)
- **Contribution:** [#17026 — `contributions/2026-12-08_weakly_convex_large_gap_complexity/NOTE.md`](../contributions/2026-12-08_weakly_convex_large_gap_complexity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18228` | **Lemma ID:** `LEM-2026-12-08-333316885`
- **Verification:** **CLEAN PASS** — python -W error verify_weakly_convex_large_gap_complexity.py -> CHECKS=75/75, OVERALL: ALL PASS; lean -DwarningAsError=true WeaklyConvexLargeGapComplexity.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `cb79a2f17d1b0497c29fb8285595a0e608df8a6aee843ab70306326bd74689f8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational verification of C^1 junction b = gamma^2/(2*kappa) = 5/32, 4/5-weak convexity, < 7/8-Lipschitz, and initial gap K-1+R0+h0
Exact orthogonal nested jump Cauchy-Schwarz proof: <w, u_i> = 1, ||w||^2 = 1 + sum (r_i - r_{i+1})/(r_i + r_{i+1}), and ||sum lambda_i u_i||^2 * S >= tau^2
Exact two-trisection boundary box margin (G + omega)*delta = alpha*s/6 and Moreau stopping criterion ||grad Phi(x)|| <= 2*omega + 2*rho*diam(B)
