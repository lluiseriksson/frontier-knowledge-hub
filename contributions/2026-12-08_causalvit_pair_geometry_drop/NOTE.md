# CausalViT: A Native Causal Vision Encoder at Million-Token Scale (`arXiv:2612.11463`)

- **Cycle:** `#2132` | **Contrib:** `#18798` | **Sweep:** `#20584`
- **Opportunity ID:** `OPP-2026-12-08-20614`
- **Domain:** `Causal Vision Encoders & Token Retention (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_causalvit_pair_geometry_drop.py`](./verify_causalvit_pair_geometry_drop.py) — `CHECKS=9`, `OVERALL: ALL PASS`, `CERT_SHA256=57f8e986cb65ac2ba3b8a739e73340c89c93bc95247ef86b5ba431562ce7da8f`
- **Lean 4.36.0 Module:** [`lean/CausalVitPairGeometryDrop.lean`](./lean/CausalVitPairGeometryDrop.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies contrastive pair geometry gap mu_+ - mu_-, nonnegative clamped deletion importance drop max(C_empty - C_M, 0), and retention budget conservation.

- Verified 9 exact-Q pairwise alignment margins, weighted cross-entropy deletion drops, and token pruning budget partitions
- Formalized 20 Init-only Lean 4.36.0 theorems including clampedDrop_eq_diff, clampedDrop_mono_empty, and pairGap_shift (ALL_ZERO_BAD)
