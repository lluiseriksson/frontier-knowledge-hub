# MAB-Sparse: Accelerating MLLM Prefill via Modality-Aware Balanced N:M Activation Sparsity: Constructive Lean 4 Universal balanced `N:M` sparsity identity proving retaining `N <= M` nonzeros across `B` activation groups eliminates exact `(M - N) * B` multiply-accumulate operations during MLLM prefill

- **Original Paper:** Yaoxin Yang, Peng Ye, Maosen Zhao, Chenyu Huang, Xudong Tan, Jia Hao, [arXiv:2612.03406](https://arxiv.org/abs/2612.03406)
- **Date (UTC):** 2026-12-04T04:51:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`003af1abec527a69`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mab_sparse_nm_act.py`](src/verify_mab_sparse_nm_act.py), [`lean/MabSparseNmAct.lean`](lean/MabSparseNmAct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yaoxin Yang, Peng Ye, Maosen Zhao, Chenyu Huang, Xudong Tan, Jia Hao ([arXiv:2612.03406](https://arxiv.org/abs/2612.03406), *MAB-Sparse: Accelerating MLLM Prefill via Modality-Aware Balanced N:M Activation Sparsity*) study MAB-Sparse: Accelerating MLLM Prefill via Modality-Aware Balanced N:M Activation Sparsity.

## Our Verified Contribution

1. **Universal balanced `N:M` sparsity identity proving retaining `N <= M` nonzeros across `B` activation groups eliminates exact `(M - N) * B` multiply-accumulate operations during MLLM prefill (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MAB-Sparse Modality-Aware Balanced N:M Activation-Sparsity Pruning Identity) (Python `0/0/0`, `003af1abec527a69`):** exact-Q/integer verification.
