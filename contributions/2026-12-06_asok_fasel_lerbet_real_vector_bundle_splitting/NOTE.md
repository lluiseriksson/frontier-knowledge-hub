# Aravind Asok, Jean Fasel & Samuel Lerbet (arXiv:2511.15616) — Splitting Vector Bundles over Real Algebraic Varieties

- **Source:** [arXiv:2511.15616](https://arxiv.org/abs/2511.15616) (`corank1splittingoverR14Aug2025.tex`)
- **Authors:** Aravind Asok (USC), Jean Fasel (Institut Fourier, Grenoble), Samuel Lerbet (ENS Paris)
- **Domain:** Motivic Homotopy Theory, Real Algebraic Geometry & Vector Bundles

## Core Results

1. **Failure of Topological-Plus-Chern Splitting in Corank 1 (`thm:realthreefolds`, `thm:main2`):**
   Over an algebraically closed field ($\mathrm{char}=0$), Murthy's theorem (corank $0$) and the corank-$1$ theorem show vanishing of $c_{d-1}(\mathscr{E}) \in \mathrm{CH}^{d-1}(X)$ suffices to split off $\mathscr{O}_X$. Over $\mathbb{R}$, Asok, Fasel, and Lerbet refute the naive real analogue on an explicit affine open $U \subset \mathbb{P}^3_{\mathbb{R}}$ with $U(\mathbb{R}) = \mathbb{P}^3(\mathbb{R})$ by constructing rank-$2$ bundles $\mathscr{E}$ with $\det(\mathscr{E}) \cong \mathscr{O}_U$ and topologically trivial real realization $\mathscr{E}(\mathbb{R}) \simeq \mathbb{P}^3(\mathbb{R}) \times \mathbb{R}^2$ such that:
   - either $c_2(\mathscr{E}) = 0$ in $\mathrm{CH}^2(U)$ yet the Euler class $e(\mathscr{E}) \neq 0 \in \widetilde{\mathrm{CH}}^2(U)$, or
   - even $e(\mathscr{E}) = 0$ yet $\mathscr{E}$ remains algebraically indecomposable!
2. **Positive Corank-1 Splitting Theorems (`thm:norealpoints`, `thm:nocompactcomponent`):**
   - If $d \ge 3$ and $X(\mathbb{R}) = \emptyset$ (more generally $H^{\ge d-1}(X(\mathbb{R}); \mathbb{Z}[L]) = 0$), a rank-$(d-1)$ bundle splits off $\mathscr{O}_X$ iff $c_{d-1}(\mathscr{E}) = 0$.
   - If $X(\mathbb{R})$ has no compact connected component, a rank-$(d-1)$ bundle splits off $\mathscr{O}_X$ iff its Chow–Witt Euler class $e(\mathscr{E}) \in \widetilde{\mathrm{CH}}^{d-1}(X, \det^\vee)$ vanishes.

## Verification Summary

- `verify_asok_fasel_lerbet_real_vector_bundle_splitting.py`: Exact integer/rational (`Fraction`) checks on $\mathbb{P}^3(\mathbb{R})$ cohomological invariants, Borel–Hirzebruch Pontryagin-Chern relations $p_1(E_{\mathbb{R}}) = c_1(E_{\mathbb{C}})^2 - 2 c_2(E_{\mathbb{C}})$ and mod-$2$ Stiefel–Whitney $w_2(E) \equiv c_1(E) \pmod 2$, Chow vs Chow–Witt $I^2(\mathbb{R})$ quadratic form rank/signature gaps (`signature(I^n(R)) = 2^n Z`), and positive splitting dimension bounds ($r = d-1 \ge 2$ vs topological stable range).
- `AsokFaselLerbetRealVectorBundleSplitting.lean`: 20 Lean 4.36.0 theorems formalizing corank-$0$ vs corank-$1$ rank relations $r = d - 1$, $d \ge 3$ threefold cohomology cutoffs, Bott $BSO(2) = K(\mathbb{Z}, 2)$ dimension parities, and Grothendieck–Witt rank/signature congruences (zero bad axioms, zero `omega`).
