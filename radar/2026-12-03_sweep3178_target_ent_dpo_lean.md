# Sweep #3178 — Target-Entropy Direct Preference Optimization: Constructive Lean 4 Universal constructive nonnegativity proving the squared entropy-target deviation `(H - Hstar) * (H - Hstar)` is always `>= 0` on `Int` (preventing over-sharp token collapse without `Classical.choice`) (`arXiv:2612.03195`)

- **Date (UTC):** 2026-12-04T04:51:16Z
- **Original author(s):** Fangzhou Lin, Shuo Xing, Xin Li, Wenbin He, Zhengzhong Tu, Liu Ren ([arXiv:2612.03195](https://arxiv.org/abs/2612.03195))
- **Contribution:** `contributions/2026-12-03_target-ent-dpo-lean` (#3087)
- **Verification:** Python `0/0/0` (`82c0cea3d48ed371`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal constructive nonnegativity proving the squared entropy-target deviation `(H - Hstar) * (H - Hstar)` is always `>= 0` on `Int` (preventing over-sharp token collapse without `Classical.choice`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Target-Entropy DPO Quadratic Entropy-Matching Nonnegativity & Uniqueness) (`0/0/0`):** exact arithmetic audit (`82c0cea3d48ed371`).
