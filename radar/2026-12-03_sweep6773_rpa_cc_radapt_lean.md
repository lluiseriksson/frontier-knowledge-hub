# Sweep #6773 — Rank-adaptive basis-update and Galerkin solvers for the random phase approximation and coupled-cluster theory: Constructive Lean 4 Universal Low-Rank Tensor Compression proving compressing a full amplitude rank `rFull` to adaptive Galerkin rank `1 <= rAd` (`rAd < rFull`) removes `rFull - rAd` singular modes with `1 ≤ rFull - rAd`, `rFull - rAd < rFull`, and `(rFull - rAd) + rAd = rFull`. (`arXiv:2611.38569`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Ke Liao, Christian Venturella, Tianyu Zhu ([arXiv:2611.38569](https://arxiv.org/abs/2611.38569))
- **Contribution:** `contributions/2026-12-04_rpa-cc-radapt-lean` (#6512)
- **Verification:** Python `0/0/0` (`45107742d941ac47`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Low-Rank Tensor Compression proving compressing a full amplitude rank `rFull` to adaptive Galerkin rank `1 <= rAd` (`rAd < rFull`) removes `rFull - rAd` singular modes with `1 ≤ rFull - rAd`, `rFull - rAd < rFull`, and `(rFull - rAd) + rAd = rFull`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Rank-Adaptive BUG-RPA/Coupled-Cluster Low-Rank Compression Identity) (`0/0/0`):** exact arithmetic audit (`45107742d941ac47`).
