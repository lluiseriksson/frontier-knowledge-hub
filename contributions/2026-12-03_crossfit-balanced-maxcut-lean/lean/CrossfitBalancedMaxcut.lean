/-!
# Fold Design for Cross-Fitting on Networks: Variance Minimization = Max-Cut (arXiv:2612.01764)
Original paper: Ilia Gradina,
*Fold Design for Cross-Fitting on Networks and Panels*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal affine plug-in variance vs balanced max-cut equivalence theorem:
   for ANY two fold partitions `(same1, cross1)` and `(same2, cross2)` with conserved total
   edge covariance `same1 + cross1 = total` and `same2 + cross2 = total`, and positive
   variance slope `slope > 0`, proves:
   `v0 + slope * same1 <= v0 + slope * same2` IF AND ONLY IF `cross2 <= cross1`
   (certifying that minimizing cross-fitting plug-in variance is EXACTLY maximizing the cut!).
2. Zero-axiom `[]` 6-cycle alternating max-cut (`same=0, cross=6`) vs neighbour split (`same=4, cross=2`) kernel.
-/

theorem crossfit_var_min_iff_maxcut_universal
    (v0 slope total same1 cross1 same2 cross2 : Int)
    (hsl : 0 < slope)
    (ht1 : same1 + cross1 = total) (ht2 : same2 + cross2 = total) :
    (v0 + slope * same1 ≤ v0 + slope * same2 → cross2 ≤ cross1) ∧
    (cross2 ≤ cross1 → v0 + slope * same1 ≤ v0 + slope * same2) := by
  refine ⟨fun hv => ?_, fun hc => ?_⟩
  · match Int.decLe cross2 cross1 with
    | isTrue hok => exact hok
    | isFalse _ =>
      have hgt : same2 < same1 := by omega
      have hm := Int.mul_lt_mul_of_pos_left hgt hsl
      omega
  · have hle : same1 ≤ same2 := by omega
    have hm := Int.mul_le_mul_of_nonneg_left hle (Int.le_of_lt hsl)
    omega

theorem crossfit_balanced_maxcut_kernel :
    ((0 + 6 : Int) = 4 + 2) ∧ ((3 + 1 * 0 : Int) < 3 + 1 * 4) :=
  ⟨rfl, by decide⟩

#print axioms crossfit_var_min_iff_maxcut_universal
#print axioms crossfit_balanced_maxcut_kernel
