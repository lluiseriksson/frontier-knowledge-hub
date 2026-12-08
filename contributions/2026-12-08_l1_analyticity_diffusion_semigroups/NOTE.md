# L^1-Analyticity of Divergence-Form Diffusion Semigroups: Four Examples (`arXiv:2612.11616`)

- **Cycle:** `#1765` | **Contrib:** `#17936` | **Sweep:** `#19327`
- **Opportunity ID:** `OPP-2026-12-08-19357`
- **Domain:** `Partial Differential Equations & Operator Semigroups (math.AP, math.FA)`
- **Python Verifier (`-W error`):** [`verify_l1_analyticity_diffusion_semigroups.py`](./verify_l1_analyticity_diffusion_semigroups.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=9e4130963712b5078781b11f5cc29c5e652366e51f3f08a8d485d1d5f74c08b8`
- **Lean 4.36.0 Module:** [`lean/L1AnalyticityDiffusionSemigroups.lean`](./lean/L1AnalyticityDiffusionSemigroups.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Separates L^1-analyticity from failure for unbounded divergence-form diffusions using Euler quasimodes on x^{-1+is} P(log x) and anisotropic singular weights a(x,y) >= 1.

- Verified symbolic Euler quasimode eigenvalues s^2 + i*s, support window 1 < 9/8 < 5/4 < 3/2, Stein optimal sector cos^2 = 4(p-1)/p^2, and explicit anisotropic weight
- Formalized 20 Init-only Lean 4.36.0 theorems covering Stein sector identity p^2 - 4(p-1) = (p-2)^2, scaling exponents, and sector nonnegativity (ALL_ZERO_BAD)
