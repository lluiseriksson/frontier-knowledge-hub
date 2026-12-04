# Bayesian Graphical Memory for Active Evidence Retrieval in Large Language Models: Constructive Lean 4 Universal Bayesian update order-invariance proving retrieving two conditionally independent evidence nodes `e1, e2` from graphical memory yields identical posterior log-odds regardless of retrieval order (`(p + e1) + e2 = (p + e2) + e1`)

- **Original Paper:** Haowen Wan, Wenqing Zhou, Zhaoyang Li, Qianqian Yang, [arXiv:2612.01614](https://arxiv.org/abs/2612.01614)
- **Date (UTC):** 2026-12-04T09:45:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8b7baf51cd93aef1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bayes_graph_mem.py`](src/verify_bayes_graph_mem.py), [`lean/BayesGraphMem.lean`](lean/BayesGraphMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haowen Wan, Wenqing Zhou, Zhaoyang Li, Qianqian Yang ([arXiv:2612.01614](https://arxiv.org/abs/2612.01614), *Bayesian Graphical Memory for Active Evidence Retrieval in Large Language Models*) study Bayesian Graphical Memory for Active Evidence Retrieval in Large Language Models.

## Our Verified Contribution

1. **Universal Bayesian update order-invariance proving retrieving two conditionally independent evidence nodes `e1, e2` from graphical memory yields identical posterior log-odds regardless of retrieval order (`(p + e1) + e2 = (p + e2) + e1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bayesian Graphical-Memory Sequential Log-Odds Commutativity) (Python `0/0/0`, `8b7baf51cd93aef1`):** exact-Q/integer verification.
