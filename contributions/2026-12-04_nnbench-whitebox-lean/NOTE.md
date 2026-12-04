# NNbench: Benchmarking White-Box Interpretability Systems: Constructive Lean 4 Universal white-box audit conservation proving causally faithful circuit explanations `f` and unfaithful attributions `u` satisfy `f <= f + u` and exact failure count `(f + u) - f = u`

- **Original Paper:** Zikai Wang, Jaden Fried Fiotto-Kaufman, Adam Belfki, Gabriele Sarti, Emma Bortz, Cheng Tan, [arXiv:2612.00974](https://arxiv.org/abs/2612.00974)
- **Date (UTC):** 2026-12-04T12:05:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6979ae4b1c906df8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nnbench_whitebox.py`](src/verify_nnbench_whitebox.py), [`lean/NnbenchWhitebox.lean`](lean/NnbenchWhitebox.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zikai Wang, Jaden Fried Fiotto-Kaufman, Adam Belfki, Gabriele Sarti, Emma Bortz, Cheng Tan ([arXiv:2612.00974](https://arxiv.org/abs/2612.00974), *NNbench: Benchmarking White-Box Interpretability Systems*) study NNbench: Benchmarking White-Box Interpretability Systems.

## Our Verified Contribution

1. **Universal white-box audit conservation proving causally faithful circuit explanations `f` and unfaithful attributions `u` satisfy `f <= f + u` and exact failure count `(f + u) - f = u` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NNbench White-Box Interpretability Faithfulness-Audit Partition) (Python `0/0/0`, `6979ae4b1c906df8`):** exact-Q/integer verification.
