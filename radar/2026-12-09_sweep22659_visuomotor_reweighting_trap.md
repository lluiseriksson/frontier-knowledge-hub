# Sweep #22659 — The Illusion of Success: Why Valid Demonstrations Break Visuomotor Policies (`arXiv:2612.10781`, Cycle #2427)

- **Date:** 2026-12-09
- **Paper:** *The Illusion of Success: Why Valid Demonstrations Break Visuomotor Policies*, `arXiv:2612.10781` (`Visuomotor Demonstration Reweighting & Execution Traps (cs.RO)`)
- **Contribution:** [#20553 — `contributions/2026-12-09_visuomotor_reweighting_trap/NOTE.md`](../contributions/2026-12-09_visuomotor_reweighting_trap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22249` | **Verifier SHA-256:** `5a6f97225012a8118e41f73c5f8688e288c174182d19fa87cbd3e06afad485d2`
- **Verification:** **CLEAN PASS** — `python -W error verify_visuomotor_reweighting_trap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VisuomotorReweightingTrap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q effective weight amplification, local trap probability horizon bound [0, rho], and camera frustum margin width checks
- Formalized 20 Init-only Lean 4.36.0 theorems including w_eff_surplus_identity, w_eff_surplus_pos, and trap_num_antitone (ALL_ZERO_BAD)
