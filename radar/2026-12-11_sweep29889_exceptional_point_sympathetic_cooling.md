# Sweep #29889 — Sympathetic Cooling at an Exceptional Point (`arXiv:2612.15413`, Cycle #3428)

- **Date:** 2026-12-11
- **Paper:** *Sympathetic Cooling at an Exceptional Point*, `arXiv:2612.15413` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#26798 — `contributions/2026-12-10_exceptional_point_sympathetic_cooling/NOTE.md`](../contributions/2026-12-10_exceptional_point_sympathetic_cooling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-29794` | **Verifier SHA-256:** `a0212ad3514441d67ea4657aaa9eab1ddac1a860c4af7bb9e52db02a2b343677`
- **Verification:** **CLEAN PASS** — `python -W error verify_exceptional_point_sympathetic_cooling.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ExceptionalPointSympatheticCooling.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q exceptional-point suites confirming EP cooling peak 2*G at kappa=4*G, overdamped turnover via kappa=5*G Pythagorean triple, and Lindblad thermal balance
- Formalized 20 Init-only Lean 4.36.0 theorems including ep_threshold_u_zero, overdamped_cooling_strictly_below_ep, and underdamped_discriminant_pos (ALL_ZERO_BAD)
