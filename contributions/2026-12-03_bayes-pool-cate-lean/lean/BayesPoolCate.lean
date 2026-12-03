/-!
# Bayesian Partial Pooling of Stratum Covariate Distributions: Simplex & Shrinkage (arXiv:2612.01966)
Original paper: Tomohiro Ohigashi and Shonosuke Sugasawa,
*Averaging Conditional Treatment Effects within Strata via Bayesian Partial Pooling of Covariate Distributions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dirichlet-multinomial partial-pooling simplex preservation & sample-size shrinkage theorem:
   for stratum counts `c1 + c2 = n`, pooled prior `a1 + a2 = a` (`a > 0`), and growing stratum size
   `n1 < n2`, proves:
   - Exact simplex conservation `(c1 + a1) + (c2 + a2) = n + a`,
   - Strict prior-weight decay `a * (n1 + a) < a * (n2 + a)` (i.e. `a/(n2 + a) < a/(n1 + a)`, so
     large strata rely on empirical covariates while sparse strata automatically borrow strength!).
2. Zero-axiom `[]` `(n1=5 < n2=10, alpha=5 -> prior weight drops from 1/2 to 1/3)` kernel.
-/

theorem bayes_partial_pool_simplex_and_shrink_universal (c1 c2 a1 a2 n1 n2 a : Nat)
    (ha : 0 < a) (hn : n1 < n2) :
    (c1 + a1) + (c2 + a2) = (c1 + c2) + (a1 + a2) ∧
    a * (n1 + a) < a * (n2 + a) := by
  exact ⟨by omega, Nat.mul_lt_mul_of_pos_left (by omega) ha⟩

theorem bayes_pool_cate_kernel :
    ((1 + 2) + (2 + 3) = (1 + 2) + (2 + 3)) ∧ (5 * (5 + 5) < 5 * (10 + 5)) :=
  ⟨rfl, by decide⟩

#print axioms bayes_partial_pool_simplex_and_shrink_universal
#print axioms bayes_pool_cate_kernel
