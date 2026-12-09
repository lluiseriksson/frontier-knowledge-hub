# Sweep #22661 — IA Automorphisms of Free Metabelian Poisson Algebras (`arXiv:2612.10775`, Cycle #2429)

- **Date:** 2026-12-09
- **Paper:** *IA Automorphisms of Free Metabelian Poisson Algebras*, `arXiv:2612.10775` (`Free Metabelian Poisson Algebras & IA Automorphisms (math.RA)`)
- **Contribution:** [#20555 — `contributions/2026-12-09_metabelian_poisson_ia_aut/NOTE.md`](../contributions/2026-12-09_metabelian_poisson_ia_aut/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22251` | **Verifier SHA-256:** `e7e5afa0a27ad1f0b95370938d333322e182d2a67eb90677a761106112dee84e`
- **Verification:** **CLEAN PASS** — `python -W error verify_metabelian_poisson_ia_aut.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MetabelianPoissonIaAut.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q metabelian derived product annihilation, IA automorphism group composition/multiplicativity, and planar Poisson bracket bilinearity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including meta_derived_product_zero, ia_shift_mul_both, and poisson2_skew (ALL_ZERO_BAD)
