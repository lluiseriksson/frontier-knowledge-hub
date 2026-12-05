# Sweep #6069 — Waring Realization & Fiber Excess Dimensions of A_n/D_n PNNs (`arXiv:2612.06174`, Cycle #439)

- **Date:** 2026-12-05
- **Paper:** *Exact Realization and Fiber Geometry of Polynomial Neural Networks for A_n and D_n Singularities*, `arXiv:2612.06174` (`math.AG`)
- **Contribution:** [#5893 — `contributions/2026-12-05_an_dn_pnn_fibers/NOTE.md`](../contributions/2026-12-05_an_dn_pnn_fibers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6094` | **Lemma ID:** `LEM-2026-12-05-333315799`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `83ff9dc6152c253c3ee27b499722dc625b1bf5ff2b7605440697982f1365863e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed exact root-of-unity Waring realizations and computed full Jacobian Gaussian ranks over F_p for A_n (n=2..8), verifying N_theta = f_n, rank(dPhi) = 6n+6, and delta_W = 2n-2.
Reproduced Table tab:Dn-cert over exact prime fields F_541 (n=8, rho=7), F_211 (n=9, rho=49), and F_337 (n=10, rho=40), confirming N_theta = D_n^h, rank = 12n-30, and delta_W = 4n-18.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving quadratic/cubic polarizations, A_n/D_n width & rank-nullity chains, central exponent filters (n>=8), and Milnor recovery formulas.
