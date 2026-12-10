# Sweep #28924 — Quaoar's Shape and Gravity: Constraints on Differentiation and Nonhydrostatic Support (`arXiv:2612.08295`, Cycle #3353)

- **Date:** 2026-12-10
- **Paper:** *Quaoar's Shape and Gravity: Constraints on Differentiation and Nonhydrostatic Support*, `arXiv:2612.08295` (`Earth and Planetary Astrophysics (astro-ph.EP)`)
- **Contribution:** [#25938 — `contributions/2026-12-10_quaoar_gravity_differentiation/NOTE.md`](../contributions/2026-12-10_quaoar_gravity_differentiation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28829` | **Verifier SHA-256:** `85afa9ab8580434b123e82f171d83eb7356aa06ed34643f8700cdef052a30259`
- **Verification:** **CLEAN PASS** — `python -W error verify_quaoar_gravity_differentiation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuaoarGravityDifferentiation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q planetary geophysics suites confirming Quaoar triaxial gravity harmonic bounds, rock-ice differentiation mixing, and moment bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mixing_fraction_sum_one, j2_oblateness_positive, and hydrostatic_moment_pos (ALL_ZERO_BAD)
