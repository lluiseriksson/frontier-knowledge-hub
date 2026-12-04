# Flow Neural Processes: Efficient Probabilistic Inference via Amortized Probability Flows: Constructive Lean 4 Universal Amortization Break-Even Theorem proving whenever per-query probability-flow inference `cFl < cIt` saves enough across `Q` queries to surpass training overhead `cTr < Q * (cIt - cFl)`, amortized total cost strictly beats iterative inference `cTr + Q * cFl < Q * cIt`

- **Original Paper:** Azmi Haider, Hussen Abu Hamad, Dan Rosenbaum, [arXiv:2612.05828](https://arxiv.org/abs/2612.05828)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03ebfc91298726ba`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flow_neural_pr.py`](src/verify_flow_neural_pr.py), [`lean/FlowNeuralPr.lean`](lean/FlowNeuralPr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Azmi Haider, Hussen Abu Hamad, Dan Rosenbaum ([arXiv:2612.05828](https://arxiv.org/abs/2612.05828), *Flow Neural Processes: Efficient Probabilistic Inference via Amortized Probability Flows*) study Flow Neural Processes: Efficient Probabilistic Inference via Amortized Probability Flows.

## Our Verified Contribution

1. **Universal Amortization Break-Even Theorem proving whenever per-query probability-flow inference `cFl < cIt` saves enough across `Q` queries to surpass training overhead `cTr < Q * (cIt - cFl)`, amortized total cost strictly beats iterative inference `cTr + Q * cFl < Q * cIt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Flow Neural Processes Amortized Probability-Flow Break-Even Bound) (Python `0/0/0`, `03ebfc91298726ba`):** exact-Q/integer verification.
