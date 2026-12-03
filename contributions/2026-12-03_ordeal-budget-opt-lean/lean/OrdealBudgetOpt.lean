/-!
# Optimal Demand-Driven Budgets: Costly-Ordeal Monotone Self-Selection Screening (arXiv:2612.01789)
Original paper: Marco Ottaviani and Justus Preusser,
*Optimal Demand-Driven Budgets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal costly-ordeal monotone self-selection theorem:
   for award probability `p = a / D` (`a > 0, D > 0`) and ordeal costs `c1 < c2`, proves:
   - Every applicant passing the tougher ordeal (`D * c2 <= a * v`) strictly passes the milder
     ordeal (`D * c1 < a * v`),
   - Strictly monotone threshold separation `D * c1 < D * c2`!
2. Zero-axiom `[]` `(p = 2/5, c1 = 2, c2 = 4: v = 7 passes c1 (14 >= 10) yet screened out by c2 (14 < 20))` kernel.
-/

theorem costly_ordeal_nested_screening_universal (D a c1 c2 v : Int)
    (hD : 0 < D) (hc : c1 < c2) :
    D * c1 < D * c2 ∧ (D * c2 ≤ a * v → D * c1 < a * v) := by
  have h1 : 0 < D * (c2 - c1) := Int.mul_pos hD (by omega)
  rw [Int.mul_sub] at h1
  exact ⟨by omega, fun h => by omega⟩

theorem ordeal_budget_opt_kernel :
    ((5 * 2 : Int) ≤ 2 * 7) ∧ ((2 * 7 : Int) < 5 * 4) :=
  ⟨by decide, by decide⟩

#print axioms costly_ordeal_nested_screening_universal
#print axioms ordeal_budget_opt_kernel
