# Sweep #18730 — Codimension-1 Affine Log-Radius Manifold, Matched-Dose Geometry & 138-Boundary Causal Audit (`arXiv:2612.09733`, Cycle #1613)

- **Date:** 2026-12-08
- **Paper:** *The Direction--Radius Law*, `arXiv:2612.09733` (`Mechanistic Interpretability & Activation Manifold Geometry (cs.LG, cs.CL)`)
- **Contribution:** [#17463 — `contributions/2026-12-08_transformer_direction_radius_law/NOTE.md`](../contributions/2026-12-08_transformer_direction_radius_law/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18760` | **Lemma ID:** `LEM-2026-12-08-333316972`
- **Verification:** **CLEAN PASS** — python -W error verify_transformer_direction_radius_law.py -> CHECKS=20/20, OVERALL: ALL PASS; lean -DwarningAsError=true TransformerDirectionRadiusLaw.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `f6f34e26dab56e019d8a539c3c49c6704cb2fba54159002833de501c81844ced`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q^3 polar coordinate centering h - mu = r * u_hat verification and exact matched-dose Pythagorean comparison ||z_tan||^2 = r^2 + d^2 < (r + d)^2
Exact boundary audit summing 12+30+12+24+28+32 = 138 residual block outputs across 6 decoder-only LLMs (124M..7B)
Causal replacement verification: Predict beats Constant-Radius Sphere at 138/138 boundaries, Skip at 137/138, Permutation at 132/138, with >92.7% variance explained and 3.3% vs 8.8% displacement
