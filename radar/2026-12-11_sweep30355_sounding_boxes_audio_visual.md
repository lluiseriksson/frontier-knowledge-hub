# Sweep #30355 — SoundingBoxes: What, When, and Where Sounds Occur in Videos (`arXiv:2612.17343`, Cycle #3449)

- **Date:** 2026-12-11
- **Paper:** *SoundingBoxes: What, When, and Where Sounds Occur in Videos*, `arXiv:2612.17343` (`Computer Vision and Pattern Recognition (cs.CV); Sound (cs.SD)`)
- **Contribution:** [#27204 — `contributions/2026-12-11_sounding_boxes_audio_visual/NOTE.md`](../contributions/2026-12-11_sounding_boxes_audio_visual/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30260` | **Verifier SHA-256:** `ffedf9d5251b826269e3757e08ef3934babfe236e57a4bc4f53c5f1b9e6dc1ca`
- **Verification:** **CLEAN PASS** — `python -W error verify_sounding_boxes_audio_visual.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SoundingBoxesAudioVisual.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q audio-visual grounding suites confirming micro-F1 numerator/denominator decomposition, harmonic <= arithmetic mean bound, and precision/recall dominance conditions
- Formalized 20 Init-only Lean 4.36.0 theorems including micro_f1_decomp_identity, micro_f1_harmonic_vs_arith, and precision_ge_f1_when_fp_le_fn (ALL_ZERO_BAD)
