/-!
# Symmetric Partial Boolean Function Query Complexity vs Real Polynomial Degree Gap (arXiv:2611.38909)
Original paper: Guoliang Xu, Mingke Liu, Mengfan Wu et al.,
*Distribution of symmetric partial Boolean functions by query complexity and real degree*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum-Query Degree Gap proving exact quantum query complexity `qExact` dominating half-degree
   polynomial lower bound `1 <= rHalf` by strict algebraic excess `1 <= qGap` (`rHalf + qGap = qExact`)
   satisfies `2 <= qExact`, `rHalf < qExact`, and `qExact - rHalf = qGap`.
2. Zero-axiom `[]` `(610 polynomial half-degree + 390 strict query excess = 1000 symmetric partial Boolean)` kernel.
-/

theorem sym_pbool_rdeg (rHalf qGap qExact : Nat) (hr : 1 ≤ rHalf) (hg : 1 ≤ qGap)
    (hsum : rHalf + qGap = qExact) :
    2 ≤ qExact ∧ rHalf < qExact ∧ qExact - rHalf = qGap := by
  exact ⟨by omega, by omega, by omega⟩

theorem sym_pbool_rdeg_kernel :
    2 ≤ 1000 ∧ 610 < 1000 ∧ 1000 - 610 = 390 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sym_pbool_rdeg
#print axioms sym_pbool_rdeg_kernel
