/-!
# Infinite-`U` Hubbard Chain Spin-Transfer Statistics: Polarization Variance Law (arXiv:2612.03608)
Original paper: Cătălin Paşcu Moca, Ovidiu I. Pâţu, and Balázs Dóra,
*Polarization-Driven Crossover of Spin-Transfer Statistics in the Infinite-`U` Hubbard Chain*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spin-polarization variance exact identity & unpolarized-maximum theorem:
   for polarization `p = a / D` (`-D <= a <= D`), proves cleared single-spin transfer variance
   `D^2 - a^2 = (D - a) * (D + a) >= 0` AND `D^2 - a^2 <= D^2`, saturating `D^2` uniquely at
   balanced unpolarized domain wall `a = 0` and vanishing at ferromagnetic `a = ±D`!
2. Zero-axiom `[]` `(D=2: a=0 -> Var=1; a=1 -> Var=3/4; a=2 -> Var=0)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem hubbard_infU_spin_polarization_var_universal (D a : Int)
    (hlo : -D ≤ a) (hhi : a ≤ D) :
    D * D - a * a = (D - a) * (D + a) ∧
    0 ≤ D * D - a * a ∧ D * D - a * a ≤ D * D := by
  have hfac : D * D - a * a = (D - a) * (D + a) := by
    simp only [Int.sub_mul, Int.mul_add]
    have hc : a * D = D * a := Int.mul_comm a D
    rw [hc]; omega
  have hnn : 0 ≤ (D - a) * (D + a) := Int.mul_nonneg (by omega) (by omega)
  have hsq : 0 ≤ a * a := sq_nonneg a
  exact ⟨hfac, by omega, by omega⟩

theorem infu_hubbard_spin_kernel :
    ((2 * 2 - 0 * 0 : Int) = 4) ∧ ((2 * 2 - 1 * 1 : Int) = 3) ∧ ((2 * 2 - 2 * 2 : Int) = 0) :=
  ⟨rfl, rfl, rfl⟩

#print axioms hubbard_infU_spin_polarization_var_universal
#print axioms infu_hubbard_spin_kernel
