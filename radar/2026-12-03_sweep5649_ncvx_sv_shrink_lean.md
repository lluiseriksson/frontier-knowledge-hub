# Sweep #5649 — Nonconvex Singular-Value Shrinkage for Low-Rank Image Denoising: Global Linear Convergence and Oracle Error Bounds: Constructive Lean 4 Universal Singular-Value Shrinkage Contraction & Rank-Support Law proving truncated singular-value shrinkage `s - tau` in `Nat` satisfies contraction `s - tau <= s`, monotonicity `s1 <= s2 -> s1 - tau <= s2 - tau`, and exact noise-suppression equivalence `s - tau = 0 ↔ s <= tau` (`arXiv:2612.06100`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Wenbin Wang, Jun Zhang, Yixin Yan, Zepeng Zhang, Peng Qiu, Hanqi Feng, Qiaochu Xing, Yuan Gao, Xin Jin, Barnabas Poczos, Li Erran Li, Wenjun Zeng ([arXiv:2612.06100](https://arxiv.org/abs/2612.06100))
- **Contribution:** `contributions/2026-12-04_ncvx-sv-shrink-lean` (#5485)
- **Verification:** Python `0/0/0` (`09e5f0b033e39a6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Singular-Value Shrinkage Contraction & Rank-Support Law proving truncated singular-value shrinkage `s - tau` in `Nat` satisfies contraction `s - tau <= s`, monotonicity `s1 <= s2 -> s1 - tau <= s2 - tau`, and exact noise-suppression equivalence `s - tau = 0 ↔ s <= tau` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Nonconvex Singular-Value Shrinkage Contraction & Exact Zero-Support Law) (`0/0/0`):** exact arithmetic audit (`09e5f0b033e39a6a`).
