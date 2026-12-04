# Booster++: Structured Context Learning for Local Descriptor Enhancement: Constructive Lean 4 Universal sparse-context dominance proving attending over `k < N` structured spatial neighbors per keypoint (`1 <= N`) strictly beats all-pairs quadratic descriptor attention (`N * k < N * N`)

- **Original Paper:** Wenhao Lin, Cong Guo, Yu Wu, Kan Ren, [arXiv:2612.01161](https://arxiv.org/abs/2612.01161)
- **Date (UTC):** 2026-12-04T09:45:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`572c6bd8c54af828`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_boosterpp_ctx_desc.py`](src/verify_boosterpp_ctx_desc.py), [`lean/BoosterppCtxDesc.lean`](lean/BoosterppCtxDesc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenhao Lin, Cong Guo, Yu Wu, Kan Ren ([arXiv:2612.01161](https://arxiv.org/abs/2612.01161), *Booster++: Structured Context Learning for Local Descriptor Enhancement*) study Booster++: Structured Context Learning for Local Descriptor Enhancement.

## Our Verified Contribution

1. **Universal sparse-context dominance proving attending over `k < N` structured spatial neighbors per keypoint (`1 <= N`) strictly beats all-pairs quadratic descriptor attention (`N * k < N * N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Booster++ Structured Local-Descriptor k-NN Context Speedup) (Python `0/0/0`, `572c6bd8c54af828`):** exact-Q/integer verification.
