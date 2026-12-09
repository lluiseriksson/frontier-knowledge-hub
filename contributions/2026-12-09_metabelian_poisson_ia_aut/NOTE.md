# IA Automorphisms of Free Metabelian Poisson Algebras (`arXiv:2612.10775`)

- **Cycle:** `#2429` | **Contrib:** `#20555` | **Sweep:** `#22661`
- **Opportunity ID:** `OPP-2026-12-09-22251`
- **Domain:** `Free Metabelian Poisson Algebras & IA Automorphisms (math.RA)`
- **Python Verifier (`-W error`):** [`verify_metabelian_poisson_ia_aut.py`](./verify_metabelian_poisson_ia_aut.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e7e5afa0a27ad1f0b95370938d333322e182d2a67eb90677a761106112dee84e`
- **Lean 4.36.0 Module:** [`lean/MetabelianPoissonIaAut.lean`](./lean/MetabelianPoissonIaAut.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies metabelian derived-ideal product vanishing [a,b][c,d] = 0, abelian IA-automorphism shift homomorphism laws, and skew bilinear Poisson bracket identities.

- Verified 3 exact-Q metabelian derived product annihilation, IA automorphism group composition/multiplicativity, and planar Poisson bracket bilinearity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including meta_derived_product_zero, ia_shift_mul_both, and poisson2_skew (ALL_ZERO_BAD)
