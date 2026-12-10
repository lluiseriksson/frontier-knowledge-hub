# Sweep #28852 — Generalized Fermi Coordinates for an Earth-Attached Rotating Observer in a Weakly Curved Spacetime (`arXiv:2612.08534`, Cycle #3281)

- **Date:** 2026-12-10
- **Paper:** *Generalized Fermi Coordinates for an Earth-Attached Rotating Observer in a Weakly Curved Spacetime*, `arXiv:2612.08534` (`General Relativity and Quantum Cosmology (gr-qc)`)
- **Contribution:** [#25866 — `contributions/2026-12-10_fermi_rotating_coords/NOTE.md`](../contributions/2026-12-10_fermi_rotating_coords/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28757` | **Verifier SHA-256:** `6995e501711c97bf6f95db86b0e5864127efc83c97614cc29906d04f1f54d26c`
- **Verification:** **CLEAN PASS** — `python -W error verify_fermi_rotating_coords.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FermiRotatingCoords.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q relativistic Fermi-frame suites confirming Pythagorean Lorentz 4-velocity/acceleration orthogonality, exact diag(1,-1,-1,-1) tetrad metric, and skew rotation coupling
- Formalized 20 Init-only Lean 4.36.0 theorems including antisymmetric_quad_zero_2d, lorentz_pythagorean_345, and proper_accel_magnitude_pos (ALL_ZERO_BAD)
