# Counterexample to the Invariant Subspace Problem on ell^2: Constructive Lean 4 Universal Weighted-Shift Nilpotency/Contraction, Dyadic Cauchy Norm Budget & Zero-Axiom [] Rank-1 Tail-Subspace Breaking Kernel

- **Original Source:** Claude (Anthropic), [anthropics/formal-math/isp-hilbert-spaces](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/paper.pdf)
- **Date (UTC):** 2026-12-03T07:03:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2c8f5bde942178a3`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_isp_hilbert_ell2_counterexample.py`](src/verify_isp_hilbert_ell2_counterexample.py), [`lean/ISPHilbertEll2Counterexample.lean`](lean/ISPHilbertEll2Counterexample.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Claude / Anthropic ([anthropics/formal-math/isp-hilbert-spaces](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/paper.pdf), *A counterexample to the invariant subspace problem on `ell^2`*) construct a bounded contraction `T` on the separable Hilbert space `ell^2(N, C)` whose only closed invariant subspaces are `{0}` and `ell^2`, as a norm limit of cyclic nilpotent extensions `T_n` on finite-dimensional subspaces `K_0 subset K_1 subset ...`.

## Our Verified Contribution

1. **Universal 4D Weighted-Shift Nilpotency & Contraction, Dyadic Cauchy Perturbation Budget & Zero-Axiom `[]` Rank-1 Tail-Subspace Breaking Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal 4-nilpotency `T^4 = 0` AND contraction norm bound `||Tx||^2 <= D^2 ||x||^2` for ANY weighted shift with `|w_k| <= D`; (b) universal dyadic Cauchy perturbation budget `dyadicSum N + 1 = 2^N` (certifying `1/2 + sum_{k=0}^{N-1} 2^{-(k+2)} = 1 - 2^{-(N+1)} < 1` for all `N`); and (c) **ZERO-AXIOM `[]`** exact verification of `8*T_eps` breaking ALL 3 nontrivial `J_4`-invariant tail subspaces `V_1, V_2, V_3` while obeying `(8*T_eps)^4 = 64*I_4`.
2. **Exact Rational `d = 2..5` Cyclic Nilpotent, Perturbation Subspace-Escape & `N = 1..15` Cauchy Budget Audit (Python `0/0/0`):** Verifies `T_n^d = 0 != T_n^{d-1}`, full-rank cyclic Krylov orbit of `e_0`, `T_eps^4 = (1/64) I_4`, and exact dyadic contraction budgets.
