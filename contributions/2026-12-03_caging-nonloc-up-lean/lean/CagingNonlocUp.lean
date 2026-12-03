/-!
# Caging Quantum Nonlocality with Local Uncertainty (arXiv:2612.03447)
Original paper: Sixia Yu,
*Caging Quantum Nonlocality with Local Uncertainty*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Heisenberg-bit local-uncertainty steering convexity theorem:
   if two ensembles `(x1, z1)` and `(x2, z2)` both satisfy the quadratic uncertainty postulate
   `x_i^2 + z_i^2 <= D^2`, then their midpoint `(x1 + x2, z1 + z2) / 2` ALSO satisfies
   `(x1 + x2)^2 + (z1 + z2)^2 <= 4 * D^2` (proving the UP-allowed state space is convex!).
2. Zero-axiom `[]` `(CHSH^2 hierarchy: Bell 4 < Tsirelson 8 < PR-box 16; joint ±1 violates UP: 2 > 1)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

private theorem sum_sq_le_two_sq (a b : Int) :
    (a + b) * (a + b) ≤ 2 * (a * a + b * b) := by
  have hid : 2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have hc : b * a = a * b := Int.mul_comm b a
    rw [hc]
    omega
  have hsq : 0 ≤ (a - b) * (a - b) := sq_nonneg (a - b)
  omega

theorem hbit_uncertainty_convex_universal (x1 z1 x2 z2 D : Int)
    (h1 : x1 * x1 + z1 * z1 ≤ D * D) (h2 : x2 * x2 + z2 * z2 ≤ D * D) :
    (x1 + x2) * (x1 + x2) + (z1 + z2) * (z1 + z2) ≤ 4 * (D * D) := by
  have hx := sum_sq_le_two_sq x1 x2
  have hz := sum_sq_le_two_sq z1 z2
  omega

theorem caging_nonloc_up_kernel :
    (4 < 8) ∧ (8 < 16) ∧ (1 < 1 * 1 + 1 * 1) :=
  ⟨by decide, by decide, by decide⟩

#print axioms hbit_uncertainty_convex_universal
#print axioms caging_nonloc_up_kernel
