# Sweep #5145 — PLSS-UDA: Pseudo-Label Self-Selection for Unsupervised Domain Adaptive Image Deblurring: Constructive Lean 4 Universal Self-Selection Pool Conservation proving target-domain blurry images `nTot` partitioned into high-confidence selected pseudo-labels `nSel` and filtered uncertain images `nRej` (`nSel + nRej = nTot`) satisfy `nSel <= nTot ∧ nTot - nSel = nRej` (`arXiv:2612.05207`)

- **Date (UTC):** 2026-12-04T19:00:34Z
- **Original author(s):** Jie Zhang, Sishi Zhu, Xiao Luo, Xuming He, Weijia Wen ([arXiv:2612.05207](https://arxiv.org/abs/2612.05207))
- **Contribution:** `contributions/2026-12-04_plss-uda-deblur-lean` (#4999)
- **Verification:** Python `0/0/0` (`2e2c97227384eac3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Self-Selection Pool Conservation proving target-domain blurry images `nTot` partitioned into high-confidence selected pseudo-labels `nSel` and filtered uncertain images `nRej` (`nSel + nRej = nTot`) satisfy `nSel <= nTot ∧ nTot - nSel = nRej` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PLSS-UDA Pseudo-Label Self-Selection Target-Pool Conservation) (`0/0/0`):** exact arithmetic audit (`2e2c97227384eac3`).
