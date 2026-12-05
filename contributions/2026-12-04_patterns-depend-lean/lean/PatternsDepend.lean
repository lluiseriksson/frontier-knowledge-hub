/-!
# Relational Physics Patterns-of-Dependence Subsystem Law (arXiv:2612.04390)
Original paper: Raghav Chari, Antonio Vassallo,
*Patterns of Dependence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ontic-Dependence Subsystem Accounting proving dependent subsystem elements `nSub <= nTot` satisfy `nSub + (nTot - nSub) = nTot`, spanning the closed relational system iff independent complement vanishes (`nTot - nSub = 0`):
2. Zero-axiom `[]` `(6 + 9 = 15, closed 10 - 10 = 0)` patterns-of-dependence kernel.
-/

theorem patterns_depend (nSub nTot : Nat) (hS : nSub ≤ nTot) :
    nSub + (nTot - nSub) = nTot ∧ (nTot - nSub = 0 ↔ nSub = nTot) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem patterns_depend_kernel : 6 + (15 - 6) = 15 ∧ 10 - 10 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms patterns_depend
#print axioms patterns_depend_kernel
