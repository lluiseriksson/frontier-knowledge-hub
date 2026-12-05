# Uniform Finite Exponent Bounds for Nil `K`-Groups of Finite Groups (arXiv:2609.13908)

- **Authors:** T. Chinburg, G. Pappas, M. J. Taylor (with Appendix by M. Morrow)
- **Core Results:**
  - **Finite Exponent & Infinite Direct Sum Structure (`Thms ZresultIntro, thm:Countable, cor2_Intro`):** Proves `NK_n(Z[G])` has finite exponent dividing a power of `|G|` for every finite group `G` and `n >= 0`, so `NK_n(Z[G]) ~= oplus_infty H` for a finite abelian group `H`, and every `K_n(Z[Gamma])` for virtually cyclic `Gamma` splits as `Lambda (+) (oplus_infty T)`.
  - **Explicit Cyclic & Sylow Annihilators (`Thms thm:general, pcyclicIntro, thmexpo`):** Shows `p^{(n+3)m + 4 + a(p,n)}` annihilates `NK_n(R[C_{p^m}])` with `a(p, n) = 0` whenever `p >= 3 + n/2`, and bounds `NK_n(R[G])` by `Prod e(G_p)^{n+3} |G_p| p^{a(p,n)+3}` via trace methods, pro-cdh descent, and the `p`-adic Beilinson fiber square.
- **Verification:** `verify_nil_k_finite_groups_exponent.py` + `NilKFiniteGroupsExponent.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
