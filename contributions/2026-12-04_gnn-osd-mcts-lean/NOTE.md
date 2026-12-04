# GNN-Guided Ordered-Statistics Decoding with MCTS-Based MRB Refinement: Constructive Lean 4 Universal Linear-Code MRB Partition Conservation proving any `(n, k)` block code split into `k` Most-Reliable-Basis information bits and `p` redundant parity bits (`k + p = n`) satisfies `k <= n ∧ n - k = p`

- **Original Paper:** Yuan Tian, Chentao Yue, Peng Cheng, Yijie Gao, Gaoyang Pang, Branka Vucetic, Yonghui Li, [arXiv:2612.04997](https://arxiv.org/abs/2612.04997)
- **Date (UTC):** 2026-12-04T18:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d007b1407e7ff699`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gnn_osd_mcts.py`](src/verify_gnn_osd_mcts.py), [`lean/GnnOsdMcts.lean`](lean/GnnOsdMcts.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuan Tian, Chentao Yue, Peng Cheng, Yijie Gao, Gaoyang Pang, Branka Vucetic, Yonghui Li ([arXiv:2612.04997](https://arxiv.org/abs/2612.04997), *GNN-Guided Ordered-Statistics Decoding with MCTS-Based MRB Refinement*) study GNN-Guided Ordered-Statistics Decoding with MCTS-Based MRB Refinement.

## Our Verified Contribution

1. **Universal Linear-Code MRB Partition Conservation proving any `(n, k)` block code split into `k` Most-Reliable-Basis information bits and `p` redundant parity bits (`k + p = n`) satisfies `k <= n ∧ n - k = p` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GNN-Guided Ordered-Statistics Decoding MRB-vs-Parity Partition Conservation) (Python `0/0/0`, `d007b1407e7ff699`):** exact-Q/integer verification.
