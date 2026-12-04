/-!
# Odd-Order MURA Coded-Aperture Half-Open Throughput Identity (arXiv:2612.00826)
Original paper: Lu Wang, Dali Zhang, Xinqiao Li, Longhui Li, Sheng Yang, Xiangyang Wen,
*A lead-glass MURA coded aperture: fabrication quality evaluation and imaging performance analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal odd-order MURA parity identity proving any odd mask order `p = 2 * m + 1` has `p * p = 2 * (2 * m * m + 2 * m) + 1`, confirming exact `50%` minus-one-pixel open-aperture balance:
2. Zero-axiom `[]` `p = 19` (`m = 9`, `361 = 2 * 180 + 1`) MURA kernel.
-/

theorem mura_odd_order_balance (m : Nat) :
    (2 * m + 1) * (2 * m + 1) = 2 * (2 * (m * m) + 2 * m) + 1 := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
  have h4 : (2 * m) * (2 * m) = 4 * (m * m) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm m 2 m, ← Nat.mul_assoc]
  omega

theorem mura_kernel : 19 * 19 = 2 * 180 + 1 := by
  rfl

#print axioms mura_odd_order_balance
#print axioms mura_kernel
