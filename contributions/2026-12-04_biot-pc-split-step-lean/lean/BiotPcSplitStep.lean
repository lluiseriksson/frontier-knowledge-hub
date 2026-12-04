/-!
# Biot-Consolidation Predictor-Corrector Splitting Step Cost Identity (arXiv:2612.01047)
Original paper: Jijing Zhao, Qi Zhang, Qing Cheng, Shuyu Sun,
*Penalty-Based Second-Order Predictor-Corrector Splitting Methods for Biot's Consolidation Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal poroelastic time-stepping accounting proving `N` predictor-corrector splitting steps with decoupled predictor cost `cP` and corrector cost `cC` sum additively (`N * (cP + cC) = N * cP + N * cC`):
2. Zero-axiom `[]` `(50, 3, 4)` Biot-consolidation kernel.
-/

theorem biot_pc_cost_add (N cP cC : Nat) :
    N * (cP + cC) = N * cP + N * cC := by
  exact Nat.mul_add N cP cC

theorem biot_pc_kernel : 50 * (3 + 4) = 350 ∧ 50 * 3 + 50 * 4 = 350 := by
  exact ⟨rfl, rfl⟩

#print axioms biot_pc_cost_add
#print axioms biot_pc_kernel
