# On Frobenius Rigidity for Motivic Cohomology (arXiv:2608.27834)

- **Author:** Thomas H. Geisser (Rikkyo University)
- **Core Results:**
  - **Motivic & Étale Rigidity Dichotomy (`Section 1`):** For smooth proper `X / k` and an algebraically closed extension `K / k`, motivic cohomology `H^i_M(X_K, Z/m(n))` is independent of `K` for ALL `m` via Suslin rigidity, whereas étale motivic cohomology `H^i_et(X_K, Z/m(n))` is `K`-independent away from `p = char(k)` yet `K`-dependent and potentially infinite at `m = p` (except `n = 0, dim X`).
  - **Frobenius-Invariant Weil-Étale Rigidity (`Main Theorem 1.1`):** Taking the Frobenius fibre `H^i_W(X_K, Z/m(n)) = H^i(fib(F - 1: R Gamma_et(X_K, Z/m(n)) -> R Gamma_et(X_K, Z/m(n))))` for `X / F_q` kills all `K`-dependence even at `p`, making `H^i_W(X_K, Z/m(n))` finite and independent of `K` for ALL `i, n >= 0`, `m >= 1` (and integrally for `n = 0, 1`).
- **Verification:** `verify_geisser_frobenius_rigidity.py` + `GeisserFrobeniusRigidity.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).