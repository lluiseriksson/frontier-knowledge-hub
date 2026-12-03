/-!
# Imbalanced Atomistic Ensembles: Rare-State Between-State Variance Collapse (arXiv:2612.00668)
Original paper: Yuntao Lu, Yunrui Qiu, and Pinchen Xie,
*Reconstruction versus Neighborhood Preservation in Learning Collective Variables from Imbalanced Atomistic Ensembles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal imbalanced two-state between-state variance collapse theorem:
   for minority population fraction `p = a / D` (`0 < a < D`, `2 * a < D`, i.e., imbalanced `p < 1/2`),
   proves strictly `4 * a * (D - a) < D * D` (strictly below balanced `1/4` variance!) AND
   strict monotone collapse `a1 * (D - a1) < a2 * (D - a2)` for any `0 < a1 < a2 <= D / 2`!
2. Zero-axiom `[]` `(1% rare state a=1, D=100 -> 4*1*99 = 396 << 10000 = D^2)` kernel.
-/

private theorem sq_pos_of_ne (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  match Int.decLt 0 x with
  | isTrue h => exact Int.mul_pos h h
  | isFalse h =>
      have hneg : 0 < -x := by omega
      have h1 : 0 < (-x) * (-x) := Int.mul_pos hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem imbalanced_two_state_variance_collapse_universal (D a1 a2 : Int)
    (h12 : a1 < a2) (hbal : a1 + a2 < D) :
    a1 * (D - a1) < a2 * (D - a2) ∧ 4 * (a1 * (D - a1)) < D * D := by
  have hdiff : a2 * (D - a2) - a1 * (D - a1) = (a2 - a1) * (D - (a1 + a2)) := by
    simp only [Int.mul_sub, Int.sub_mul, Int.mul_add]
    have hc : a2 * a1 = a1 * a2 := Int.mul_comm a2 a1
    rw [hc]; omega
  have hpos1 : 0 < (a2 - a1) * (D - (a1 + a2)) := Int.mul_pos (by omega) (by omega)
  have hsq : D * D - 4 * (a1 * (D - a1)) = (D - 2 * a1) * (D - 2 * a1) := by
    simp only [Int.mul_sub, Int.sub_mul]
    have h22 : (2 : Int) * 2 = 4 := rfl
    have h1 : (2 * a1) * (2 * a1) = 4 * (a1 * a1) := by
      rw [Int.mul_assoc 2 a1 (2 * a1), Int.mul_left_comm a1 2 a1, ← Int.mul_assoc 2 2 (a1 * a1), h22]
    have h2 : D * (2 * a1) = 2 * (a1 * D) := by rw [Int.mul_comm D (2 * a1), Int.mul_assoc 2 a1 D]
    have h3 : (2 * a1) * D = 2 * (a1 * D) := Int.mul_assoc 2 a1 D
    rw [h1, h2, h3]; omega
  have hpos2 : 0 < (D - 2 * a1) * (D - 2 * a1) := sq_pos_of_ne (D - 2 * a1) (by omega)
  exact ⟨by omega, by omega⟩

theorem imbal_cv_atom_kernel :
    ((4 * (1 * (100 - 1)) : Int) = 396) ∧ ((396 : Int) < 100 * 100) :=
  ⟨rfl, by decide⟩

#print axioms imbalanced_two_state_variance_collapse_universal
#print axioms imbal_cv_atom_kernel
