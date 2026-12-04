# Benchmarking Graph Self-Supervised Learning for Node-Level Tasks: Insights and a Strong Baseline: Constructive Lean 4 Universal semi-supervised graph partition proving labeled plus self-supervised unlabeled nodes (`nLab + nUnlab = nNodes`) bounds supervised subset (`nLab <= nNodes`) and fixes `nUnlab = nNodes - nLab`

- **Original Paper:** Dmitry Eremeev, Gleb Bazhenov, Oleg Platonov, Artem Babenko, Liudmila Prokhorenkova, [arXiv:2612.02140](https://arxiv.org/abs/2612.02140)
- **Date (UTC):** 2026-12-04T09:44:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5f4a181a9fddad4c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_graph_ssl_node.py`](src/verify_graph_ssl_node.py), [`lean/GraphSslNode.lean`](lean/GraphSslNode.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dmitry Eremeev, Gleb Bazhenov, Oleg Platonov, Artem Babenko, Liudmila Prokhorenkova ([arXiv:2612.02140](https://arxiv.org/abs/2612.02140), *Benchmarking Graph Self-Supervised Learning for Node-Level Tasks: Insights and a Strong Baseline*) study Benchmarking Graph Self-Supervised Learning for Node-Level Tasks: Insights and a Strong Baseline.

## Our Verified Contribution

1. **Universal semi-supervised graph partition proving labeled plus self-supervised unlabeled nodes (`nLab + nUnlab = nNodes`) bounds supervised subset (`nLab <= nNodes`) and fixes `nUnlab = nNodes - nLab` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Node-Level Graph Self-Supervised Learning Labeled-Unlabeled Partition) (Python `0/0/0`, `5f4a181a9fddad4c`):** exact-Q/integer verification.
