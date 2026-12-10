# Sweep #29842 — Beyond Motion Copying: Instruction-Guided Character Animation via Instruction Contrast (`arXiv:2612.15464`, Cycle #3381)

- **Date:** 2026-12-10
- **Paper:** *Beyond Motion Copying: Instruction-Guided Character Animation via Instruction Contrast*, `arXiv:2612.15464` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#26751 — `contributions/2026-12-10_edit_animate_instruction_contrast/NOTE.md`](../contributions/2026-12-10_edit_animate_instruction_contrast/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29747` | **Verifier SHA-256:** `5b5fa8356258e21e8a97ecf850ab99b831083b222ef17a33f0e0870ce3db72db`
- **Verification:** **CLEAN PASS** — `python -W error verify_edit_animate_instruction_contrast.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EditAnimateInstructionContrast.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q flow-matching contrast suites confirming parallelogram shared/difference splitting, reweighted gradient boost, and multi-guidance recovery
- Formalized 20 Init-only Lean 4.36.0 theorems including parallelogram_flow_contrast_identity, instruction_contrast_weight_boost, and guidance_recovery_unit (ALL_ZERO_BAD)
