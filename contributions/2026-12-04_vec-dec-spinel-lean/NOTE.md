# Limits of spin-alignment-based entanglement certification in vector-current decays: Constructive Lean 4 Universal Spin-Alignment Contrast Identity proving diagonal spin-density element `rho00` and unpolarized baseline `unpol` satisfy `min rho00 unpol + Int.natAbs ((rho00 : Int) - (unpol : Int)) = max rho00 unpol`, collapsing to unpolarized decay iff `rho00 = unpol`.

- **Original Paper:** Chunyang Chen, Yuhao Peng, [arXiv:2612.04428](https://arxiv.org/abs/2612.04428)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`324bec2c2929464e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vec_dec_spinel.py`](src/verify_vec_dec_spinel.py), [`lean/VecDecSpinel.lean`](lean/VecDecSpinel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chunyang Chen, Yuhao Peng ([arXiv:2612.04428](https://arxiv.org/abs/2612.04428), *Limits of spin-alignment-based entanglement certification in vector-current decays*) study Limits of spin-alignment-based entanglement certification in vector-current decays.

## Our Verified Contribution

1. **Universal Spin-Alignment Contrast Identity proving diagonal spin-density element `rho00` and unpolarized baseline `unpol` satisfy `min rho00 unpol + Int.natAbs ((rho00 : Int) - (unpol : Int)) = max rho00 unpol`, collapsing to unpolarized decay iff `rho00 = unpol`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Vector-Meson Decay Spin-Alignment Deviation from Unpolarized 1/3 Limit) (Python `0/0/0`, `324bec2c2929464e`):** exact-Q/integer verification.
