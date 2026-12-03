/-!
# Brazovskii Finite-Wavevector Shell-Softening Global Minimum (arXiv:2612.00441)
Original paper: Hao Wu,
*Charged Colloidal Crystals as a Third Soft-Matter Brazovskii Platform*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Brazovskii shell-softening global minimum theorem:
   for `c > 0`, `q0 > 0`, and ANY wavevector `q : Int`, proves:
   - `r <= r + c * (q^2 - q0^2)^2` (global minimum `r` attained on the shell `q^2 = q0^2`),
   - Strictly `r < r + c * (0 - q0^2)^2` at `q = 0` (confirming finite-wavelength crystallization
     always softens strictly ahead of homogeneous `q = 0` phase separation!).
2. Zero-axiom `[]` `(r=1, c=2, q0=3 -> chi(q0)=1 < 163 = chi(0))` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem brazovskii_shell_global_min_universal (r c q q0 : Int) (hc : 0 < c) (hq0 : 0 < q0) :
    r ≤ r + c * ((q * q - q0 * q0) * (q * q - q0 * q0)) ∧
    r < r + c * ((0 * 0 - q0 * q0) * (0 * 0 - q0 * q0)) := by
  have h1 : 0 ≤ c * ((q * q - q0 * q0) * (q * q - q0 * q0)) :=
    Int.mul_nonneg (by omega) (sq_nonneg _)
  have hq2 : 0 < q0 * q0 := Int.mul_pos hq0 hq0
  have h0sq : 0 < (0 * 0 - q0 * q0) * (0 * 0 - q0 * q0) := by
    have hsimp : (0 : Int) * 0 - q0 * q0 = -(q0 * q0) := by omega
    rw [hsimp, Int.neg_mul_neg]
    exact Int.mul_pos hq2 hq2
  have h2 : 0 < c * ((0 * 0 - q0 * q0) * (0 * 0 - q0 * q0)) := Int.mul_pos hc h0sq
  exact ⟨by omega, by omega⟩

theorem brazovskii_colloid_kernel :
    ((1 + 2 * ((3 * 3 - 3 * 3) * (3 * 3 - 3 * 3)) : Int) = 1) ∧
    ((1 : Int) < 1 + 2 * ((0 * 0 - 3 * 3) * (0 * 0 - 3 * 3))) :=
  ⟨rfl, by decide⟩

#print axioms brazovskii_shell_global_min_universal
#print axioms brazovskii_colloid_kernel
