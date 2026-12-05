# Sweep #7465 — The transverse spin-gradient approximation in noncollinear spin density functional theory: Constructive Lean 4 Universal Spin-Gradient Split proving total exchange-correlation spin-gradient weight `gTot` decomposed into collinear longitudinal magnitude gradient `gLon` and noncollinear transverse directional twist `1 <= gTrv` (`gLon + gTrv = gTot`) satisfies `gLon < gTot` and `gTot - gLon = gTrv`. (`arXiv:2611.34301`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Mihály A. Csirik ([arXiv:2611.34301](https://arxiv.org/abs/2611.34301))
- **Contribution:** `contributions/2026-12-04_noncol-tsga-dft-lean` (#7197)
- **Verification:** Python `0/0/0` (`bb64afcb18e009a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Spin-Gradient Split proving total exchange-correlation spin-gradient weight `gTot` decomposed into collinear longitudinal magnitude gradient `gLon` and noncollinear transverse directional twist `1 <= gTrv` (`gLon + gTrv = gTot`) satisfies `gLon < gTot` and `gTot - gLon = gTrv`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Noncollinear Spin-DFT Longitudinal-vs-Transverse Spin-Gradient Energy Partition) (`0/0/0`):** exact arithmetic audit (`bb64afcb18e009a1`).
