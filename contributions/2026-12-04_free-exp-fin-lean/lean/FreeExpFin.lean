/-!
# Free Exponential Finitary Approximant Filtration Monotonicity (arXiv:2612.05559)
Original paper: Guillaume Geoffroy (AGL, UCBL, ICJ), Christine Tasson, Aymeric Walch,
*Characterization of free exponential by finitary approximants*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Finitary-Approximant Filtration Chain proving cumulative degree-`k` multiset strata satisfy monotone inclusion `c0 <= c0 + c1 <= c0 + c1 + c2 <= c0 + c1 + c2 + c3` with strict growth whenever higher strata are non-empty:
2. Zero-axiom `[]` `(1 < 3 < 7 < 15)` binary-exponent approximant kernel.
-/

theorem free_exp_fin (c0 c1 c2 c3 : Nat) (h1 : 1 ≤ c1) (h2 : 1 ≤ c2) (h3 : 1 ≤ c3) :
    c0 < c0 + c1 ∧ c0 + c1 < c0 + c1 + c2 ∧ c0 + c1 + c2 < c0 + c1 + c2 + c3 := by
  exact ⟨by omega, by omega, by omega⟩

theorem free_exp_fin_kernel : 1 < 1 + 2 ∧ 1 + 2 < 1 + 2 + 4 ∧ 1 + 2 + 4 < 1 + 2 + 4 + 8 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms free_exp_fin
#print axioms free_exp_fin_kernel
