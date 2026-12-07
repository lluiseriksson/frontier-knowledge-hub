# Sweep #16716 — Complete-Graph Loop Percolation: 5 Killing Regimes & Symanzik Determinants (`arXiv:2612.07847`, Cycle #1379)

- **Date:** 2026-12-07
- **Paper:** *Loop percolation on the complete graph: 5 killing regimes*, `arXiv:2612.07847` (`math.PR/math.CO`)
- **Contribution:** [#15639 — `contributions/2026-12-07_loop_percolation_complete_graph/NOTE.md`](../contributions/2026-12-07_loop_percolation_complete_graph/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16746` | **Lemma ID:** `LEM-2026-12-07-333316738`
- **Verification:** **CLEAN PASS** — 146/146 exact Fraction Symanzik det(I-P_kappa), Bell-Gamma & 5-regime checks pass (SHA-256 `a0d90a2923d0a51ba689bbcda35c5abd1390230fc1f88163bfaeaf9ffd35614d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact Symanzik cycle-pack expansion equals Gaussian det(I-P_kappa) = kappa*(n+kappa)^(n-1)/(n-1+kappa)^n identically over K_3..K_6.
- Verified Poisson-Dirichlet / Gamma(alpha, beta) Bell moment-cumulant identity up to order m=7 across rational (alpha, beta) pairs.
- Verified exponent conservation across all 5 killing regimes gamma in (0,1/2), 1/2, (1/2,1), 1, (1,infty) plus 20 zero-axiom constructive Lean 4.36.0 theorems.
