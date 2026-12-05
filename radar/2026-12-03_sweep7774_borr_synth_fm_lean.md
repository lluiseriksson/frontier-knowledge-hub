# Sweep #7774 — Borrowed Models & Synthetic Pre-Training: Efficient Alternatives to Domain-Specific Foundation Models: Constructive Lean 4 Universal Pre-Training Compute Savings proving borrowed synthetic fine-tuning cost `1 <= cSyn` strictly below scratch domain foundation training `cFm` (`cSyn < cFm`) yields compute savings `cFm - cSyn` with `1 <= cFm - cSyn`, `cFm - cSyn < cFm`, and `(cFm - cSyn) + cSyn = cFm`. (`arXiv:2611.36663`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Jianhao Wu, Vinicius Mikuni, Benjamin Nachman et al. ([arXiv:2611.36663](https://arxiv.org/abs/2611.36663))
- **Contribution:** `contributions/2026-12-04_borr-synth-fm-lean` (#7506)
- **Verification:** Python `0/0/0` (`65b9ecb8bd7c21d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Pre-Training Compute Savings proving borrowed synthetic fine-tuning cost `1 <= cSyn` strictly below scratch domain foundation training `cFm` (`cSyn < cFm`) yields compute savings `cFm - cSyn` with `1 <= cFm - cSyn`, `cFm - cSyn < cFm`, and `(cFm - cSyn) + cSyn = cFm`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Borrowed-Model Synthetic Pre-Training Compute Efficiency Margin Over Domain Foundation Training) (`0/0/0`):** exact arithmetic audit (`65b9ecb8bd7c21d6`).
