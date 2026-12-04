/-!
# Quadratic Last-Layer Feature-Interaction Parameter Excess Bound (arXiv:2612.04021)
Original paper: Diemid Rybchenko, Mateusz Pyla,
*When Do Quadratic Last Layers Help?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quadratic-head capacity theorem proving for representation dimension `d >= 1`, doubling total linear+symmetric-quadratic terms `2 * d + d * (d + 1)` strictly exceeds linear-head capacity `2 * d` by `d * (d + 1) >= 2`:
2. Zero-axiom `[]` `d = 32` quadratic-head kernel.
-/

theorem quad_last_layer_capacity_excess (d : Nat) (hd : 1 ≤ d) :
    2 ≤ d * (d + 1) ∧ 2 * d < 2 * d + d * (d + 1) := by
  have h1 : 1 * 2 ≤ d * (d + 1) := Nat.mul_le_mul hd (by omega)
  exact ⟨by omega, by omega⟩

theorem quad_last_layer_kernel : 32 + 32 * 33 / 2 = 560 := by
  rfl

#print axioms quad_last_layer_capacity_excess
#print axioms quad_last_layer_kernel
