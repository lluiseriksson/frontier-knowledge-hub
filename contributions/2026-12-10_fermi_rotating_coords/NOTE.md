# Generalized Fermi Coordinates for an Earth-Attached Rotating Observer in a Weakly Curved Spacetime (`arXiv:2612.08534`)

- **Cycle:** `#3281` | **Contrib:** `#25866` | **Sweep:** `#28852`
- **Opportunity ID:** `OPP-2026-12-10-28757`
- **Domain:** `General Relativity and Quantum Cosmology (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_fermi_rotating_coords.py`](./verify_fermi_rotating_coords.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6995e501711c97bf6f95db86b0e5864127efc83c97614cc29906d04f1f54d26c`
- **Lean 4.36.0 Module:** [`FermiRotatingCoords.lean`](./FermiRotatingCoords.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Pythagorean timelike 4-velocity normalization u.u = c^2 = 16 and spacelike proper-acceleration orthogonality u.A = 0, A.A = -21 < 0 (eq:normalization_proper_accel), orthonormal Lorentz tetrad g(e_a, e_b) = eta_{ab} (eq:tetrad_orthonormality_sec2), and antisymmetric rotation bilinear zero v^T omega v = 0.

- Verified 3 exact-Q relativistic Fermi-frame suites confirming Pythagorean Lorentz 4-velocity/acceleration orthogonality, exact diag(1,-1,-1,-1) tetrad metric, and skew rotation coupling
- Formalized 20 Init-only Lean 4.36.0 theorems including antisymmetric_quad_zero_2d, lorentz_pythagorean_345, and proper_accel_magnitude_pos (ALL_ZERO_BAD)
