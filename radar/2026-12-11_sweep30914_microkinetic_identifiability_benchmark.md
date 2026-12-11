# Sweep #30914 — Parameter identifiability in inverse microkinetic modeling: a synthetic multimodal benchmark (`arXiv:2612.17205`, Cycle #3563)

- **Date:** 2026-12-11
- **Paper:** *Parameter identifiability in inverse microkinetic modeling: a synthetic multimodal benchmark*, `arXiv:2612.17205` (`Chemical Physics (physics.chem-ph); Data Analysis, Statistics and Probability (physics.data-an)`)
- **Contribution:** [#27678 — `contributions/2026-12-11_microkinetic_identifiability_benchmark/NOTE.md`](../contributions/2026-12-11_microkinetic_identifiability_benchmark/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30374` | **Verifier SHA-256:** `f26fdb0324b17c6d7cdc7cf27071ec84897b38bbad52567d356e4b3ffff7cdee`
- **Verification:** **CLEAN PASS** — `python -W error verify_microkinetic_identifiability_benchmark.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MicrokineticIdentifiability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q chemical-kinetics suites confirming weighted chi^2 nonnegativity, 200x rate-controlling vs downstream discrepancy, and isotope complements
- Formalized 20 Init-only Lean 4.36.0 theorems including two_catalytic_mechanisms_steps, barrier_error_ratio_200x, and isotope_drop_complement_43_57 (ALL_ZERO_BAD)
