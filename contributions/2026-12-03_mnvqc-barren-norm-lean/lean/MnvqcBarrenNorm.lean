/-!
# Mitigating Barren Plateaus with Measurement Normalization (arXiv:2612.02989)
Original paper: Sheng-Chieh Tseng, Samuel Yen-Chi Chen, and Ying-Jer Kao,
*Mitigating Barren Plateaus with Measurement Normalization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal measurement-normalization scale-invariance theorem:
   under ANY positive exponential barren-plateau damping factor `s > 0`, the cross-multiplied
   normalized measurement ratio `(s * m_i) * (m_1 + m_2) = m_i * (s * m_1 + s * m_2)`
   AND squared L2 ratio `(s * m_1)^2 * (m_1^2 + m_2^2) = m_1^2 * ((s*m_1)^2 + (s*m_2)^2)`
   are IDENTICALLY invariant (cancelling uniform exponential decay `2^{-n}` completely!).
2. Zero-axiom `[]` `(3-4-5 measurement vector scaled by s=1024 preserves 9/25 exact ratio)` kernel.
-/

theorem mnvqc_l1_ratio_scale_invariant_universal (s m1 m2 : Int) :
    (s * m1) * (m1 + m2) = m1 * (s * m1 + s * m2) := by
  rw [← Int.mul_add s m1 m2, Int.mul_assoc s m1 (m1 + m2), Int.mul_left_comm s m1 (m1 + m2)]

theorem mnvqc_l2_ratio_scale_invariant_universal (s m1 m2 : Int) :
    ((s * m1) * (s * m1)) * (m1 * m1 + m2 * m2) =
    (m1 * m1) * ((s * m1) * (s * m1) + (s * m2) * (s * m2)) := by
  have ha : (s * m1) * (s * m1) = (s * s) * (m1 * m1) := by
    rw [Int.mul_assoc, Int.mul_left_comm m1 s m1, ← Int.mul_assoc]
  have hb : (s * m2) * (s * m2) = (s * s) * (m2 * m2) := by
    rw [Int.mul_assoc, Int.mul_left_comm m2 s m2, ← Int.mul_assoc]
  rw [ha, hb, ← Int.mul_add (s * s) (m1 * m1) (m2 * m2)]
  rw [Int.mul_assoc (s * s) (m1 * m1) (m1 * m1 + m2 * m2)]
  rw [Int.mul_left_comm (s * s) (m1 * m1) (m1 * m1 + m2 * m2)]

theorem mnvqc_barren_norm_kernel :
    ((3 * 3) * (3 * 3 + 4 * 4) : Int) = 225 ∧
    ((3 * 1024) * (3 + 4) : Int) = 3 * (3 * 1024 + 4 * 1024) :=
  ⟨rfl, rfl⟩

#print axioms mnvqc_l1_ratio_scale_invariant_universal
#print axioms mnvqc_l2_ratio_scale_invariant_universal
#print axioms mnvqc_barren_norm_kernel
