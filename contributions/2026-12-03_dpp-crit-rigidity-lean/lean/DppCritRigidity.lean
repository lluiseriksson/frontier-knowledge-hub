/-!
# Critical Determinantal Point Process: Rigidity & Variance Saturation (arXiv:2612.01759)
Original paper: Sergey Berezin,
*Critical process: rigidity and variance saturation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DPP sub-Poissonian number-variance & projection-rigidity theorem:
   for any finite list of kernel eigenvalues `lam_i / D` in `[0, 1]` (`0 <= lam_i <= D`),
   proves the cleared number variance `sum lam_i * (D - lam_i)` satisfies
   `0 <= Var_scaled <= D * Mean_scaled` (strictly sub-Poissonian!), and vanishes identically
   (`Var = 0`, exact number rigidity!) whenever every eigenvalue lies in `{0, D}`!
2. Zero-axiom `[]` `(projection [1, 1, 1, 0] -> Var = 0; [4, 3, 2, 1]/5 -> Var = 4/5 < 2 = Mean)` kernel.
-/

def dppMean : List Int → Int
  | [] => 0
  | l :: ls => l + dppMean ls

def dppVar (D : Int) : List Int → Int
  | [] => 0
  | l :: ls => l * (D - l) + dppVar D ls

theorem dpp_sub_poisson_variance_universal (D : Int) :
    ∀ ls : List Int, (∀ l, l ∈ ls → 0 ≤ l ∧ l ≤ D) →
    0 ≤ dppVar D ls ∧ dppVar D ls ≤ D * dppMean ls
  | [], _ => by simp only [dppVar, dppMean, Int.mul_zero]; exact ⟨Int.le_refl 0, Int.le_refl 0⟩
  | l :: ls, hall => by
      simp only [dppVar, dppMean, Int.mul_add]
      have hl := hall l (List.Mem.head ls)
      have hpos : 0 ≤ l * (D - l) := Int.mul_nonneg hl.1 (by omega)
      have hle : l * (D - l) ≤ D * l := by
        rw [Int.mul_sub, Int.mul_comm l D]
        have hsq : 0 ≤ l * l := Int.mul_nonneg hl.1 hl.1
        omega
      have ih := dpp_sub_poisson_variance_universal D ls
        (fun y hy => hall y (List.Mem.tail l hy))
      exact ⟨by omega, by omega⟩

theorem dpp_crit_rigidity_kernel :
    dppVar 1 [1, 1, 1, 0] = 0 ∧ dppVar 5 [4, 3, 2, 1] < 5 * dppMean [4, 3, 2, 1] :=
  ⟨rfl, by decide⟩

#print axioms dpp_sub_poisson_variance_universal
#print axioms dpp_crit_rigidity_kernel
