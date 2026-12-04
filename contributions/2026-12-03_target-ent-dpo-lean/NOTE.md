# Target-Entropy Direct Preference Optimization: Constructive Lean 4 Universal constructive nonnegativity proving the squared entropy-target deviation `(H - Hstar) * (H - Hstar)` is always `>= 0` on `Int` (preventing over-sharp token collapse without `Classical.choice`)

- **Original Paper:** Fangzhou Lin, Shuo Xing, Xin Li, Wenbin He, Zhengzhong Tu, Liu Ren, [arXiv:2612.03195](https://arxiv.org/abs/2612.03195)
- **Date (UTC):** 2026-12-04T04:51:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`82c0cea3d48ed371`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_target_ent_dpo.py`](src/verify_target_ent_dpo.py), [`lean/TargetEntDpo.lean`](lean/TargetEntDpo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fangzhou Lin, Shuo Xing, Xin Li, Wenbin He, Zhengzhong Tu, Liu Ren ([arXiv:2612.03195](https://arxiv.org/abs/2612.03195), *Target-Entropy Direct Preference Optimization*) study Target-Entropy Direct Preference Optimization.

## Our Verified Contribution

1. **Universal constructive nonnegativity proving the squared entropy-target deviation `(H - Hstar) * (H - Hstar)` is always `>= 0` on `Int` (preventing over-sharp token collapse without `Classical.choice`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Target-Entropy DPO Quadratic Entropy-Matching Nonnegativity & Uniqueness) (Python `0/0/0`, `82c0cea3d48ed371`):** exact-Q/integer verification.
