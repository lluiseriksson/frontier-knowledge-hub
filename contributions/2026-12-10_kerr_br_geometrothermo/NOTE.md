# Geometrothermodynamics and thermodynamic topology of the Kerr-Bertotti-Robinson black hole (`arXiv:2612.08569`)

- **Cycle:** `#3268` | **Contrib:** `#25523` | **Sweep:** `#28394`
- **Opportunity ID:** `OPP-2026-12-10-28299`
- **Domain:** `General Relativity and Quantum Cosmology (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_kerr_br_geometrothermo.py`](./verify_kerr_br_geometrothermo.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e25dcadfaa4ebd2df5ff9c0b36819ad28f1968244f8bbc5db38eb72ee04d78f6`
- **Lean 4.36.0 Module:** [`KerrBrGeometrothermo.lean`](./KerrBrGeometrothermo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Kerr-Bertotti-Robinson algebraic invariant identity P_0 = 1 + B^2*(m^2*I_2/I_1^2 - a^2) == I_2*(I_1^2 + B^2*m^2)/I_1^2, sub-extremal horizon domain A_2 > 0 & m^2*I_2 > a^2*I_1^2 (eq:domain), and extremal area factor 425/116 (eq:ext, eq:S).

- Verified 3 exact-Q black-hole thermodynamics suites confirming Kerr-BR metric P_0 rationalization, sub-extremal horizon domain, and area-ratio limit
- Formalized 20 Init-only Lean 4.36.0 theorems including p0_invariant_polynomial_identity, i2_below_i1, and subextremal_discriminant_pos (ALL_ZERO_BAD)
