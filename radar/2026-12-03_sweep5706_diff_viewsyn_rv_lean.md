# Sweep #5706 — Diffusion-Based View Synthesis Revisited: Constructive Lean 4 Universal Sparse-to-Dense View Synthesis Conservation proving conditioning on `kObs < nTot` reference views synthesizes `1 <= nTot - kObs` novel viewpoints with exact view-set recovery `kObs + (nTot - kObs) = nTot` (`arXiv:2612.06207`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Jian Zhang, Bangya Liu, Nuo Chen, Hao Wang, Sisong Bei, Xinyu Gong, Gordon Wetzstein, Yipeng Wang, Zhiwen Fan ([arXiv:2612.06207](https://arxiv.org/abs/2612.06207))
- **Contribution:** `contributions/2026-12-04_diff-viewsyn-rv-lean` (#5530)
- **Verification:** Python `0/0/0` (`06b39e75064e625e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Sparse-to-Dense View Synthesis Conservation proving conditioning on `kObs < nTot` reference views synthesizes `1 <= nTot - kObs` novel viewpoints with exact view-set recovery `kObs + (nTot - kObs) = nTot` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Diffusion-Based View Synthesis Observed-to-Novel Camera Expansion) (`0/0/0`):** exact arithmetic audit (`06b39e75064e625e`).
