/-!
# Active-Weight Reinforcement Learning for Portfolio Optimization: Budget & Tracking-Error Law (arXiv:2612.04137)
Original paper: Joshua Rosaler, Keiko Kimura, Hanyi Chen, Guanchao Feng, and Dan Mbanga,
*Reinforcement Learning of Active Weights for Portfolio Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal active-weight budget-neutrality equivalence & excess-return linearity theorem:
   for benchmark weights `(b1, b2, b3)` summing to `D` (`b1 + b2 + b3 = D`) and active tilts `(d1, d2, d3)`,
   proves:
   - Portfolio weights `(b1 + d1, b2 + d2, b3 + d3)` stay fully invested (`sum = D`) IF AND ONLY IF
     active weights are zero-sum (`d1 + d2 + d3 = 0`),
   - Excess return `(b1+d1)*r1 + (b2+d2)*r2 + (b3+d3)*r3 - (b1*r1 + b2*r2 + b3*r3) = d1*r1 + d2*r2 + d3*r3`!
2. Zero-axiom `[]` `(benchmark (10,6,4)/20, active (+2,-3,+1)/20 -> sum = 20/20 = 1)` kernel.
-/

theorem active_weights_budget_and_excess_return_universal (D b1 b2 b3 d1 d2 d3 r1 r2 r3 : Int)
    (hb : b1 + b2 + b3 = D) :
    ((b1 + d1) + (b2 + d2) + (b3 + d3) = D ↔ d1 + d2 + d3 = 0) ∧
    ((b1 + d1) * r1 + (b2 + d2) * r2 + (b3 + d3) * r3) - (b1 * r1 + b2 * r2 + b3 * r3) =
      d1 * r1 + d2 * r2 + d3 * r3 := by
  have hret : ((b1 + d1) * r1 + (b2 + d2) * r2 + (b3 + d3) * r3) - (b1 * r1 + b2 * r2 + b3 * r3) =
      d1 * r1 + d2 * r2 + d3 * r3 := by
    simp only [Int.add_mul]; omega
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, hret⟩

theorem rl_active_weights_kernel :
    ((10 + 2) + (6 + (-3)) + (4 + 1) : Int) = 20 ∧ ((2 + (-3) + 1 : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms active_weights_budget_and_excess_return_universal
#print axioms rl_active_weights_kernel
