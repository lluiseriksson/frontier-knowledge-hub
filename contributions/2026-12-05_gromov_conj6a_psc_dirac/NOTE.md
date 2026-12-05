# Nonexistence of Complete Metrics with Uniformly Positive Scalar Curvature (arXiv:2609.10442)

- **Author:** Tsz-Kiu Aaron Chow (HKUST)
- **Core Results:**
  - **Proof of Gromov's Conjecture 6a (`Theorem thm:main`):** Let `X^n` (`n = 2k >= 2`) be a connected oriented even-dimensional manifold whose universal cover is spin, `X^o \subset X` open with compact complement, and `X_i^o \subset X^o` compact sets escaping every compact set. If either `(K)` infinite relative `K`-area holds along `X_i^o`, or `(H)` there exist `h_i \in H^2(X^o, X^o \setminus X_i^o; R)` with `h_i^k != 0` whose pullback to `\tilde{X}^o` vanishes, then `X` admits NO complete Riemannian metric with `Scal >= sigma > 0`.
  - **Method:** Localizes to compact domains `M_i \subset X^o` with `dist(C_i, dM_i) -> \infty`, builds Bass-Serre common spin covers identifying twisting data outside `C_i` (`Appendix app:common-cover`), and contradicts nonvanishing characteristic integrals via a relative twisted Dirac vanishing theorem combining heat-kernel estimates and long-neck estimates.
- **Verification:** `verify_gromov_conj6a_psc_dirac.py` + `GromovConj6aPscDirac.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).