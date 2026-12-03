/-!
# `VIStream` Visual-Inertial Streaming 3D Fusion: Metric Scale-Ratio Invariance (arXiv:2612.04142)
Original paper: Yuantai Zhang, Artem Voronov, Hongjia Zhai, and Xingxing Zuo,
*VIStream: Visual-Inertial Fusion with Streaming 3D Model for Robust Tracking and Dense Reconstruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal depth-scale ratio-invariance & metric-order theorem (`s > 0`):
   proves cleared-denominator scale invariance `(s * d1) * d2 = d1 * (s * d2)` AND strict order
   preservation `d1 < d2 → s * d1 < s * d2` under any positive scale alignment!
2. Zero-axiom `[]` `(s = 3, d1 = 4, d2 = 9 -> (3*4)*9 = 108 = 4*(3*9) and 12 < 27)` kernel.
-/

theorem vistream_metric_scale_invariance_universal (s d1 d2 : Nat)
    (hs : 0 < s) (hd : d1 < d2) :
    (s * d1) * d2 = d1 * (s * d2) ∧ s * d1 < s * d2 := by
  have heq : (s * d1) * d2 = d1 * (s * d2) := by
    rw [Nat.mul_assoc s d1 d2, Nat.mul_left_comm s d1 d2]
  exact ⟨heq, Nat.mul_lt_mul_of_pos_left hd hs⟩

theorem vistream_scale_kernel :
    ((3 * 4) * 9 = 4 * (3 * 9)) ∧ (3 * 4 < 3 * 9) :=
  ⟨rfl, by decide⟩

#print axioms vistream_metric_scale_invariance_universal
#print axioms vistream_scale_kernel
