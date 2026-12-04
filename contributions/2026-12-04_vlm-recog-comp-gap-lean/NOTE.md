# Recognition Gains, Compositional Gaps: Rethinking Spatial Reasoning in Vision-Language Models: Constructive Lean 4 Universal compositional-gap audit proving whenever compositional spatial accuracy trails object-recognition accuracy (`aComp < aRec`), the unresolved compositional gap `aRec - aComp` is strictly positive (`1 <= aRec - aComp` and `aComp + (aRec - aComp) = aRec`)

- **Original Paper:** Minghong Wei, Pu Cao, Longteng Zhang, Qing Song, Lu Yang, [arXiv:2612.00896](https://arxiv.org/abs/2612.00896)
- **Date (UTC):** 2026-12-04T12:05:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9f65b4174cac449e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vlm_recog_comp_gap.py`](src/verify_vlm_recog_comp_gap.py), [`lean/VlmRecogCompGap.lean`](lean/VlmRecogCompGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minghong Wei, Pu Cao, Longteng Zhang, Qing Song, Lu Yang ([arXiv:2612.00896](https://arxiv.org/abs/2612.00896), *Recognition Gains, Compositional Gaps: Rethinking Spatial Reasoning in Vision-Language Models*) study Recognition Gains, Compositional Gaps: Rethinking Spatial Reasoning in Vision-Language Models.

## Our Verified Contribution

1. **Universal compositional-gap audit proving whenever compositional spatial accuracy trails object-recognition accuracy (`aComp < aRec`), the unresolved compositional gap `aRec - aComp` is strictly positive (`1 <= aRec - aComp` and `aComp + (aRec - aComp) = aRec`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VLM Spatial-Reasoning Recognition-vs-Compositional Gap Bound) (Python `0/0/0`, `9f65b4174cac449e`):** exact-Q/integer verification.
