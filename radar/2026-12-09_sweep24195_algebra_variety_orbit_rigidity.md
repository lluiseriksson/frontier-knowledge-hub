# Sweep #24195 — Semi-continuous invariants and rigidity in varieties of algebras (`arXiv:2612.10282`, Cycle #2629)

- **Date:** 2026-12-09
- **Paper:** *Semi-continuous invariants and rigidity in varieties of algebras*, `arXiv:2612.10282` (`Rings and Algebras, Degeneration & Orbit Rigidity (math.RA)`)
- **Contribution:** [#21864 — `contributions/2026-12-09_algebra_variety_orbit_rigidity/NOTE.md`](../contributions/2026-12-09_algebra_variety_orbit_rigidity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24100` | **Verifier SHA-256:** `569aeb3cec77bc1e2cd08702551fc4ebc3e000c7c3428e277e4a33502ee58a10`
- **Verification:** **CLEAN PASS** — `python -W error verify_algebra_variety_orbit_rigidity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AlgebraVarietyOrbitRigidity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer rank-nullity semicontinuity, GL_3 orbit degeneration drop (7 -> 4), and quotient ideal codimension checks
- Formalized 20 Init-only Lean 4.36.0 theorems including rank_drop_iff_nullity_rise, proper_degen_orbit_drop, and rigidity_h2_zero_iff (ALL_ZERO_BAD)
