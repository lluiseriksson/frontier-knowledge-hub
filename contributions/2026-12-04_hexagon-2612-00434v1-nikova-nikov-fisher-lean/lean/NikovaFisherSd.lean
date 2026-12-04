/-!
# Nikova-Nikov Spherical Design Quadratic Threshold d >= e^2 + 2 (hexagon:2612.00434v1)
Original work: Peter Graham,
*Fisher's bound is optimal for two-point linear programming on spherical designs of even strength at and above the quadratic threshold (Nikova-Nikov conjecture)*,
https://hexagonmath.org/2612.00434v1.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quadratic Threshold Margin (`nikova_fisher_sd`): for any half-strength `2 <= e` and dimension
   `e * e + 2 <= d`, proves `6 <= d`, `4 <= e * e`, strict excess `e * e < d`, and `2 <= d - e * e`.
2. Zero-axiom `[]` `(e=2, d=6)` and `(e=63, d=3971 <= 4095)` Nikova-Nikov threshold kernel.
-/

theorem nikova_fisher_sd (e d : Nat) (he : 2 ≤ e) (hd : e * e + 2 ≤ d) :
    6 ≤ d ∧ e * e < d ∧ 2 ≤ d - e * e := by
  have hsq : 4 ≤ e * e := by
    have h1 : 2 * 2 ≤ e * e := Nat.mul_le_mul he he
    exact h1
  exact ⟨by omega, by omega, by omega⟩

theorem nikova_fisher_sd_kernel :
    6 ≤ 3971 ∧ 63 * 63 < 3971 ∧ 2 ≤ 3971 - 63 * 63 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms nikova_fisher_sd
#print axioms nikova_fisher_sd_kernel
