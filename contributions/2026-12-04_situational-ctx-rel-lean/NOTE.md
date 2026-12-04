# A Situational Context Model for Context-aware Prediction: Constructive Lean 4 Universal situational-context decomposition proving local situational cues `l` and global background cues `g` satisfy `l <= l + g` and exact global residual `(l + g) - l = g`

- **Original Paper:** Xiaoyue Li, Fausto Giunchiglia, Haonan Zhao, [arXiv:2612.01545](https://arxiv.org/abs/2612.01545)
- **Date (UTC):** 2026-12-04T09:45:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`894aa18488d3f7de`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_situational_ctx_rel.py`](src/verify_situational_ctx_rel.py), [`lean/SituationalCtxRel.lean`](lean/SituationalCtxRel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoyue Li, Fausto Giunchiglia, Haonan Zhao ([arXiv:2612.01545](https://arxiv.org/abs/2612.01545), *A Situational Context Model for Context-aware Prediction*) study A Situational Context Model for Context-aware Prediction.

## Our Verified Contribution

1. **Universal situational-context decomposition proving local situational cues `l` and global background cues `g` satisfy `l <= l + g` and exact global residual `(l + g) - l = g` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Situational-Context Local-Global Feature Conservation) (Python `0/0/0`, `894aa18488d3f7de`):** exact-Q/integer verification.
