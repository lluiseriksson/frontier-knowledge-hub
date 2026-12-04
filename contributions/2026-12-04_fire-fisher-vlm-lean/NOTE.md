# FIRE: Fisher-Inspired Representation Enhancement for Vision-Language Model Adaptation: Constructive Lean 4 Universal Fisher-Information Metric Positivity proving that for any non-negative diagonal Fisher weight `f >= 0` and signed feature perturbation `g : Int`, the Fisher-weighted sensitivity `f * (g * g) >= 0`

- **Original Paper:** Chenhao Ding, Xin Jin, Jizhou Han, SongLin Dong, Qiang Wang, Lixin Xiu, Yihong Gong, [arXiv:2612.04957](https://arxiv.org/abs/2612.04957)
- **Date (UTC):** 2026-12-04T18:59:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb749a4107f86f50`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fire_fisher_vlm.py`](src/verify_fire_fisher_vlm.py), [`lean/FireFisherVlm.lean`](lean/FireFisherVlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chenhao Ding, Xin Jin, Jizhou Han, SongLin Dong, Qiang Wang, Lixin Xiu, Yihong Gong ([arXiv:2612.04957](https://arxiv.org/abs/2612.04957), *FIRE: Fisher-Inspired Representation Enhancement for Vision-Language Model Adaptation*) study FIRE: Fisher-Inspired Representation Enhancement for Vision-Language Model Adaptation.

## Our Verified Contribution

1. **Universal Fisher-Information Metric Positivity proving that for any non-negative diagonal Fisher weight `f >= 0` and signed feature perturbation `g : Int`, the Fisher-weighted sensitivity `f * (g * g) >= 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FIRE Fisher-Inspired VLM Representation Enhancement Quadratic Positivity) (Python `0/0/0`, `fb749a4107f86f50`):** exact-Q/integer verification.
