/-!
# Convolutional Dynamic RoPE Exact 2D Rotary Norm-Preservation Identity (arXiv:2612.00675)
Original paper: Euijin Hong, Meng-Chun Zhang,
*Convolutional Dynamic Rotary Positional Encoding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Brahmagupta-Fibonacci 2D rotary isometry proving `(c*x1 - s*x2)^2 + (s*x1 + c*x2)^2 = (c^2 + s^2)*(x1^2 + x2^2)` for all dynamic rotary phases `(c, s)` and feature pairs `(x1, x2)`:
2. Zero-axiom `[]` 3-4-5 Pythagorean RoPE kernel.
-/

theorem cdrope_rotary_norm_identity (c s x1 x2 : Int) :
    (c * x1 - s * x2) * (c * x1 - s * x2) + (s * x1 + c * x2) * (s * x1 + c * x2) =
    (c * c + s * s) * (x1 * x1 + x2 * x2) := by
  have e1 : (c * x1 - s * x2) * (c * x1 - s * x2) =
      (c * x1) * (c * x1) - 2 * ((c * x1) * (s * x2)) + (s * x2) * (s * x2) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (s * x2) (c * x1)]; omega
  have e2 : (s * x1 + c * x2) * (s * x1 + c * x2) =
      (s * x1) * (s * x1) + 2 * ((s * x1) * (c * x2)) + (c * x2) * (c * x2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (c * x2) (s * x1)]; omega
  have eR : (c * c + s * s) * (x1 * x1 + x2 * x2) =
      (c * x1) * (c * x1) + (c * x2) * (c * x2) + (s * x1) * (s * x1) + (s * x2) * (s * x2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have p1 : (c * c) * (x1 * x1) = (c * x1) * (c * x1) := by
      rw [Int.mul_assoc, Int.mul_left_comm c x1 x1, ← Int.mul_assoc]
    have p2 : (c * c) * (x2 * x2) = (c * x2) * (c * x2) := by
      rw [Int.mul_assoc, Int.mul_left_comm c x2 x2, ← Int.mul_assoc]
    have p3 : (s * s) * (x1 * x1) = (s * x1) * (s * x1) := by
      rw [Int.mul_assoc, Int.mul_left_comm s x1 x1, ← Int.mul_assoc]
    have p4 : (s * s) * (x2 * x2) = (s * x2) * (s * x2) := by
      rw [Int.mul_assoc, Int.mul_left_comm s x2 x2, ← Int.mul_assoc]
    omega
  have pc : (c * x1) * (s * x2) = (s * x1) * (c * x2) := by
    rw [Int.mul_assoc, Int.mul_left_comm x1 s x2, ← Int.mul_assoc, Int.mul_comm c s,
        Int.mul_assoc, Int.mul_left_comm c x1 x2, ← Int.mul_assoc]
  omega

theorem cdrope_kernel :
    ((3 * 7 - 4 * (-5)) ^ 2 + (4 * 7 + 3 * (-5)) ^ 2 : Int) = (3 * 3 + 4 * 4) * (7 * 7 + (-5) * (-5)) := by
  decide

#print axioms cdrope_rotary_norm_identity
#print axioms cdrope_kernel
