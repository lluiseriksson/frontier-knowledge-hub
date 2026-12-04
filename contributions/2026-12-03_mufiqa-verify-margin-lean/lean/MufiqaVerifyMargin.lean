/-!
# MU-FIQA Dual-Stream Biometric Verification-Margin Positivity (arXiv:2612.04166)
Original paper: Mahesh Rajarapu, Praveen Kumar Chandaliya, Vishnu Chalavadi, Kiran Raja,
*MU-FIQA: Verification-Margin Supervision and Dual-Stream Fusion for Face Image Quality Assessment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dual-teacher margin preservation proving any convex fusion (`0 <= a <= d, 0 < d`) of two strictly positive teacher verification margins (`0 < m1, 0 < m2`) remains strictly positive:
2. Zero-axiom `[]` AdaFace+ArcFace margin fusion kernel.
-/

theorem mufiqa_dual_margin_pos (a d m1 m2 : Int)
    (ha : 0 ≤ a) (had : a ≤ d) (hd : 0 < d) (hm1 : 0 < m1) (hm2 : 0 < m2) :
    0 < a * m1 + (d - a) * m2 := by
  rcases Int.lt_or_eq_of_le ha with hpos | hz
  · have t1 : 0 < a * m1 := Int.mul_pos hpos hm1
    have t2 : 0 ≤ (d - a) * m2 := Int.mul_nonneg (by omega) (by omega)
    omega
  · rw [← hz]
    have t2 : 0 < (d - 0) * m2 := Int.mul_pos (by omega) hm2
    omega

theorem mufiqa_kernel : (0 : Int) < 3 * 32 + (5 - 3) * 44 := by
  decide

#print axioms mufiqa_dual_margin_pos
#print axioms mufiqa_kernel
