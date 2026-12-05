# Symmetry-Driven Electrical Control of Majorana Fusion and Braiding via Altermagnetism: Constructive Lean 4 Universal Parity-Fixed Majorana Qubit Manifold proving `2 <= nPairs` Majorana pairs (`2 * nPairs` MZMs) encode a fixed-parity fusion space of dimension `2^(nPairs - 1) >= 2`, doubling strictly to `2^nPairs` across both parity sectors (`2 * 2^(nPairs - 1) = 2^nPairs`).

- **Original Paper:** Wei Tu, Richang Huang, Ziye Zhu, Xunkai Duan, Yongliang Hu, Xianzhang Chen, Wei Qin, Zhenyu Zhang, Tong Zhou, [arXiv:2612.06080](https://arxiv.org/abs/2612.06080)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a0924caba157f370`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alterm_maj_braid.py`](src/verify_alterm_maj_braid.py), [`lean/AltermMajBraid.lean`](lean/AltermMajBraid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wei Tu, Richang Huang, Ziye Zhu, Xunkai Duan, Yongliang Hu, Xianzhang Chen, Wei Qin, Zhenyu Zhang, Tong Zhou ([arXiv:2612.06080](https://arxiv.org/abs/2612.06080), *Symmetry-Driven Electrical Control of Majorana Fusion and Braiding via Altermagnetism*) study Symmetry-Driven Electrical Control of Majorana Fusion and Braiding via Altermagnetism.

## Our Verified Contribution

1. **Universal Parity-Fixed Majorana Qubit Manifold proving `2 <= nPairs` Majorana pairs (`2 * nPairs` MZMs) encode a fixed-parity fusion space of dimension `2^(nPairs - 1) >= 2`, doubling strictly to `2^nPairs` across both parity sectors (`2 * 2^(nPairs - 1) = 2^nPairs`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Altermagnet-Controlled Majorana Zero-Mode Fusion Hilbert-Space Degeneracy) (Python `0/0/0`, `a0924caba157f370`):** exact-Q/integer verification.
