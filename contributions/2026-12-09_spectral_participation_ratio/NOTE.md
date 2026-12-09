# What Does a Model Learn from a Changing World? (`arXiv:2612.10737`)

- **Cycle:** `#2451` | **Contrib:** `#20577` | **Sweep:** `#22683`
- **Opportunity ID:** `OPP-2026-12-09-22273`
- **Domain:** `Spectral Dimensionality & Participation Ratio Bounds (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_spectral_participation_ratio.py`](./verify_spectral_participation_ratio.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a97a4ae177dd3c78b79a98466c9648bb6b896ce359a5278b84e00ded9fd38c19`
- **Lean 4.36.0 Module:** [`lean/SpectralParticipationRatio.lean`](./lean/SpectralParticipationRatio.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies spectral Participation Ratio enclosure 1 <= PR <= d, isotropic/rank-1 boundary attainment, and quadratic scale invariance.

- Verified 3 exact-Q participation ratio [1, d] enclosure, scale invariance PR(c*lambda) = PR(lambda), and rank-1 defect checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pr3_upper_identity, pr3_ge_one, and pr3_isotropic (ALL_ZERO_BAD)
