# Sweep #20584 — CausalViT: A Native Causal Vision Encoder at Million-Token Scale (`arXiv:2612.11463`, Cycle #2132)

- **Date:** 2026-12-08
- **Paper:** *CausalViT: A Native Causal Vision Encoder at Million-Token Scale*, `arXiv:2612.11463` (`Causal Vision Encoders & Token Retention (cs.CV)`)
- **Contribution:** [#18798 — `contributions/2026-12-08_causalvit_pair_geometry_drop/NOTE.md`](../contributions/2026-12-08_causalvit_pair_geometry_drop/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20614` | **Verifier SHA-256:** `57f8e986cb65ac2ba3b8a739e73340c89c93bc95247ef86b5ba431562ce7da8f`
- **Verification:** **CLEAN PASS** — `python -W error verify_causalvit_pair_geometry_drop.py` -> `CHECKS=9`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CausalVitPairGeometryDrop.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 9 exact-Q pairwise alignment margins, weighted cross-entropy deletion drops, and token pruning budget partitions
- Formalized 20 Init-only Lean 4.36.0 theorems including clampedDrop_eq_diff, clampedDrop_mono_empty, and pairGap_shift (ALL_ZERO_BAD)
