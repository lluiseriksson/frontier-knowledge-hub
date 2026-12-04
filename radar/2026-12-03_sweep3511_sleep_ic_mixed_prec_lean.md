# Sweep #3511 — A 65 nm Sleep Monitoring IC with Integrated Multi-Modal Neural Interface and Mixed-Precision Deep Learning Accelerator: Constructive Lean 4 Universal mixed-precision bit-budget reduction proving quantizing weights from `bFull` to `bMix < bFull` strictly cuts total bit operations across `1 <= M` multiply-accumulate units (`M * bMix < M * bFull`) (`arXiv:2612.01100`)

- **Date (UTC):** 2026-12-04T07:17:15Z
- **Original author(s):** Yuhan Hou, Yaqian Xu, Xinyu Chen, Savanna Blade, He Jia, Andrew Abdel Malak ([arXiv:2612.01100](https://arxiv.org/abs/2612.01100))
- **Contribution:** `contributions/2026-12-03_sleep-ic-mixed-prec-lean` (#3410)
- **Verification:** Python `0/0/0` (`6b3aae5c1325f947`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal mixed-precision bit-budget reduction proving quantizing weights from `bFull` to `bMix < bFull` strictly cuts total bit operations across `1 <= M` multiply-accumulate units (`M * bMix < M * bFull`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Mixed-Precision Sleep-Monitoring IC Bit-Operation Dominance) (`0/0/0`):** exact arithmetic audit (`6b3aae5c1325f947`).
