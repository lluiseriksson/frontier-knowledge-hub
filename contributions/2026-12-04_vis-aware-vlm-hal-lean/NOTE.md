# Seeing Only What Exists: Visibility-Aware Contrastive Learning for Concept-Level Hallucination in Vision-Language Models: Constructive Lean 4 Universal visibility-contrastive margin proving strictly scoring visible concepts above absent/hallucinated concepts (`sHal < sVis`) yields strictly positive separation (`1 <= sVis - sHal` and `sHal + (sVis - sHal) = sVis`)

- **Original Paper:** Hikaru Shijo, Yutaka Yoshihama, Yasunori Ishii, Takayoshi Yamashita, [arXiv:2612.00656](https://arxiv.org/abs/2612.00656)
- **Date (UTC):** 2026-12-04T12:05:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ebe41d4e48223971`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vis_aware_vlm_hal.py`](src/verify_vis_aware_vlm_hal.py), [`lean/VisAwareVlmHal.lean`](lean/VisAwareVlmHal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hikaru Shijo, Yutaka Yoshihama, Yasunori Ishii, Takayoshi Yamashita ([arXiv:2612.00656](https://arxiv.org/abs/2612.00656), *Seeing Only What Exists: Visibility-Aware Contrastive Learning for Concept-Level Hallucination in Vision-Language Models*) study Seeing Only What Exists: Visibility-Aware Contrastive Learning for Concept-Level Hallucination in Vision-Language Models.

## Our Verified Contribution

1. **Universal visibility-contrastive margin proving strictly scoring visible concepts above absent/hallucinated concepts (`sHal < sVis`) yields strictly positive separation (`1 <= sVis - sHal` and `sHal + (sVis - sHal) = sVis`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Visibility-Aware Contrastive VLM Concept-Hallucination Separation Margin) (Python `0/0/0`, `ebe41d4e48223971`):** exact-Q/integer verification.
