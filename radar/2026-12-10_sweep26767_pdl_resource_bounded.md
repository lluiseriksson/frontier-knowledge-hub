# Sweep #26767 — Propositional Dynamic Logic for Resource-Bounded Programs (`arXiv:2612.09379`, Cycle #2976)

- **Date:** 2026-12-10
- **Paper:** *Propositional Dynamic Logic for Resource-Bounded Programs*, `arXiv:2612.09379` (`Logic in Computer Science & Dynamic Logics (cs.LO)`)
- **Contribution:** [#24121 — `contributions/2026-12-10_pdl_resource_bounded/NOTE.md`](../contributions/2026-12-10_pdl_resource_bounded/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26672` | **Verifier SHA-256:** `ecc5f53119213b0d4b076f306606e53e71c14990f92474291780a7c951022761`
- **Verification:** **CLEAN PASS** — `python -W error verify_pdl_resource_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PDLResourceBounded.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact integer suites covering assignment commutation, 15-step while-loop vs Gauss closed form, and PDL program algebra
- Formalized 20 Init-only Lean 4.36.0 theorems including gauss_loop_invariant_all, pi3_eq_pi4_from_x0, and pdl_demorgan_not_or (ALL_ZERO_BAD)
