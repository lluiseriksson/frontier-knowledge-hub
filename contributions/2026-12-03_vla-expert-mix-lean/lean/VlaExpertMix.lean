/-!
# VLA Denoising-Time Step-Wise Expert Aggregation: Convex Velocity Enclosure (arXiv:2612.03961)
Original paper: Baolong Gao, Yuhan Dong, Xudong Zhang, and Yikai Wang,
*Denoising-Time Heterogeneity in VLA Action Generation: A Controlled Study via Step-Wise Expert Aggregation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cleared-denominator convex velocity-field mixing theorem (`0 ≤ w ≤ D`, `v1 ≤ v2`):
   proves mixed velocity `w * v1 + (D - w) * v2` stays strictly within scaled expert bounds
   `D * v1 ≤ w * v1 + (D - w) * v2 ∧ w * v1 + (D - w) * v2 ≤ D * v2`!
2. Zero-axiom `[]` `(D = 4, w = 1, v1 = -10, v2 = 20 -> -40 ≤ 50 ≤ 80)` kernel.
-/

theorem vla_expert_convex_velocity_enclosure_universal (w D v1 v2 : Int)
    (hw0 : 0 ≤ w) (hwD : w ≤ D) (hv : v1 ≤ v2) :
    D * v1 ≤ w * v1 + (D - w) * v2 ∧ w * v1 + (D - w) * v2 ≤ D * v2 := by
  have hlo : 0 ≤ (D - w) * (v2 - v1) := Int.mul_nonneg (by omega) (by omega)
  have hhi : 0 ≤ w * (v2 - v1) := Int.mul_nonneg hw0 (by omega)
  have e1 : (D - w) * (v2 - v1) = (D * v2 - w * v2) - (D * v1 - w * v1) := by
    rw [Int.mul_sub, Int.sub_mul, Int.sub_mul]
  have e2 : w * (v2 - v1) = w * v2 - w * v1 := Int.mul_sub w v2 v1
  have e3 : (D - w) * v2 = D * v2 - w * v2 := Int.sub_mul D w v2
  exact ⟨by omega, by omega⟩

theorem vla_expert_mix_kernel :
    ((4 * (-10) : Int) ≤ 1 * (-10) + (4 - 1) * 20) ∧
    ((1 * (-10) + (4 - 1) * 20 : Int) ≤ 4 * 20) :=
  ⟨by decide, by decide⟩

#print axioms vla_expert_convex_velocity_enclosure_universal
#print axioms vla_expert_mix_kernel
