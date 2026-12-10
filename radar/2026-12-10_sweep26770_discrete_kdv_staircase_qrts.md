# Sweep #26770 — Staircase reductions of the discrete KdV equation as pseudo-automorphisms in arbitrarily high dimension (`arXiv:2612.09364`, Cycle #2979)

- **Date:** 2026-12-10
- **Paper:** *Staircase reductions of the discrete KdV equation as pseudo-automorphisms in arbitrarily high dimension*, `arXiv:2612.09364` (`Algebraic Geometry & Integrable Systems (math.AG; math-ph; nlin.SI)`)
- **Contribution:** [#24124 — `contributions/2026-12-10_discrete_kdv_staircase_qrts/NOTE.md`](../contributions/2026-12-10_discrete_kdv_staircase_qrts/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26675` | **Verifier SHA-256:** `e8c3473dce82be99805804ff0192aeb9b4ec06066618c670499603f9e9048ce2`
- **Verification:** **CLEAN PASS** — `python -W error verify_discrete_kdv_qrt.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiscreteKdVStaircaseQRT.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3D/4D birational inverses, 6-step QRT orbits, and cross-multiplied dKdV lattice compatibility
- Formalized 20 Init-only Lean 4.36.0 theorems including birational_phi_left_inverse_s2, dkdv_cleared_compatibility, and qrt_intro1_cleared_step (ALL_ZERO_BAD)
