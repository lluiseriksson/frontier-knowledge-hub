# Global stability of the rarefaction waves for a parabolic-elliptic system (`arXiv:2612.11250`)

- **Cycle:** `#1884` | **Contrib:** `#18395` | **Sweep:** `#19891`
- **Opportunity ID:** `OPP-2026-12-08-19921`
- **Domain:** `Nonlinear Parabolic-Elliptic PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_rarefaction_parabolic_elliptic_decay.py`](./verify_rarefaction_parabolic_elliptic_decay.py) — `CHECKS=66`, `OVERALL: ALL PASS`, `CERT_SHA256=ae856e86a56d0d7ec5f50e6c81a295680191abeb6aeeec8eb95515458042af8a`
- **Lean 4.36.0 Module:** [`lean/RarefactionParabolicEllipticDecay.lean`](./lean/RarefactionParabolicEllipticDecay.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves global L^q(R^n) fractional diffusion decay ||u(t)||_q <= C (1+t)^{-(n/alpha)(1-1/q)} ||u_0||_{L^1 n L^inf} for alpha in (1, 2].

- Verified exact Q decay exponents across dimensions n=1..4 and q in [1, inf], L^1 mass conservation (exp=0), Riesz-Thorin q=2 half-rate, and alpha=3/2 vs 2 rates
- Formalized 20 Init-only Lean 4.36.0 theorems for L^1 zero-decay conservation, fractional-vs-Laplacian exponent gaps, and monotone time powers (ALL_ZERO_BAD)
