# Sweep #18184 — Stochastic Digraph Stein MFL Stability (`arXiv:2612.08490`, Cycle #1512)

- **Date:** 2026-12-08
- **Paper:** *Mean-Field Limit and Long Time Stability of Stochastic Stein Interacting Particle Systems*, `arXiv:2612.08490` (`Interacting Particle Systems / Mean-Field Digraphs (math.PR, math.AP)`)
- **Contribution:** [#17012 — `contributions/2026-12-08_digraph_stein_mfl_stability/NOTE.md`](../contributions/2026-12-08_digraph_stein_mfl_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18214` | **Lemma ID:** `LEM-2026-12-08-333316871`
- **Verification:** **CLEAN PASS** — python -W error verify_digraph_stein_mfl_stability.py -> CHECKS=2245/2245, OVERALL: ALL PASS; lean -DwarningAsError=true DigraphSteinMflStability.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `ed907d5c5e5e11b06081029fafb84edd5977d189d42eb57a91d31875f0bd039e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Macroscopic relative entropy decay rate alpha = 2*lambda_{LSI}*(sigma^2/2 - kappa*||K||_inf*C_{eta,2}) > 0 across threshold kappa*||K||_inf*C_{eta,2} < sigma^2/2
Backward Kolmogorov weighted bounded Lipschitz BL_V* contractivity exponent lambda = lambda_B - C_D*C_B*kappa*||eta||*M_* > 0
Digraph fiber L^2(Q) operator control C_{eta,2} <= C_A from row-square bounds, variance Cauchy-Schwarz defect, and BL_V* graph-modulus monotonicity
