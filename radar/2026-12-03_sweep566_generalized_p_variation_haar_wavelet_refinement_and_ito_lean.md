# Sweep #566 — Generalized p-th Variation & Wavelets: Constructive Lean 4 Exact Dyadic Haar-Wavelet Quadratic-Variation Refinement Identity & Partition-Independent Pathwise Ito Formula (`arXiv:2612.01560`)

- **Date (UTC):** 2026-12-03T02:44:32Z
- **Original author(s):** Purba Das & Celine Esser ([arXiv:2612.01560](https://arxiv.org/abs/2612.01560))
- **Contribution:** `contributions/2026-12-03_generalized-p-variation-haar-wavelet-refinement-and-ito-lean` (#550)
- **Verification:** Python `0/0/0` (`9b07c1de91516e98`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact Dyadic Haar-Wavelet QV Identity & Pathwise Discrete Itô Formula (Lean 4 `3/3`, `0 Classical.choice`):** proves `2 * fineQV L = coarseQV L + haarDetailSq L` for all partitions and `X_T^2 - X_0^2 = 2 ∑ X_k ΔX_k + ∑ (ΔX_k)^2` for all paths.
  - **264-Check Multiscale Wavelet & Pathwise Itô Audit (`0/0/0`):** verifies 120 5-scale dyadic refinement/telescoping identities and 144 pathwise Itô identities.
