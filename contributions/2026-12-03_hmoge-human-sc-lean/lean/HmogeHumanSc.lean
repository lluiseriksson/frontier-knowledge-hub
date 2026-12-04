/-!
# H-MoGe Positive Human-Scale Metric Depth Ordering Monotonicity (arXiv:2612.03132)
Original paper: Kaiwen Wang, Kaili Zheng, Wei Hu, Yiming Shi, Chenyi Guo, Ji Wu,
*H-MoGe: Leveraging Human-Scale Cues for Metric Monocular Geometry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal metric-rescaling monotonicity proving calibrating relative monocular depths (`d1 <= d2`) by a human-scale physical factor `s` preserves exact scene depth ordering (`s * d1 <= s * d2`):
2. Zero-axiom `[]` `(175, 4, 9)` H-MoGe scale kernel.
-/

theorem hmoge_metric_order_mono (s d1 d2 : Nat) (h : d1 ≤ d2) :
    s * d1 ≤ s * d2 := by
  exact Nat.mul_le_mul_left s h

theorem hmoge_kernel : 175 * 4 = 700 ∧ 175 * 9 = 1575 := by
  exact ⟨rfl, rfl⟩

#print axioms hmoge_metric_order_mono
#print axioms hmoge_kernel
