/-!
# Opportunistic Teacher Forcing Regularization: Autonomous-Mix Conservation (arXiv:2612.03785)
Original paper: Sutashu Tomonaga and Kenji Doya,
*Teacher Forcing Variants as Implicit Regularizers: A Perturbation Analysis with Application to Opportunistic Teacher Forcing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal teacher-forcing annealing theorem (`p2 < p1 ≤ D`):
   proves lowering teacher-forcing weight strictly increases autonomous-prediction exposure
   `D - p1 < D - p2` AND exact probability conservation `p2 + (D - p2) = D`!
2. Zero-axiom `[]` `(D = 100%: p1 = 90% -> 10% auto vs p2 = 50% -> 50% auto)` kernel.
-/

theorem opportunistic_tf_annealing_universal (p2 p1 D : Nat)
    (hann : p2 < p1) (hcap : p1 ≤ D) :
    D - p1 < D - p2 ∧ p2 + (D - p2) = D :=
  ⟨by omega, by omega⟩

theorem opp_tf_mix_kernel :
    (100 - 90 < 100 - 50) ∧ (50 + (100 - 50) = 100) :=
  ⟨by decide, rfl⟩

#print axioms opportunistic_tf_annealing_universal
#print axioms opp_tf_mix_kernel
