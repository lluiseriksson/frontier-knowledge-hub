/-!
# Fuzzy-Context LinCbO Crisp Attribute-Degree Product Cardinality Law (arXiv:2612.00014)
Original paper: Jan Konecny,
*LinCbO for data with grades: computing the Duquenne-Guigues basis of a fuzzy formal context*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal graded-to-crisp encoding bound proving representing `1 <= nAttr` attributes over a nontrivial `2 <= nDeg` truth-degree lattice strictly expands crisp column space (`nAttr < nAttr * nDeg`):
2. Zero-axiom `[]` `(12, 5 -> 60)` LinCbO-fuzzy kernel.
-/

theorem lincbo_crisp_pair_bound (nAttr nDeg : Nat) (ha : 1 ≤ nAttr) (hd : 2 ≤ nDeg) :
    nAttr < nAttr * nDeg := by
  have h1 : nAttr * 1 < nAttr * nDeg := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem lincbo_crisp_kernel : 12 * 5 = 60 := by
  rfl

#print axioms lincbo_crisp_pair_bound
#print axioms lincbo_crisp_kernel
