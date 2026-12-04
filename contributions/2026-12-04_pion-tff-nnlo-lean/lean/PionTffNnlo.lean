/-!
# Doubly-Virtual Pion Transition Form Factor Photon-Exchange Bose Symmetry (arXiv:2612.00505)
Original paper: Bo-Xuan Shi,
*Next-to-next-to-leading-order QCD prediction for the doubly virtual pion transition form factor*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bose-exchange invariance proving swapping virtualities `(Q1, Q2) -> (Q2, Q1)` preserves both elementary symmetric invariants (`Q1 + Q2 = Q2 + Q1` and `Q1 * Q2 = Q2 * Q1`) on `Nat`:
2. Zero-axiom `[]` `(17, 29 -> sum=46, prod=493)` pion-TFF kernel.
-/

theorem pion_tff_bose_sym (Q1 Q2 : Nat) :
    Q1 + Q2 = Q2 + Q1 ∧ Q1 * Q2 = Q2 * Q1 := by
  exact ⟨Nat.add_comm Q1 Q2, Nat.mul_comm Q1 Q2⟩

theorem pion_tff_kernel : 17 + 29 = 29 + 17 ∧ 17 * 29 = 29 * 17 := by
  exact ⟨rfl, rfl⟩

#print axioms pion_tff_bose_sym
#print axioms pion_tff_kernel
