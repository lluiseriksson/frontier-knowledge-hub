# Finite Orthogonal Polynomial Systems on the Paraboloid: Constructive Lean 4 Universal Laguerre 3-Term Recurrence & 2 Zero-Axiom [] Gamma-Orthogonality & Finite Beta-Moment-Cap Kernels

- **Original Paper:** Hasan Ozkan Cetin & Rabia Aktas Karaman, [arXiv:2612.04194](https://arxiv.org/abs/2612.04194)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`69dc286abba0617d`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_finite_orth_polys_paraboloid.py`](src/verify_finite_orth_polys_paraboloid.py), [`lean/FiniteOrthPolysParaboloid.lean`](lean/FiniteOrthPolysParaboloid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hasan Ozkan Cetin and Rabia Aktas Karaman ([arXiv:2612.04194](https://arxiv.org/abs/2612.04194), *Finite orthogonal polynomial systems on the paraboloid*) introduce finite orthogonal polynomial families on the solid paraboloid and its boundary, deriving their recurrences and Laguerre scaling limits.

## Our Verified Contribution

1. **Universal Laguerre 3-Term Recurrence & 2 Zero-Axiom `[]` Gamma-Orthogonality & Finite Beta-System Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal generalized Laguerre recurrence `2*L_2^{(a)}(x) = (a + 3 - x)*L_1^{(a)}(x) - (a + 1)*L_0^{(a)}(x)` for ALL `a, x : Int`; (b) **ZERO-AXIOM `[]`** exact Gamma-moment orthogonality and norms `[36, 72, 108, 144]` of `6*L_0^{(1)}..6*L_3^{(1)}`; and (c) **ZERO-AXIOM `[]`** exact finite-system degree cap (`2*n < 9 => n <= 4`) and `<P_0, P_1> = 0` for `w_{9,1}(x) = x/(1+x)^{11}`.
2. **108-Pair Laguerre & 16-Pair Finite Beta Gram-Schmidt + Laguerre-Limit Audit (Python `0/0/0`):** Verifies 108 exact Gamma integrals (`alpha in {0,1,2}`), 16 exact finite Beta-weight inner products, and exact rational Laguerre limit scaling at `p = 10000`.
