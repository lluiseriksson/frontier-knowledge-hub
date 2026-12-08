# Sweep #20682 — SURA: A Modular and Reconfigurable Architecture for Heterogeneous Surface and Underwater Robotic Systems (`arXiv:2612.11216`, Cycle #2230)

- **Date:** 2026-12-08
- **Paper:** *SURA: A Modular and Reconfigurable Architecture for Heterogeneous Surface and Underwater Robotic Systems*, `arXiv:2612.11216` (`Marine Surface & Underwater Thruster Allocation (cs.RO)`)
- **Contribution:** [#18896 — `contributions/2026-12-08_asv_thruster_allocation_invertibility/NOTE.md`](../contributions/2026-12-08_asv_thruster_allocation_invertibility/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20712` | **Verifier SHA-256:** `6d0e37f0526030fc0658d4daef3df7051d1c8a1b9d466f7274eb7c5ca0a9924e`
- **Verification:** **CLEAN PASS** — `python -W error verify_asv_thruster_allocation_invertibility.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AsvThrusterAllocationInvertibility.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ASV surge/yaw wrench allocations confirming analytic inverse thruster recovery and symmetry zeros
- Formalized 20 Init-only Lean 4.36.0 theorems including invF1Num_exact, invF2Num_exact, and symmetric_pure_surge (ALL_ZERO_BAD)
