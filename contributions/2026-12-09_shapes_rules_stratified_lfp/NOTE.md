# Combining Shapes and Rules (`arXiv:2612.11016`)

- **Cycle:** `#2320` | **Contrib:** `#19666` | **Sweep:** `#21662`
- **Opportunity ID:** `OPP-2026-12-09-21692`
- **Domain:** `Shapes & Rules Knowledge Bases / Stratified LFP (cs.AI, cs.LO)`
- **Python Verifier (`-W error`):** [`verify_shapes_rules_stratified_lfp.py`](./verify_shapes_rules_stratified_lfp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f20097d8d95ce91d76277fff19ad3b9afa0e210654c86c13d9a403ddf4f0dca0`
- **Lean 4.36.0 Module:** [`lean/ShapesRulesStratifiedLfp.lean`](./lean/ShapesRulesStratifiedLfp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Kleene ascending LFP iteration minimality below every prefix point and dual-operator stratified rule-shape convergence.

- Verified 3 exact bitmask rule-shape monotone fixpoint chains confirming finite termination and stability
- Formalized 20 Init-only Lean 4.36.0 theorems including kleene_le_prefix, strata_add_upper, and kleene_ascending_mono (ALL_ZERO_BAD)
