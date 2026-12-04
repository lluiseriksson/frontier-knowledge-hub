# Sweep #5378 — Language Model Circuits Use Fewer Neurons at Higher Learning Rates: Constructive Lean 4 Universal Circuit-Neuron Reduction Bound proving that when higher-LR training shrinks active circuit neurons by `saved >= 1` (`nHi + saved = nLo <= dMlp`), dormant/prunable MLP neurons strictly grow `dMlp - nLo < dMlp - nHi` (`arXiv:2612.05505`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Marcos Hernanz ([arXiv:2612.05505](https://arxiv.org/abs/2612.05505))
- **Contribution:** `contributions/2026-12-04_lm-circ-high-lr-lean` (#5214)
- **Verification:** Python `0/0/0` (`d65836dad1515ac6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Circuit-Neuron Reduction Bound proving that when higher-LR training shrinks active circuit neurons by `saved >= 1` (`nHi + saved = nLo <= dMlp`), dormant/prunable MLP neurons strictly grow `dMlp - nLo < dMlp - nHi` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Language-Model Circuit Sparsification Under Higher Learning Rates) (`0/0/0`):** exact arithmetic audit (`d65836dad1515ac6`).
