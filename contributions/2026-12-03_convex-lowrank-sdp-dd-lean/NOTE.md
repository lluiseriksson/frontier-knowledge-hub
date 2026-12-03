# Unified Convex Low-Rank SDP: Constructive Lean 4 Universal 2x2 Diagonally-Dominant (DD) Cone Containment Inside the PSD Cone, Universal DD Schur-Determinant Nonnegativity & Zero-Axiom [] DD-QP Kernel

- **Original Paper:** Huikang Liu, Yicheng Huang, Yiheng Xiao, Dongdong Ge, Yinyu Ye, [arXiv:2612.03751](https://arxiv.org/abs/2612.03751)
- **Date (UTC):** 2026-12-03T14:18:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ad89ccc55426de7f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_convex_lowrank_sdp_dd.py`](src/verify_convex_lowrank_sdp_dd.py), [`lean/ConvexLowrankSdpDd.lean`](lean/ConvexLowrankSdpDd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huikang Liu, Yicheng Huang, Yiheng Xiao, Dongdong Ge, and Yinyu Ye ([arXiv:2612.03751](https://arxiv.org/abs/2612.03751), *A Unified Framework for Convex Low-Rank SDP*) introduce low-dimensional diagonal and diagonally dominant (DD-QP) inner-cone approximations achieving local linear convergence for large-scale SDP.

## Our Verified Contribution

1. **Universal 2x2 Diagonally-Dominant (DD) Cone Containment in PSD (`|b| <= a, |b| <= c -> a*x^2 + 2*b*x*y + c*y^2 >= 0` for ALL `x, y : Int`), Universal DD Determinant Nonnegativity (`a*c - b^2 >= 0`) & Zero-Axiom `[]` DD-QP Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the foundational DD ⊆ PSD cone inclusion.
2. **Exact-Q DD Matrix (`det = 17/8 > 0`) & Quadratic-Form Nonnegativity Audit (Python `0/0/0`):** certifies exact rational PSD enclosure.
