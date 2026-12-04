# U-MVP: Encode Locally, Decode Globally for Feed-Forward 3D Gaussian Splatting: Constructive Lean 4 Universal exact V-fold attention factorization `(v * n)^2 = v * (v * n^2)` proving per-view local encoding saves a strict factor `v` over full cross-view attention for every `v >= 2, n >= 1`

- **Original Paper:** Seungkwon Yang, Gyeongjin Kang, Hwasik Jeong, Byeongjin Kang, Hyeongbhin Cho, Eunbyung Park, [arXiv:2612.04098](https://arxiv.org/abs/2612.04098)
- **Date (UTC):** 2026-12-04T02:34:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`07363d769e26fa65`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_umvp_local_vs_global.py`](src/verify_umvp_local_vs_global.py), [`lean/UmvpLocalVsGlobal.lean`](lean/UmvpLocalVsGlobal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seungkwon Yang, Gyeongjin Kang, Hwasik Jeong, Byeongjin Kang, Hyeongbhin Cho, Eunbyung Park ([arXiv:2612.04098](https://arxiv.org/abs/2612.04098), *U-MVP: Encode Locally, Decode Globally for Feed-Forward 3D Gaussian Splatting*) study U-MVP: Encode Locally, Decode Globally for Feed-Forward 3D Gaussian Splatting.

## Our Verified Contribution

1. **Universal exact V-fold attention factorization `(v * n)^2 = v * (v * n^2)` proving per-view local encoding saves a strict factor `v` over full cross-view attention for every `v >= 2, n >= 1` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (U-MVP Local Per-View Encoding V-Fold Attention Savings vs Global Cross-View) (Python `0/0/0`, `07363d769e26fa65`):** exact-Q/integer verification.
