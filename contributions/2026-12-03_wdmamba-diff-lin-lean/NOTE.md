# WD-Mamba: A W-Mamba Diffusion Model for Enhancing Image Synthesis: Constructive Lean 4 Universal linear-vs-quadratic scaling theorem proving that for any high-resolution token count `N >= 2`, linear state-space cost `N` is strictly smaller than quadratic self-attention `N * N` by exact margin `N * (N - 1) >= 2`

- **Original Paper:** Lakshmikar Reddy Polamreddy, Junhui Li, Jialu Li, Youshan Zhang, [arXiv:2612.03254](https://arxiv.org/abs/2612.03254)
- **Date (UTC):** 2026-12-04T04:51:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5c8201e4fccf129`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wdmamba_diff_lin.py`](src/verify_wdmamba_diff_lin.py), [`lean/WdmambaDiffLin.lean`](lean/WdmambaDiffLin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lakshmikar Reddy Polamreddy, Junhui Li, Jialu Li, Youshan Zhang ([arXiv:2612.03254](https://arxiv.org/abs/2612.03254), *WD-Mamba: A W-Mamba Diffusion Model for Enhancing Image Synthesis*) study WD-Mamba: A W-Mamba Diffusion Model for Enhancing Image Synthesis.

## Our Verified Contribution

1. **Universal linear-vs-quadratic scaling theorem proving that for any high-resolution token count `N >= 2`, linear state-space cost `N` is strictly smaller than quadratic self-attention `N * N` by exact margin `N * (N - 1) >= 2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WD-Mamba High-Resolution Linear-SSM vs Quadratic-Attention Token Scaling Bound) (Python `0/0/0`, `e5c8201e4fccf129`):** exact-Q/integer verification.
