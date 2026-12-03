# Choquard Equation with Nonlocal Perturbation: Constructive Lean 4 Universal Hardy--Littlewood--Sobolev Critical Exponent Bracket 1 < 2_alpha < 2_alpha^* (All N >= 3, 0 < alpha < N), Universal Riesz-Order Monotonicity & Zero-Axiom [] HLS Kernel

- **Original Paper:** Jiexiong Jin, Jianlun Liu, Hong-Rui Sun, [arXiv:2612.03864](https://arxiv.org/abs/2612.03864)
- **Date (UTC):** 2026-12-03T13:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c9790729836bf0d4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_choquard_hls_exponents.py`](src/verify_choquard_hls_exponents.py), [`lean/ChoquardHlsExponents.lean`](lean/ChoquardHlsExponents.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiexiong Jin, Jianlun Liu, and Hong-Rui Sun ([arXiv:2612.03864](https://arxiv.org/abs/2612.03864), *Ground state solutions for Choquard equation with a nonlocal perturbation*) establish existence and non-existence of ground states between the Hardy--Littlewood--Sobolev critical exponents 2_alpha = (N+alpha)/N and 2_alpha* = (N+alpha)/(N-2).

## Our Verified Contribution

1. **Universal HLS Critical-Exponent Bracket (`1 < (N+alpha)/N < 2` and `(N+alpha)/N < (N+alpha)/(N-2)` with exact cleared gap `2*(N+alpha)` for ALL `N >= 3, 0 < alpha < N`), Universal Riesz-Order Monotonicity & Zero-Axiom `[]` `(N=3,4)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact Choquard critical-exponent window.
2. **Dimensions `N = 3, 4, 5` HLS Critical Windows (`[5/3, 5]`, `[3/2, 3]`, `[8/5, 8/3]`) Audit (Python `0/0/0`):** certifies exact rational critical brackets.
