# The Illusion of Success: Why Valid Demonstrations Break Visuomotor Policies (`arXiv:2612.10781`)

- **Cycle:** `#2427` | **Contrib:** `#20553` | **Sweep:** `#22659`
- **Opportunity ID:** `OPP-2026-12-09-22249`
- **Domain:** `Visuomotor Demonstration Reweighting & Execution Traps (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_visuomotor_reweighting_trap.py`](./verify_visuomotor_reweighting_trap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5a6f97225012a8118e41f73c5f8688e288c174182d19fa87cbd3e06afad485d2`
- **Lean 4.36.0 Module:** [`lean/VisuomotorReweightingTrap.lean`](./lean/VisuomotorReweightingTrap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact reweighting amplification surplus w_eff - alpha = alpha(1-alpha)(gamma-1)/((1-alpha)+alpha*gamma) > 0 and horizon-clipped trap bounds.

- Verified 3 exact-Q effective weight amplification, local trap probability horizon bound [0, rho], and camera frustum margin width checks
- Formalized 20 Init-only Lean 4.36.0 theorems including w_eff_surplus_identity, w_eff_surplus_pos, and trap_num_antitone (ALL_ZERO_BAD)
