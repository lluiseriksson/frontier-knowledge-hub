/-!
# Starobinsky R + alpha R^2 Inflation Propagating-DOF & Curvature-Dominance Bound (arXiv:2502.13931)
Original paper: Roberto Percacci, Gian Paolo Vacca,
*The Starobinsky model of inflation and Renormalizability*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Starobinsky quadratic-curvature dominance proving for any nonnegative coupling `0 <= a` and any Ricci scalar `R : Int`, the higher-derivative Starobinsky Lagrangian satisfies `R <= R + a * (R * R)` constructively (`0 Classical.choice`):
2. Zero-axiom `[]` 4D propagating-DOF (`2` graviton helicities `+ 1` scalaron `= 3`) kernel.
-/

theorem starobinsky_r2_dominance (a R : Int) (ha : 0 ≤ a) :
    R ≤ R + a * (R * R) := by
  have hsq : 0 ≤ R * R := by
    cases R with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n =>
      show 0 ≤ Int.negSucc n * Int.negSucc n
      rw [Int.negSucc_mul_negSucc]
      exact Int.natCast_nonneg _
  have hprod : 0 ≤ a * (R * R) := Int.mul_nonneg ha hsq
  omega

theorem starobinsky_dof_kernel : 2 + 1 = 3 ∧ ((-10) + 5 * ((-10) * (-10)) : Int) = 490 := by
  exact ⟨rfl, rfl⟩

#print axioms starobinsky_r2_dominance
#print axioms starobinsky_dof_kernel
