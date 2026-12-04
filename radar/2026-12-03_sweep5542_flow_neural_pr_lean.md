# Sweep #5542 — Flow Neural Processes: Efficient Probabilistic Inference via Amortized Probability Flows: Constructive Lean 4 Universal Amortization Break-Even Theorem proving whenever per-query probability-flow inference `cFl < cIt` saves enough across `Q` queries to surpass training overhead `cTr < Q * (cIt - cFl)`, amortized total cost strictly beats iterative inference `cTr + Q * cFl < Q * cIt` (`arXiv:2612.05828`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Azmi Haider, Hussen Abu Hamad, Dan Rosenbaum ([arXiv:2612.05828](https://arxiv.org/abs/2612.05828))
- **Contribution:** `contributions/2026-12-04_flow-neural-pr-lean` (#5378)
- **Verification:** Python `0/0/0` (`03ebfc91298726ba`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Amortization Break-Even Theorem proving whenever per-query probability-flow inference `cFl < cIt` saves enough across `Q` queries to surpass training overhead `cTr < Q * (cIt - cFl)`, amortized total cost strictly beats iterative inference `cTr + Q * cFl < Q * cIt` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Flow Neural Processes Amortized Probability-Flow Break-Even Bound) (`0/0/0`):** exact arithmetic audit (`03ebfc91298726ba`).
