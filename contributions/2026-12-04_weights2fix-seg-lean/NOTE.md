# Weights2Fix: Training-free maintenance of infrastructure segmentation networks by an LLM agent that edits their weights: Constructive Lean 4 Universal Weight-Edit Rollback Soundness proving applying two sequential LLM weight edits `dw1`, `dw2` over `Int` and reverting them strictly restores the certified baseline infrastructure model `((w0 + dw1 + dw2) - dw2) - dw1 = w0`

- **Original Paper:** Aisha Ajmal, Elyas Asadi Shamsabadi, Luming Shen, Daniel Dias-da-Costa, [arXiv:2612.05434](https://arxiv.org/abs/2612.05434)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c0ead44e9b71e2b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_weights2fix_seg.py`](src/verify_weights2fix_seg.py), [`lean/Weights2fixSeg.lean`](lean/Weights2fixSeg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aisha Ajmal, Elyas Asadi Shamsabadi, Luming Shen, Daniel Dias-da-Costa ([arXiv:2612.05434](https://arxiv.org/abs/2612.05434), *Weights2Fix: Training-free maintenance of infrastructure segmentation networks by an LLM agent that edits their weights*) study Weights2Fix: Training-free maintenance of infrastructure segmentation networks by an LLM agent that edits their weights.

## Our Verified Contribution

1. **Universal Weight-Edit Rollback Soundness proving applying two sequential LLM weight edits `dw1`, `dw2` over `Int` and reverting them strictly restores the certified baseline infrastructure model `((w0 + dw1 + dw2) - dw2) - dw1 = w0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Weights2Fix Training-Free Weight-Editing Safe-Rollback Invertibility) (Python `0/0/0`, `c0ead44e9b71e2b4`):** exact-Q/integer verification.
