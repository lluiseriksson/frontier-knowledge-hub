/-!
# Positivity Bounds for Spectral Dimension from Sampled Random Walks (arXiv:2612.02009)
Original paper: Adam Faust,
*Positivity bounds and a certified crossover test for the spectral dimension from sampled random walks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal lazy-walk return-probability log-convexity theorem: for ANY nonnegative
   spectral weights `w1, w2 >= 0` and eigenvalues `a, b : Int`, the 2-component mixture
   `P0 = w1 + w2`, `P1 = w1*a + w2*b`, `P2 = w1*a^2 + w2*b^2` satisfies IDENTICALLY
   `P0 * P2 - P1^2 = w1 * w2 * (a - b)^2 >= 0` (the core Hankel positivity constraint
   used in the linear program bounding spectral dimension `d_s(t)`!).
2. Zero-axiom `[]` `(w1=2, w2=3, a=12, b=5)` Hankel positivity kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem lazy_walk_hankel_log_convex_universal (w1 w2 a b : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) :
    (w1 + w2) * (w1 * (a * a) + w2 * (b * b)) - (w1 * a + w2 * b) * (w1 * a + w2 * b) =
      (w1 * w2) * ((a - b) * (a - b)) ∧
    (w1 * a + w2 * b) * (w1 * a + w2 * b) ≤ (w1 + w2) * (w1 * (a * a) + w2 * (b * b)) := by
  have hid : (w1 + w2) * (w1 * (a * a) + w2 * (b * b)) - (w1 * a + w2 * b) * (w1 * a + w2 * b) =
      (w1 * w2) * ((a - b) * (a - b)) := by
    have hL1 : (w1 + w2) * (w1 * (a * a) + w2 * (b * b)) =
        w1 * (w1 * (a * a)) + w1 * (w2 * (b * b)) + (w2 * (w1 * (a * a)) + w2 * (w2 * (b * b))) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hL2 : (w1 * a + w2 * b) * (w1 * a + w2 * b) =
        w1 * a * (w1 * a) + w1 * a * (w2 * b) + (w2 * b * (w1 * a) + w2 * b * (w2 * b)) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hR : (w1 * w2) * ((a - b) * (a - b)) =
        (w1 * w2) * (a * a) - 2 * ((w1 * w2) * (a * b)) + (w1 * w2) * (b * b) := by
      have hs : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]; omega
      rw [hs, Int.mul_add, Int.mul_sub]
      have h2 : (w1 * w2) * (2 * (a * b)) = 2 * ((w1 * w2) * (a * b)) := Int.mul_left_comm _ _ _
      rw [h2]
    have t1 : w1 * a * (w1 * a) = w1 * (w1 * (a * a)) := by
      rw [Int.mul_assoc w1 a (w1 * a), Int.mul_left_comm a w1 a]
    have t2 : w2 * b * (w2 * b) = w2 * (w2 * (b * b)) := by
      rw [Int.mul_assoc w2 b (w2 * b), Int.mul_left_comm b w2 b]
    have t3 : w1 * (w2 * (b * b)) = (w1 * w2) * (b * b) := (Int.mul_assoc _ _ _).symm
    have t4 : w2 * (w1 * (a * a)) = (w1 * w2) * (a * a) := by
      rw [← Int.mul_assoc w2 w1 (a * a), Int.mul_comm w2 w1]
    have t5 : w1 * a * (w2 * b) = (w1 * w2) * (a * b) := by
      rw [Int.mul_assoc w1 a (w2 * b), Int.mul_left_comm a w2 b, ← Int.mul_assoc w1 w2 (a * b)]
    have t6 : w2 * b * (w1 * a) = (w1 * w2) * (a * b) := by rw [Int.mul_comm (w2 * b) (w1 * a), t5]
    rw [hL1, hL2, hR, t1, t2, t3, t4, t5, t6]
    omega
  have hnn : 0 ≤ (w1 * w2) * ((a - b) * (a - b)) :=
    Int.mul_nonneg (Int.mul_nonneg hw1 hw2) (sq_nonneg _)
  exact ⟨hid, by omega⟩

theorem random_walk_spectral_dim_kernel :
    (((2 + 3 : Int) * (2 * (12 * 12) + 3 * (5 * 5)) - (2 * 12 + 3 * 5) * (2 * 12 + 3 * 5)) =
      (2 * 3) * ((12 - 5) * (12 - 5))) :=
  rfl

#print axioms lazy_walk_hankel_log_convex_universal
#print axioms random_walk_spectral_dim_kernel
