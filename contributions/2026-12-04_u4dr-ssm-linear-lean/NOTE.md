# Unified 4D Reconstructor: Feed-Forward Dynamic Scene Reconstruction from Monocular Video with State Space Models: Constructive Lean 4 Universal linear-SSM video speedup proving whenever video frame count exceeds fixed SSM state width (`s < T`, `1 <= T`), linear-time state-space mixing `T * s` strictly beats quadratic frame-to-frame attention `T * T` (`T * s < T * T`)

- **Original Paper:** Masahiro Ogawa, Qi An, Atsushi Yamashita, [arXiv:2612.01487](https://arxiv.org/abs/2612.01487)
- **Date (UTC):** 2026-12-04T09:45:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8bfe1ea806e372ec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_u4dr_ssm_linear.py`](src/verify_u4dr_ssm_linear.py), [`lean/U4drSsmLinear.lean`](lean/U4drSsmLinear.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Masahiro Ogawa, Qi An, Atsushi Yamashita ([arXiv:2612.01487](https://arxiv.org/abs/2612.01487), *Unified 4D Reconstructor: Feed-Forward Dynamic Scene Reconstruction from Monocular Video with State Space Models*) study Unified 4D Reconstructor: Feed-Forward Dynamic Scene Reconstruction from Monocular Video with State Space Models.

## Our Verified Contribution

1. **Universal linear-SSM video speedup proving whenever video frame count exceeds fixed SSM state width (`s < T`, `1 <= T`), linear-time state-space mixing `T * s` strictly beats quadratic frame-to-frame attention `T * T` (`T * s < T * T`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Unified 4D-Reconstructor Linear-SSM vs Quadratic-Attention Dominance) (Python `0/0/0`, `8bfe1ea806e372ec`):** exact-Q/integer verification.
