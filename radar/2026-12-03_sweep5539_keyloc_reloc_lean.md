# Sweep #5539 — KeyLoc: Keypoints, Not Gaussians, as Landmarks for Visual Relocalization: Constructive Lean 4 Universal Sparse-Landmark Map Compression proving storing `nKey < nGs` keypoint landmarks at `b >= 1` bytes each strictly shrinks relocalization map size `nKey * b < nGs * b` (`arXiv:2612.05821`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Wenlei Yang, Alessio Mazzucchelli, Elisa Ricci, Gabriele Costante, Yiming Wang, Simone Felicioni ([arXiv:2612.05821](https://arxiv.org/abs/2612.05821))
- **Contribution:** `contributions/2026-12-04_keyloc-reloc-lean` (#5375)
- **Verification:** Python `0/0/0` (`793b5cf690fa2def`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Sparse-Landmark Map Compression proving storing `nKey < nGs` keypoint landmarks at `b >= 1` bytes each strictly shrinks relocalization map size `nKey * b < nGs * b` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (KeyLoc Sparse-Keypoint vs Dense-Gaussian Relocalization Memory Savings) (`0/0/0`):** exact arithmetic audit (`793b5cf690fa2def`).
