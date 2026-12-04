# NativeFOA: Representation, Editing, and Benchmarking for Spatial Audio: Constructive Lean 4 Universal FOA spatial-channel capacity theorem (`N > 0` samples/channel, `(L+1)² = 4` for `L = 1`)

- **Original Paper:** Zining Liang, Junjie Shi, Runbang Wang, Shlomo Dubnov, Xuzhou Ye, Qiuqiang Kong, [arXiv:2612.03408](https://arxiv.org/abs/2612.03408)
- **Date (UTC):** 2026-12-04T02:33:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`137dfee791925877`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nativefoa_4ch.py`](src/verify_nativefoa_4ch.py), [`lean/Nativefoa4ch.lean`](lean/Nativefoa4ch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zining Liang, Junjie Shi, Runbang Wang, Shlomo Dubnov, Xuzhou Ye, Qiuqiang Kong ([arXiv:2612.03408](https://arxiv.org/abs/2612.03408), *NativeFOA: Representation, Editing, and Benchmarking for Spatial Audio*) study NativeFOA: Representation, Editing, and Benchmarking for Spatial Audio.

## Our Verified Contribution

1. **Universal FOA spatial-channel capacity theorem (`N > 0` samples/channel, `(L+1)² = 4` for `L = 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`NativeFOA` First-Order Ambisonics Spatial Audio: `4`-Channel `(W, X, Y, Z)` Scaling) (Python `0/0/0`, `137dfee791925877`):** exact-Q/integer verification.
