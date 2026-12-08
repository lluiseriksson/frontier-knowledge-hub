# Decomposability of Clarke's Subdifferential of Integral Functionals on Lebesgue Spaces (`arXiv:2612.11621`)

- **Cycle:** `#1761` | **Contrib:** `#17932` | **Sweep:** `#19323`
- **Opportunity ID:** `OPP-2026-12-08-19353`
- **Domain:** `Variational Analysis & Functional Spaces (math.FA, math.OC)`
- **Python Verifier (`-W error`):** [`verify_clarke_subdifferential_lebesgue_decomposable.py`](./verify_clarke_subdifferential_lebesgue_decomposable.py) — `CHECKS=15`, `OVERALL: ALL PASS`, `CERT_SHA256=6732114354cf9b2b6c2b1b4ffb467efdbcdcf6a8f40884773e151d978614f315`
- **Lean 4.36.0 Module:** [`lean/ClarkeSubdifferentialLebesgueDecomposable.lean`](./lean/ClarkeSubdifferentialLebesgueDecomposable.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes exact pointwise decomposability of Clarke-Rockafellar subdifferentials on L^p x L^r and L^infty x L^1 using Giner's relative openness truncation and normal cone selections.

- Verified exact rational Giner truncation identity min(rk, r0) = rk - (rk - r0)_+ and L^1 convergence identity ||rk - r0||_1 = (ck - c0) + 2 ||(r0 - rk)_+||_1
- Checked Holder conjugate exponent duality 1/p + 1/p' = 1 and orthogonal nonexpansive indicator projections P_B + P_{T\B} = Id
- Formalized 20 Init-only Lean 4.36.0 theorems for positive-part bounds, Giner's |a| = a + 2(-a)_+ identity, min rearrangement, and projection norms (ALL_ZERO_BAD)
