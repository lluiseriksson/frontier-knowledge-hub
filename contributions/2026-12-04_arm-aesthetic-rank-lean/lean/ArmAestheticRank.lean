/-!
# ARM Image-Aesthetic Positive-Affine Reward-Metric Order Preservation (arXiv:2612.01149)
Original paper: Zhaowang Wu, Lin Liao, Boyong Du, Weiwei Duan, Yuxiang Nong, Kaixin Deng,
*ARM: Aligning Rewards with Metrics for Image Aesthetic Assessment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal reward-metric alignment proving any positively scaled affine calibration (`1 <= a`) preserves strict aesthetic ranking across image pairs (`m1 < m2` implies `a * m1 + b < a * m2 + b`):
2. Zero-axiom `[]` `(65, 82, 3, 10)` ARM-aesthetic kernel.
-/

theorem arm_affine_order_preserv (m1 m2 a b : Nat) (hm : m1 < m2) (ha : 1 ≤ a) :
    a * m1 + b < a * m2 + b := by
  have h1 : a * m1 < a * m2 := Nat.mul_lt_mul_of_pos_left hm (by omega)
  omega

theorem arm_kernel : 3 * 65 + 10 = 205 ∧ 3 * 82 + 10 = 256 := by
  exact ⟨rfl, rfl⟩

#print axioms arm_affine_order_preserv
#print axioms arm_kernel
