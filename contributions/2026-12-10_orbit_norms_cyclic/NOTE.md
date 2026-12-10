# Orbit Norms and Cyclic Cohomology: From Circulant Determinants to Reciprocity (`arXiv:2612.09078`)

- **Cycle:** `#3085` | **Contrib:** `#24975` | **Sweep:** `#27766`
- **Opportunity ID:** `OPP-2026-12-10-27671`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_orbit_norms_cyclic.py`](./verify_orbit_norms_cyclic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0b44ecc193497fe658faad8d9e6010fe8f2e034b894eb9fa72a7514e355711f3`
- **Lean 4.36.0 Module:** [`OrbitNormsCyclic.lean`](./OrbitNormsCyclic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies circulant determinant Fourier product formula for 3x3 and 4x4 matrices eq:fourier-eig, cyclic G-set orbit divisibility thm:orbit-decomp, and odd Legendre class-number sum eq:L1-odd.

- Verified 3 exact-Q cyclotomic-algebra suites confirming det(C_f) = prod f(zeta^k) at n=3,4, Z/12Z orbit length partition [3,3,6], and Q(sqrt(-7)) character sum -7
- Formalized 20 Init-only Lean 4.36.0 theorems including circulant_three_det_identity, norm_quadratic_form_three_nonneg, and orbit_divides_group_order (ALL_ZERO_BAD)
