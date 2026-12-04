# Supervised Hebbian Class Networks: Regression Without Backpropagation: Constructive Lean 4 Universal local-learning memory dominance proving updating one layer locally (`1 <= M` activation memory) uses strictly less peak memory than caching all `2 <= L` layers for global backpropagation (`M < L * M`)

- **Original Paper:** John Loverich, [arXiv:2612.01030](https://arxiv.org/abs/2612.01030)
- **Date (UTC):** 2026-12-04T12:05:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`579f904d737e52fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hebbian_nobp_mem.py`](src/verify_hebbian_nobp_mem.py), [`lean/HebbianNobpMem.lean`](lean/HebbianNobpMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

John Loverich ([arXiv:2612.01030](https://arxiv.org/abs/2612.01030), *Supervised Hebbian Class Networks: Regression Without Backpropagation*) study Supervised Hebbian Class Networks: Regression Without Backpropagation.

## Our Verified Contribution

1. **Universal local-learning memory dominance proving updating one layer locally (`1 <= M` activation memory) uses strictly less peak memory than caching all `2 <= L` layers for global backpropagation (`M < L * M`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Supervised Hebbian Backprop-Free Activation-Memory Dominance) (Python `0/0/0`, `579f904d737e52fe`):** exact-Q/integer verification.
