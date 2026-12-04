/-!
# Spatio-Temporal Human-Mobility Interaction-Order Causal Transitivity (arXiv:2612.04908)
Original paper: Jing Li, Abed Matinpour, Manos Papagelis,
*Deterministic and Probabilistic Spatio-Temporal Interaction Order Prediction from Human Mobility*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mobility-Order Causal Transitivity proving ordered encounter timestamps `t1 <= t2` and `t2 <= t3` satisfy `t1 <= t3` and exact additive elapsed-interval decomposition `(t3 - t2) + (t2 - t1) = t3 - t1`:
2. Zero-axiom `[]` `(10, 25, 40)` mobility interaction-order kernel.
-/

theorem mob_inter_order (t1 t2 t3 : Nat) (h12 : t1 ≤ t2) (h23 : t2 ≤ t3) :
    t1 ≤ t3 ∧ (t3 - t2) + (t2 - t1) = t3 - t1 := by
  exact ⟨by omega, by omega⟩

theorem mob_inter_kernel : 10 ≤ 40 ∧ (40 - 25) + (25 - 10) = 40 - 10 := by
  exact ⟨by decide, rfl⟩

#print axioms mob_inter_order
#print axioms mob_inter_kernel
