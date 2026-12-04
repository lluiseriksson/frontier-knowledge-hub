/-!
# MIKU Retrieval-Augmented Flow-Steering Convex Monotonicity (arXiv:2612.00519)
Original paper: Kaneyoshi Hiratsuka, Satoshi Yamamori, Jun Morimoto,
*MIKU: Training-Free Adaptation of Vision-Language-Action Models via Retrieval-Augmented Flow Steering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Convex Flow-Steering Monotonicity proving steering weight `alpha <= den` with `vBase <= vRet` preserves `den * vBase <= (den - alpha) * vBase + alpha * vRet`:
2. Zero-axiom `[]` `(4, 9, 3, 10)` flow-steering kernel.
-/

theorem miku_flow_steer (vBase vRet alpha den : Nat) (hA : alpha ≤ den) (hOrder : vBase ≤ vRet) :
    den * vBase ≤ (den - alpha) * vBase + alpha * vRet := by
  have hEq : den * vBase = (den - alpha) * vBase + alpha * vBase := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hA]
  have hStep : (den - alpha) * vBase + alpha * vBase ≤ (den - alpha) * vBase + alpha * vRet :=
    Nat.add_le_add_left (Nat.mul_le_mul_left alpha hOrder) _
  rw [hEq]
  exact hStep

theorem miku_flow_kernel : 10 * 4 ≤ (10 - 3) * 4 + 3 * 9 ∧ 3 ≤ 10 := by
  exact ⟨by decide, by decide⟩

#print axioms miku_flow_steer
#print axioms miku_flow_kernel
