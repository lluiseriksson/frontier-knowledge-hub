# Selecting Meaningful Images: The Importance of Global and Local Visual Cues in EQA: Constructive Lean 4 Universal EQA Frame-Pruning Token Bound proving selecting `kGlob + kLoc < nAll` informative frames at `tok >= 1` tokens per image strictly reduces VLM visual-token load `(kGlob + kLoc) * tok < nAll * tok`

- **Original Paper:** Bart Verhoef, Gertjan Burghouts, Ronald Poppe, [arXiv:2612.05580](https://arxiv.org/abs/2612.05580)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f336b25e014301fb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eqa_glob_loc_cue.py`](src/verify_eqa_glob_loc_cue.py), [`lean/EqaGlobLocCue.lean`](lean/EqaGlobLocCue.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bart Verhoef, Gertjan Burghouts, Ronald Poppe ([arXiv:2612.05580](https://arxiv.org/abs/2612.05580), *Selecting Meaningful Images: The Importance of Global and Local Visual Cues in EQA*) study Selecting Meaningful Images: The Importance of Global and Local Visual Cues in EQA.

## Our Verified Contribution

1. **Universal EQA Frame-Pruning Token Bound proving selecting `kGlob + kLoc < nAll` informative frames at `tok >= 1` tokens per image strictly reduces VLM visual-token load `(kGlob + kLoc) * tok < nAll * tok` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EQA Global-Local Frame Selection Visual-Token Reduction) (Python `0/0/0`, `f336b25e014301fb`):** exact-Q/integer verification.
