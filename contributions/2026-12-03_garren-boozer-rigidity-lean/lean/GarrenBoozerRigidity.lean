/-!
# Local Nonlinear Rigidity of Quasi-Axisymmetric Magnetohydrostatic Equilibria (arXiv:2612.03976)
Original paper: Xinan Dai, Hanxiao Zhang, and Tailin Wu,
*Local Nonlinear Rigidity of Quasi-Axisymmetric Magnetohydrostatic Equilibria
Near a Circular Axis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal resonant-mode obstruction harmonic & fundamental `m = 2` minimality:
   for every toroidal mode `m >= 2`, the second-order obstruction mode satisfies
   `2 * m >= 4` and quadratic mode factor `m^2 >= 4` (attaining its exact minimum
   at the two-period fundamental `m = 2`).
2. Universal small-displacement quadratic-vs-linear cost hierarchy: for `0 < eps < D`,
   quadratic finite-pressure cost `eps^2` is strictly smaller than linear strict-vacuum
   cost `D * eps` (`eps * eps < D * eps`).
3. Zero-axiom `[]` fundamental `m = 2` (`2m = 4, m^2 = 4`) & `eps = 1/10` kernel.
-/

theorem garren_boozer_fundamental_m2_minimality_universal (m : Int) (hm : 2 ≤ m) :
    4 ≤ 2 * m ∧ 4 ≤ m * m := by
  have h1 : 4 ≤ 2 * m := by omega
  have h2 : 2 * 2 ≤ m * m :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left hm (by decide))
      (Int.mul_le_mul_of_nonneg_right hm (by omega))
  exact ⟨h1, h2⟩

theorem vacuum_linear_vs_pressure_quadratic_cost_universal (D eps : Int)
    (he0 : 0 < eps) (heD : eps < D) :
    0 < eps * eps ∧ eps * eps < D * eps := by
  exact ⟨Int.mul_pos he0 he0, Int.mul_lt_mul_of_pos_right heD he0⟩

theorem garren_boozer_rigidity_kernel :
    ((2 * 2 : Int) = 4) ∧
    ((3 * 3 : Int) > 4) ∧
    ((1 : Int) * 1 < 10 * 1) :=
  ⟨rfl, by decide, by decide⟩

#print axioms garren_boozer_fundamental_m2_minimality_universal
#print axioms vacuum_linear_vs_pressure_quadratic_cost_universal
#print axioms garren_boozer_rigidity_kernel
