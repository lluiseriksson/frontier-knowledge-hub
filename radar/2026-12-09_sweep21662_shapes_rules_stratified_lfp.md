# Sweep #21662 — Combining Shapes and Rules (`arXiv:2612.11016`, Cycle #2320)

- **Date:** 2026-12-09
- **Paper:** *Combining Shapes and Rules*, `arXiv:2612.11016` (`Shapes & Rules Knowledge Bases / Stratified LFP (cs.AI, cs.LO)`)
- **Contribution:** [#19666 — `contributions/2026-12-09_shapes_rules_stratified_lfp/NOTE.md`](../contributions/2026-12-09_shapes_rules_stratified_lfp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21692` | **Verifier SHA-256:** `f20097d8d95ce91d76277fff19ad3b9afa0e210654c86c13d9a403ddf4f0dca0`
- **Verification:** **CLEAN PASS** — `python -W error verify_shapes_rules_stratified_lfp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShapesRulesStratifiedLfp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact bitmask rule-shape monotone fixpoint chains confirming finite termination and stability
- Formalized 20 Init-only Lean 4.36.0 theorems including kleene_le_prefix, strata_add_upper, and kleene_ascending_mono (ALL_ZERO_BAD)
