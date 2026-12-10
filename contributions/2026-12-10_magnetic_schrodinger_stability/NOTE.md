# Stability estimates for the magnetic Schrodinger equation with partial data (`arXiv:2612.08549`)

- **Cycle:** `#3275` | **Contrib:** `#25860` | **Sweep:** `#28846`
- **Opportunity ID:** `OPP-2026-12-10-28751`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_magnetic_schrodinger_stability.py`](./verify_magnetic_schrodinger_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0450c12e9c7b894cd36bd2abb99d7616b3921b803dd9d2a73fb4c127c2ee6146`
- **Lean 4.36.0 Module:** [`MagneticSchrodingerStability.lean`](./MagneticSchrodingerStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies log-log partial-data stability exponent s(eps) = eps/(3*(eps+1)) in (0, 1/3) monotonicity (eq:th1), magnetic covariant energy |(d+iA)u|^2 = 116 gauge invariance, and subdomain regularity agreement M=5 (eq:Q).

- Verified 3 exact-Q magnetic inverse-problems suites confirming partial-data log-log exponent monotonicity, exact magnetic covariant gauge invariance, and potential a-priori L2 norms
- Formalized 20 Init-only Lean 4.36.0 theorems including gauge_covariant_real_invariance, gauge_covariant_imag_invariance, and stability_exponent_below_third (ALL_ZERO_BAD)
