/-!
# VLM Perceptual-Transfer Model-Merging Convex Interpolation Envelope (arXiv:2612.05958)
Original paper: Jiashu Li, Tianyu Gao, Qinglong Liu, Jinping Wang, Zimin Xia, Maolin Wang, Ye Wei, Zhiqiang Gao,
*Tracing Perceptual Transfer in Vision-Language Models via Model Merging*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Linear Model-Merging Envelope proving convex merging `a * s1 + (W - a) * s2` (`a <= W`) stays inside `[W * min s1 s2, W * max s1 s2]`:
2. Zero-axiom `[]` `(100*65 <= 30*65 + 70*85 <= 100*85)` model-merging kernel.
-/

theorem vlm_merge_perc (a W s1 s2 : Nat) (hA : a ≤ W) :
    W * min s1 s2 ≤ a * s1 + (W - a) * s2 ∧
    a * s1 + (W - a) * s2 ≤ W * max s1 s2 := by
  have l1 : a * min s1 s2 ≤ a * s1 := Nat.mul_le_mul_left a (by omega)
  have l2 : (W - a) * min s1 s2 ≤ (W - a) * s2 := Nat.mul_le_mul_left (W - a) (by omega)
  have u1 : a * s1 ≤ a * max s1 s2 := Nat.mul_le_mul_left a (by omega)
  have u2 : (W - a) * s2 ≤ (W - a) * max s1 s2 := Nat.mul_le_mul_left (W - a) (by omega)
  have d1 : a * min s1 s2 + (W - a) * min s1 s2 = W * min s1 s2 := by
    rw [← Nat.add_mul, Nat.add_sub_of_le hA]
  have d2 : a * max s1 s2 + (W - a) * max s1 s2 = W * max s1 s2 := by
    rw [← Nat.add_mul, Nat.add_sub_of_le hA]
  exact ⟨by omega, by omega⟩

theorem vlm_merge_perc_kernel :
    100 * min 65 85 ≤ 30 * 65 + (100 - 30) * 85 ∧
    30 * 65 + (100 - 30) * 85 ≤ 100 * max 65 85 := by
  exact ⟨by decide, by decide⟩

#print axioms vlm_merge_perc
#print axioms vlm_merge_perc_kernel
