# Beyond Motion Copying: Instruction-Guided Character Animation via Instruction Contrast (`arXiv:2612.15464`)

- **Cycle:** `#3381` | **Contrib:** `#26751` | **Sweep:** `#29842`
- **Opportunity ID:** `OPP-2026-12-10-29747`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_edit_animate_instruction_contrast.py`](./verify_edit_animate_instruction_contrast.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5b5fa8356258e21e8a97ecf850ab99b831083b222ef17a33f0e0870ce3db72db`
- **Lean 4.36.0 Module:** [`EditAnimateInstructionContrast.lean`](./EditAnimateInstructionContrast.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact paired flow-matching parallelogram decomposition (eq [2], eq [5]), instruction-contrast coefficient boost lam/4 + w_delta = 4/5 > 1/5, and classifier-free guidance velocity decoupling (eq [4]).

- Verified 3 exact-Q flow-matching contrast suites confirming parallelogram shared/difference splitting, reweighted gradient boost, and multi-guidance recovery
- Formalized 20 Init-only Lean 4.36.0 theorems including parallelogram_flow_contrast_identity, instruction_contrast_weight_boost, and guidance_recovery_unit (ALL_ZERO_BAD)
