/-!
# DINOv3-Radiomics Convex Gated Fusion Sandwich Bound (arXiv:2612.05576)
Original paper: Yuan Liang, Sourav Bhattacharjee, Abraham Campbell,
*Gated Fusion of DINOv3 and Radiomics for Clear Cell Renal Carcinoma Classification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Convex Gated-Fusion Envelope proving for gate `g <= G`, the fused DINOv3+radiomics score `g * s1 + (G - g) * s2` is sandwiched between `G * min s1 s2` and `G * max s1 s2`:
2. Zero-axiom `[]` `(100*76 <= 70*88 + 30*76 <= 100*88)` ccRCC fusion kernel.
-/

theorem dinov3_rad_ccrcc (g G s1 s2 : Nat) (hG : g ≤ G) :
    G * min s1 s2 ≤ g * s1 + (G - g) * s2 ∧
    g * s1 + (G - g) * s2 ≤ G * max s1 s2 := by
  have hL1 : g * min s1 s2 ≤ g * s1 := Nat.mul_le_mul_left g (by omega)
  have hL2 : (G - g) * min s1 s2 ≤ (G - g) * s2 := Nat.mul_le_mul_left (G - g) (by omega)
  have hU1 : g * s1 ≤ g * max s1 s2 := Nat.mul_le_mul_left g (by omega)
  have hU2 : (G - g) * s2 ≤ (G - g) * max s1 s2 := Nat.mul_le_mul_left (G - g) (by omega)
  have hSumMin : g * min s1 s2 + (G - g) * min s1 s2 = G * min s1 s2 := by
    rw [← Nat.add_mul, Nat.add_sub_of_le hG]
  have hSumMax : g * max s1 s2 + (G - g) * max s1 s2 = G * max s1 s2 := by
    rw [← Nat.add_mul, Nat.add_sub_of_le hG]
  exact ⟨by omega, by omega⟩

theorem dinov3_rad_ccrcc_kernel :
    100 * min 88 76 ≤ 70 * 88 + (100 - 70) * 76 ∧
    70 * 88 + (100 - 70) * 76 ≤ 100 * max 88 76 := by
  exact ⟨by decide, by decide⟩

#print axioms dinov3_rad_ccrcc
#print axioms dinov3_rad_ccrcc_kernel
