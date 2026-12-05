# Sweep #7370 — A common control and data layer for automated electron microscopy: Constructive Lean 4 Universal Acquisition-Overhead Reduction proving automated common-layer EM acquisition latency `1 <= tAut` strictly below manual alignment/transfer latency `tMan` (`tAut < tMan`) saves `tMan - tAut` time with `1 ≤ tMan - tAut`, `tMan - tAut < tMan`, and `(tMan - tAut) + tAut = tMan`. (`arXiv:2611.36623`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Cedric Lim, Alexander J. Pattison, Peter Ercius et al. ([arXiv:2611.36623](https://arxiv.org/abs/2611.36623))
- **Contribution:** `contributions/2026-12-04_auto-em-layer-lean` (#7108)
- **Verification:** Python `0/0/0` (`e44c2d4827bd8468`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Acquisition-Overhead Reduction proving automated common-layer EM acquisition latency `1 <= tAut` strictly below manual alignment/transfer latency `tMan` (`tAut < tMan`) saves `tMan - tAut` time with `1 ≤ tMan - tAut`, `tMan - tAut < tMan`, and `(tMan - tAut) + tAut = tMan`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Automated Electron-Microscopy Common Control-Layer Acquisition Latency Reduction) (`0/0/0`):** exact arithmetic audit (`e44c2d4827bd8468`).
