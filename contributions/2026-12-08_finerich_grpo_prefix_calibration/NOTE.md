# FineRich: Towards Holistic Fine-grained Text-rich Image Understanding via Versatile HTML-based Synthesis (`arXiv:2612.11339`)

- **Cycle:** `#2179` | **Contrib:** `#18845` | **Sweep:** `#20631`
- **Opportunity ID:** `OPP-2026-12-08-20661`
- **Domain:** `Text-Rich Multimodal Understanding & GRPO Normalization (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_finerich_grpo_prefix_calibration.py`](./verify_finerich_grpo_prefix_calibration.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0d993f5f9f87d057a5b08ae92fb715eb97180b144c9d5b99c9c5d6f2f1d78566`
- **Lean 4.36.0 Module:** [`lean/FinerichGrpoPrefixCalibration.lean`](./lean/FinerichGrpoPrefixCalibration.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies GRPO advantage zero-sum conservation sum A_i = 0 and sparse-prefix OPSD objective lower bounds.

- Verified 3 exact-Q GRPO advantage groups confirming exact zero sum, uniform collapse, and OPSD objective lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including advDiff3_zero, opsdObj_ge_kl, and opsdObj_mono_prefix (ALL_ZERO_BAD)
