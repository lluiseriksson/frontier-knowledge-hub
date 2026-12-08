# Iterative Rounding for Determinant Maximization and Real Stable Polynomials (`arXiv:2612.11506`)

- **Cycle:** `#1796` | **Contrib:** `#18307` | **Sweep:** `#19803`
- **Opportunity ID:** `OPP-2026-12-08-19833`
- **Domain:** `Combinatorial Optimization & Real Stable Polynomials (cs.DS, math.OC)`
- **Python Verifier (`-W error`):** [`verify_iterative_rounding_determinant_real_stable.py`](./verify_iterative_rounding_determinant_real_stable.py) — `CHECKS=27`, `OVERALL: ALL PASS`, `CERT_SHA256=bb4033f0f076975f385db7371be68906fed501d6d0089430442f4dd1b685dfa1`
- **Lean 4.36.0 Module:** [`lean/IterativeRoundingDeterminantRealStable.lean`](./lean/IterativeRoundingDeterminantRealStable.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves iterative rounding for constrained determinant maximization via real-stable polynomial Hessians, capped regularizers g <= 14d, and phase switching at m >= 12d.

- Verified exact Cauchy-Binet multilinear determinant identity det(sum x_i v_i v_i^T) = sum_{|S|=d} det(V_S)^2 prod x_i over Q and regularizer bounds 2 H_+ - 9 H_- <= m/6
- Formalized 20 Init-only Lean 4.36.0 theorems for capped regularizer bounds min(g1,g2) <= 14d, phase threshold 12d < 14d separation, and 2x2 squared-minor nonnegativity (ALL_ZERO_BAD)
