# Staircase reductions of the discrete KdV equation as pseudo-automorphisms in arbitrarily high dimension (`arXiv:2612.09364`)

- **Cycle:** `#2979` | **Contrib:** `#24124` | **Sweep:** `#26770`
- **Opportunity ID:** `OPP-2026-12-10-26675`
- **Domain:** `Algebraic Geometry & Integrable Systems (math.AG; math-ph; nlin.SI)`
- **Python Verifier (`-W error`):** [`verify_discrete_kdv_qrt.py`](./verify_discrete_kdv_qrt.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e8c3473dce82be99805804ff0192aeb9b4ec06066618c670499603f9e9048ce2`
- **Lean 4.36.0 Module:** [`DiscreteKdVStaircaseQRT.lean`](./DiscreteKdVStaircaseQRT.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies explicit closed-form birational inverse phi_inv(phi(x)) = x for (1,s) staircase maps eq:biratmapintro in dimensions 3 and 4, multi-step QRT recurrence eq:QRTintro1, and cleared dKdV lattice compatibility eq:dKdV.

- Verified 3 exact-Q suites covering 3D/4D birational inverses, 6-step QRT orbits, and cross-multiplied dKdV lattice compatibility
- Formalized 20 Init-only Lean 4.36.0 theorems including birational_phi_left_inverse_s2, dkdv_cleared_compatibility, and qrt_intro1_cleared_step (ALL_ZERO_BAD)
