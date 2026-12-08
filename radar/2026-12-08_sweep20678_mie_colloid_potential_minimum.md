# Sweep #20678 — Order-to-disorder transition in 2D polydisperse colloids (`arXiv:2612.11225`, Cycle #2226)

- **Date:** 2026-12-08
- **Paper:** *Order-to-disorder transition in 2D polydisperse colloids*, `arXiv:2612.11225` (`2D Polydisperse Colloids & Mie (64,32) Potentials (cond-mat.soft)`)
- **Contribution:** [#18892 — `contributions/2026-12-08_mie_colloid_potential_minimum/NOTE.md`](../contributions/2026-12-08_mie_colloid_potential_minimum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20708` | **Verifier SHA-256:** `35f88a5a4e72a66eaa5b405877056cf54418a49b1c36216bf550ec39dd265a24`
- **Verification:** **CLEAN PASS** — `python -W error verify_mie_colloid_potential_minimum.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MieColloidPotentialMinimum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q colloidal Mie (64,32) regimes confirming U(r_c) = 0 at u = 1/2 and non-negative repulsive energy everywhere
- Formalized 20 Init-only Lean 4.36.0 theorems including mieScaled_eq_square, mieScaled_cutoff_zero, and mieScaled_mono_hardcore (ALL_ZERO_BAD)
