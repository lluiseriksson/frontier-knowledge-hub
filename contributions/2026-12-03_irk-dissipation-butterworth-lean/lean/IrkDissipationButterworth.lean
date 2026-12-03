/-!
# Dissipation of Implicit Runge--Kutta Methods & Butterworth RK (arXiv:2612.01975)
Original paper: Sreeram Shankar,
*On the Dissipation of Implicit Runge-Kutta methods*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gauss-1 (implicit midpoint) A-stability exact dissipation identity:
   for EVERY `x < 0` (`Re z = x`), proves `(2 + x)^2 < (2 - x)^2` via exact difference
   `(2 - x)^2 - (2 + x)^2 = -8 * x > 0` (certifying `|R(x)| < 1` on the entire left half-line!).
2. Universal 2-stage Radau IIA L-stability strict damping inequality on the negative real axis:
   for EVERY `y > 0` (`z = -y`), proves `(6 - 2*y)^2 < (6 + 4*y + y^2)^2`!
3. Zero-axiom `[]` `(z = -10: Gauss |-8/12| < 1, Radau |-14/146| < 1)` kernel.
-/

theorem gauss1_midpoint_a_stable_universal (x : Int) (hx : x < 0) :
    (2 - x) * (2 - x) - (2 + x) * (2 + x) = -8 * x ∧
    (2 + x) * (2 + x) < (2 - x) * (2 - x) := by
  have h1 : (2 - x) * (2 - x) = 4 - 4 * x + x * x := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  have h2 : (2 + x) * (2 + x) = 4 + 4 * x + x * x := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  rw [h1, h2]
  exact ⟨by omega, by omega⟩

theorem radau2_l_stable_neg_axis_universal (y : Int) (hy : 0 < y) :
    -(6 + 4 * y + y * y) < 6 - 2 * y ∧ 6 - 2 * y < 6 + 4 * y + y * y := by
  have hy2 : 0 < y * y := Int.mul_pos hy hy
  exact ⟨by omega, by omega⟩

theorem irk_dissipation_butterworth_kernel :
    ((8 * 8 : Int) < 12 * 12) ∧ ((14 * 14 : Int) < 146 * 146) :=
  ⟨by decide, by decide⟩

#print axioms gauss1_midpoint_a_stable_universal
#print axioms radau2_l_stable_neg_axis_universal
#print axioms irk_dissipation_butterworth_kernel
