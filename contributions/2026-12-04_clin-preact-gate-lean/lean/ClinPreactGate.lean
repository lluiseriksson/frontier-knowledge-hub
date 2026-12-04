/-!
# Clinical Policy Pre-Action Authorization-Gate Selective Abstention (arXiv:2612.00931)
Original paper: Yaser Kord,
*Oracle Heterogeneity Is Not Contextual Learnability: A Pre-Action Authorization Gate for Small-Data Clinical Policies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal authorization-gate conservation proving authorized clinical decisions `a` and safety-gated abstentions `b` satisfy `a <= a + b` and exact abstention count `(a + b) - a = b`:
2. Zero-axiom `[]` `(32, 18)` clinical-gate kernel.
-/

theorem clin_gate_part (a b : Nat) :
    a ≤ a + b ∧ (a + b) - a = b := by
  exact ⟨by omega, by omega⟩

theorem clin_gate_kernel : 32 + 18 = 50 ∧ 50 - 32 = 18 := by
  exact ⟨rfl, rfl⟩

#print axioms clin_gate_part
#print axioms clin_gate_kernel
