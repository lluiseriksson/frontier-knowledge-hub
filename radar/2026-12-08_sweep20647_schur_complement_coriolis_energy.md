# Sweep #20647 — LOCK: A Common Contracted Basis for Rotational, Large-Amplitude, Spin, and Transition Operators (`arXiv:2612.11289`, Cycle #2195)

- **Date:** 2026-12-08
- **Paper:** *LOCK: A Common Contracted Basis for Rotational, Large-Amplitude, Spin, and Transition Operators*, `arXiv:2612.11289` (`Rovibrational Large-Amplitude Coriolis Physics (physics.chem-ph)`)
- **Contribution:** [#18861 — `contributions/2026-12-08_schur_complement_coriolis_energy/NOTE.md`](../contributions/2026-12-08_schur_complement_coriolis_energy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20677` | **Verifier SHA-256:** `0759f9f121324b02e13c3a59f58cbae316ff7db27a61c5c08136f58a47dabc7f`
- **Verification:** **CLEAN PASS** — `python -W error verify_schur_complement_coriolis_energy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SchurComplementCoriolisEnergy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q coupled rotational-LAM kinetic quadratic forms confirming Schur-complement diagonalization I G - C^2 >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including coriolis_complete_square, t2Complete_nonneg, and schurNum_nonneg (ALL_ZERO_BAD)
