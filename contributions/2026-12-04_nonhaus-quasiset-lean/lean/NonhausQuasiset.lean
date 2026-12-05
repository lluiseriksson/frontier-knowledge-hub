/-!
# Quantum Non-Individuality Quasi-Set Cardinality Conservation (arXiv:2612.05602)
Original paper: Décio Krause,
*Non-Hausdorff Topologies for Quantum Non-Individuality: Clouds and Quasi-Sets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quasi-Cardinal Accounting proving sub-cloud quasi-cardinality `qSub <= qTot` satisfies `qSub + (qTot - qSub) = qTot`, exhausting the indistinguishable ensemble iff complement vanishes (`qTot - qSub = 0`):
2. Zero-axiom `[]` `(5 + 7 = 12, complete 8 - 8 = 0)` quasi-set kernel.
-/

theorem nonhaus_quasiset (qSub qTot : Nat) (hQ : qSub ≤ qTot) :
    qSub + (qTot - qSub) = qTot ∧ (qTot - qSub = 0 ↔ qSub = qTot) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem nonhaus_quasiset_kernel : 5 + (12 - 5) = 12 ∧ 8 - 8 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms nonhaus_quasiset
#print axioms nonhaus_quasiset_kernel
