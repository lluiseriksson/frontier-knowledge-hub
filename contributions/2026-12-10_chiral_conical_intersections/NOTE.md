# Density of zero-energy conical intersections in chiral random-matrix fields (`arXiv:2612.09462`)

- **Cycle:** `#2944` | **Contrib:** `#24089` | **Sweep:** `#26735`
- **Opportunity ID:** `OPP-2026-12-10-26640`
- **Domain:** `Mathematical Physics & Random Matrix Theory (math-ph)`
- **Python Verifier (`-W error`):** [`verify_chiral_conical.py`](./verify_chiral_conical.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ee0232029c93d4143a5e58b398029ea14cb57fd2877c12891a7e73ac723e6458`
- **Lean 4.36.0 Module:** [`ChiralConicalIntersections.lean`](./ChiralConicalIntersections.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies AIII chiral anticommutation {C, H(p)} = 0 eq:chiral_symmetry, Hermitian kernel phase gauge covariance eq:kernel_gauge_transformation, and zero-energy determinant degeneracy eq:zero_condition.

- Verified 3 exact-Q/Gaussian-integer suites covering 4x4 AIII anticommutation, Hermitian/U(1) kernel covariance, and chiral +/-lambda spectral pairing
- Formalized 20 Init-only Lean 4.36.0 theorems including chiral_anticomm_zero, phase_covariant_inner_prod, and det_zero_iff_col_proportional_2x2 (ALL_ZERO_BAD)
