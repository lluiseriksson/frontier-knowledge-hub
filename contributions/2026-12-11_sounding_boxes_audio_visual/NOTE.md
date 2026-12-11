# SoundingBoxes: What, When, and Where Sounds Occur in Videos (`arXiv:2612.17343`)

- **Cycle:** `#3449` | **Contrib:** `#27204` | **Sweep:** `#30355`
- **Opportunity ID:** `OPP-2026-12-11-30260`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Sound (cs.SD)`
- **Python Verifier (`-W error`):** [`verify_sounding_boxes_audio_visual.py`](./verify_sounding_boxes_audio_visual.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ffedf9d5251b826269e3757e08ef3934babfe236e57a4bc4f53c5f1b9e6dc1ca`
- **Lean 4.36.0 Module:** [`SoundingBoxesAudioVisual.lean`](./SoundingBoxesAudioVisual.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dense audio-visual grounding micro-F1 decomposition (TP + FP) + (TP + FN) = 2 TP + FP + FN & F1 <= 1 bound, harmonic-mean vs arithmetic precision/recall bound, and exact zero-error / monotonicity regimes.

- Verified 3 exact-Q audio-visual grounding suites confirming micro-F1 numerator/denominator decomposition, harmonic <= arithmetic mean bound, and precision/recall dominance conditions
- Formalized 20 Init-only Lean 4.36.0 theorems including micro_f1_decomp_identity, micro_f1_harmonic_vs_arith, and precision_ge_f1_when_fp_le_fn (ALL_ZERO_BAD)
