# SURA: A Modular and Reconfigurable Architecture for Heterogeneous Surface and Underwater Robotic Systems (`arXiv:2612.11216`)

- **Cycle:** `#2230` | **Contrib:** `#18896` | **Sweep:** `#20682`
- **Opportunity ID:** `OPP-2026-12-08-20712`
- **Domain:** `Marine Surface & Underwater Thruster Allocation (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_asv_thruster_allocation_invertibility.py`](./verify_asv_thruster_allocation_invertibility.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6d0e37f0526030fc0658d4daef3df7051d1c8a1b9d466f7274eb7c5ca0a9924e`
- **Lean 4.36.0 Module:** [`lean/AsvThrusterAllocationInvertibility.lean`](./lean/AsvThrusterAllocationInvertibility.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact differential thruster wrench inversion det B_T = y_1 - y_2 and symmetric pure-surge / spot-turn decoupling.

- Verified 3 exact-Q ASV surge/yaw wrench allocations confirming analytic inverse thruster recovery and symmetry zeros
- Formalized 20 Init-only Lean 4.36.0 theorems including invF1Num_exact, invF2Num_exact, and symmetric_pure_surge (ALL_ZERO_BAD)
