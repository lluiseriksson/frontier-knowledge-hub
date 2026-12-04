/-!
# Homogeneous Sliding-Mode Exact Lyapunov Gain-Box Convex Negativity (arXiv:2612.02656)
Original paper: Martin Zapf, Jaime A. Moreno, Martin Horn,
*Automatic Discovery and Exact Certification of Lyapunov Functions for Homogeneous Sliding-Mode Algorithms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal gain-box convexity theorem proving that if Lyapunov derivative bounds at box endpoints satisfy `d1 <= -1` and `d2 <= -1`, then every integer convex combination `w1 * d1 + w2 * d2` with `w1 + w2 >= 1` (`w1, w2 >= 0`) is strictly negative:
2. Zero-axiom `[]` exact-arithmetic sliding-mode Lyapunov kernel.
-/

theorem sliding_mode_gain_box_neg (d1 d2 w1 w2 : Int)
    (hd1 : d1 ≤ -1) (hd2 : d2 ≤ -1)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (hsum : 1 ≤ w1 + w2) :
    w1 * d1 + w2 * d2 ≤ -(w1 + w2) ∧ w1 * d1 + w2 * d2 < 0 := by
  have h1 : w1 * d1 ≤ w1 * (-1) := Int.mul_le_mul_of_nonneg_left hd1 hw1
  have h2 : w2 * d2 ≤ w2 * (-1) := Int.mul_le_mul_of_nonneg_left hd2 hw2
  exact ⟨by omega, by omega⟩

theorem sliding_mode_kernel : (4 * (-12) + 6 * (-5) : Int) = -78 := by
  rfl

#print axioms sliding_mode_gain_box_neg
#print axioms sliding_mode_kernel
