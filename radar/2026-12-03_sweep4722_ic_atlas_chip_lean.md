# Sweep #4722 — IC-Atlas: Benchmarking AI Agents for Chip Design from Specifications to Physical Layout: Constructive Lean 4 Universal Spec-RTL-GDSII Yield Monotonicity proving `nGds <= nRtl` and `nRtl <= nSpec` enforce `nGds <= nSpec ∧ (nSpec - nRtl) + (nRtl - nGds) = nSpec - nGds` (`arXiv:2612.04375`)

- **Date (UTC):** 2026-12-04T18:58:11Z
- **Original author(s):** Qingyao Yang, Tianrun Gou, Wendong Xu, Chenchen Ding, Liang Chen, Kuan Li, Ngai Wong ([arXiv:2612.04375](https://arxiv.org/abs/2612.04375))
- **Contribution:** `contributions/2026-12-04_ic-atlas-chip-lean` (#4576)
- **Verification:** Python `0/0/0` (`410b7ff2068ca586`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Spec-RTL-GDSII Yield Monotonicity proving `nGds <= nRtl` and `nRtl <= nSpec` enforce `nGds <= nSpec ∧ (nSpec - nRtl) + (nRtl - nGds) = nSpec - nGds` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (IC-Atlas Chip-Design Pipeline Spec-to-Layout Yield Funnel) (`0/0/0`):** exact arithmetic audit (`410b7ff2068ca586`).
