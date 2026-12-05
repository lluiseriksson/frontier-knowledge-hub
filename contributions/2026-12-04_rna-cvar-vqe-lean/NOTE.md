# Quantum Computing for RNA Secondary Structure Prediction: An Adaptive Layered CVaR-VQE Framework with Comprehensive Evaluation of Optimization Algorithms: Constructive Lean 4 Universal CVaR Lower-Tail Sample Split proving retaining the lowest `1 <= tail` energy shots out of `tot` VQE measurements (`tail < tot`) discards `tot - tail` upper shots with `1 ≤ tot - tail`, `tot - tail < tot`, and `(tot - tail) + tail = tot`.

- **Original Paper:** Seyede Sahebeh Nabavi, Somayyeh Koohi, [arXiv:2611.40637](https://arxiv.org/abs/2611.40637)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`745cf68277370fa0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rna_cvar_vqe.py`](src/verify_rna_cvar_vqe.py), [`lean/RnaCvarVqe.lean`](lean/RnaCvarVqe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seyede Sahebeh Nabavi, Somayyeh Koohi ([arXiv:2611.40637](https://arxiv.org/abs/2611.40637), *Quantum Computing for RNA Secondary Structure Prediction: An Adaptive Layered CVaR-VQE Framework with Comprehensive Evaluation of Optimization Algorithms*) study Quantum Computing for RNA Secondary Structure Prediction: An Adaptive Layered CVaR-VQE Framework with Comprehensive Evaluation of Optimization Algorithms.

## Our Verified Contribution

1. **Universal CVaR Lower-Tail Sample Split proving retaining the lowest `1 <= tail` energy shots out of `tot` VQE measurements (`tail < tot`) discards `tot - tail` upper shots with `1 ≤ tot - tail`, `tot - tail < tot`, and `(tot - tail) + tail = tot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RNA-Folding Adaptive CVaR-VQE Tail-Sample Truncation Identity) (Python `0/0/0`, `745cf68277370fa0`):** exact-Q/integer verification.
