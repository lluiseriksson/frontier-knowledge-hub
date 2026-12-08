# LOCK: A Common Contracted Basis for Rotational, Large-Amplitude, Spin, and Transition Operators (`arXiv:2612.11289`)

- **Cycle:** `#2195` | **Contrib:** `#18861` | **Sweep:** `#20647`
- **Opportunity ID:** `OPP-2026-12-08-20677`
- **Domain:** `Rovibrational Large-Amplitude Coriolis Physics (physics.chem-ph)`
- **Python Verifier (`-W error`):** [`verify_schur_complement_coriolis_energy.py`](./verify_schur_complement_coriolis_energy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0759f9f121324b02e13c3a59f58cbae316ff7db27a61c5c08136f58a47dabc7f`
- **Lean 4.36.0 Module:** [`lean/SchurComplementCoriolisEnergy.lean`](./lean/SchurComplementCoriolisEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Schur-complement block diagonalization I T = (I omega + C qdot)^2 + (I G - C^2) qdot^2 and positive kinetic stability.

- Verified 3 exact-Q coupled rotational-LAM kinetic quadratic forms confirming Schur-complement diagonalization I G - C^2 >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including coriolis_complete_square, t2Complete_nonneg, and schurNum_nonneg (ALL_ZERO_BAD)
