# Kirchhoff-type elliptic problems with critical growth: existence and asymptotic behavior (`arXiv:2612.17187`)

- **Cycle:** `#3570` | **Contrib:** `#27685` | **Sweep:** `#30921`
- **Opportunity ID:** `OPP-2026-12-11-30381`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_kirchhoff_critical_elliptic_pde.py`](./verify_kirchhoff_critical_elliptic_pde.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ea838aa9add51569a152564ff66f4cbd600df53110ab9236dd8f67adecf08b85`
- **Lean 4.36.0 Module:** [`KirchhoffCriticalEllipticPde.lean`](./KirchhoffCriticalEllipticPde.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies nonlocal critical Kirchhoff-Sobolev PDE scaling in R^N for N >= 3 (eq:qua758a12, eq:fruts1): cleared 2* = 2N/(N-2) & subcritical 2*(sigma+1) < 2* <-> sigma < 2/(N-2) equivalence, and Nehari second-variation negative mountain-pass signature.

- Verified 3 exact-Q critical-PDE suites confirming 2* = 2 + 4/(N-2), nonlocal exponent threshold gap 2* - 2*(sigma+1) > 0, and Nehari reduction
- Formalized 20 Init-only Lean 4.36.0 theorems including subcritical_sigma_cleared_equivalence, nehari_second_variation_reduction, and sobolev_critical_exponent_cleared (ALL_ZERO_BAD)
