# Quaoar's Shape and Gravity: Constraints on Differentiation and Nonhydrostatic Support (`arXiv:2612.08295`)

- **Cycle:** `#3353` | **Contrib:** `#25938` | **Sweep:** `#28924`
- **Opportunity ID:** `OPP-2026-12-10-28829`
- **Domain:** `Earth and Planetary Astrophysics (astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_quaoar_gravity_differentiation.py`](./verify_quaoar_gravity_differentiation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=85afa9ab8580434b123e82f171d83eb7356aa06ed34643f8700cdef052a30259`
- **Lean 4.36.0 Module:** [`QuaoarGravityDifferentiation.lean`](./QuaoarGravityDifferentiation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies triaxial flattening/oblateness J2 and C22 sign inequalities relative to R = 549 km, two-component rock-ice density mixing conservation, and nonhydrostatic moment of inertia bounds.

- Verified 3 exact-Q planetary geophysics suites confirming Quaoar triaxial gravity harmonic bounds, rock-ice differentiation mixing, and moment bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mixing_fraction_sum_one, j2_oblateness_positive, and hydrostatic_moment_pos (ALL_ZERO_BAD)
