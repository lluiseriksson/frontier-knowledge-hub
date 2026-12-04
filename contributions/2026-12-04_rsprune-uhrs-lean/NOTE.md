# RSPrune: Removal-Sensitivity-Guided Visual Token Pruning for Ultra-High-Resolution Remote Sensing MLLMs: Constructive Lean 4 Universal UHRS Multi-Tile Token Savings proving retaining `kKeep < nUhrs` sensitivity-selected tokens per tile across `tiles >= 1` satellite tiles strictly slashes MLLM token budget `tiles * kKeep < tiles * nUhrs` by exact `tiles * (nUhrs - kKeep)`

- **Original Paper:** Sihang Zhao, Chengjie Jiang, Jing Li, Yunqi Zhou, Jiafeng Yan, Jonathan Li, [arXiv:2612.06109](https://arxiv.org/abs/2612.06109)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b93b750110545ea3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rsprune_uhrs.py`](src/verify_rsprune_uhrs.py), [`lean/RspruneUhrs.lean`](lean/RspruneUhrs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sihang Zhao, Chengjie Jiang, Jing Li, Yunqi Zhou, Jiafeng Yan, Jonathan Li ([arXiv:2612.06109](https://arxiv.org/abs/2612.06109), *RSPrune: Removal-Sensitivity-Guided Visual Token Pruning for Ultra-High-Resolution Remote Sensing MLLMs*) study RSPrune: Removal-Sensitivity-Guided Visual Token Pruning for Ultra-High-Resolution Remote Sensing MLLMs.

## Our Verified Contribution

1. **Universal UHRS Multi-Tile Token Savings proving retaining `kKeep < nUhrs` sensitivity-selected tokens per tile across `tiles >= 1` satellite tiles strictly slashes MLLM token budget `tiles * kKeep < tiles * nUhrs` by exact `tiles * (nUhrs - kKeep)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RSPrune Ultra-High-Resolution Remote-Sensing Visual-Token Pruning Savings) (Python `0/0/0`, `b93b750110545ea3`):** exact-Q/integer verification.
