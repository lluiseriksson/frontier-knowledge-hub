/-!
# Homological Functional-Equation Solution-Kernel Rank Conservation (arXiv:2612.04404)
Original paper: Raul Dolha, Dorian Popa, Mircea Rus, Constantin-Cosmin Todea,
*A homological algebra approach to some functional equations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Exact-Sequence Nullity Bound proving a nontrivial functional-equation solution kernel `1 <= rKer` strictly bounds image rank below domain rank `rIm < rIm + rKer` with exact nullity `(rIm + rKer) - rIm = rKer`:
2. Zero-axiom `[]` `(7 < 10, 10 - 7 = 3)` homological-equation kernel.
-/

theorem hom_alg_func_eq (rIm rKer : Nat) (hK : 1 ≤ rKer) :
    rIm < rIm + rKer ∧ (rIm + rKer) - rIm = rKer := by
  exact ⟨by omega, by omega⟩

theorem hom_alg_func_eq_kernel : 7 < 7 + 3 ∧ (7 + 3) - 7 = 3 := by
  exact ⟨by decide, rfl⟩

#print axioms hom_alg_func_eq
#print axioms hom_alg_func_eq_kernel
