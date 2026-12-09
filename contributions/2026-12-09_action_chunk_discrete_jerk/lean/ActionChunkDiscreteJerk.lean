/-
  arXiv:2612.10747 — Action Chunk Discrete Third-Difference Jerk & Annihilation Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ActionChunkDiscreteJerk

def jerk3 (a0 a1 a2 a3 : Int) : Int := a3 - 3 * a2 + 3 * a1 - a0
def jerkSq (a0 a1 a2 a3 : Int) : Int := jerk3 a0 a1 a2 a3 * jerk3 a0 a1 a2 a3

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

private theorem triple_sub_cancel (a b : Int) :
    (a + 3 * b) - 3 * b = a := Int.add_sub_cancel a (3 * b)

theorem jerk_sq_nonneg (a0 a1 a2 a3 : Int) : 0 <= jerkSq a0 a1 a2 a3 :=
  sq_nonneg_int (jerk3 a0 a1 a2 a3)

theorem jerk_const_zero (c : Int) : jerk3 c c c c = 0 := by
  unfold jerk3
  have hs1 : c - 3 * c + 3 * c = c := by
    have h : c - 3 * c = c + -(3 * c) := Int.sub_eq_add_neg
    rw [h, Int.add_assoc c (-(3 * c)) (3 * c), Int.add_left_neg, Int.add_zero]
  rw [hs1, Int.sub_self]

theorem jerk_sq_const_zero (c : Int) : jerkSq c c c c = 0 := by
  unfold jerkSq
  rw [jerk_const_zero, Int.zero_mul]

theorem jerk_add (a0 a1 a2 a3 b0 b1 b2 b3 : Int) :
    jerk3 (a0 + b0) (a1 + b1) (a2 + b2) (a3 + b3) =
      jerk3 a0 a1 a2 a3 + jerk3 b0 b1 b2 b3 := by
  unfold jerk3
  rw [Int.mul_add 3 a2 b2, Int.mul_add 3 a1 b1]
  have hsub : ∀ p q r s : Int, (p + q) - (r + s) = (p - r) + (q - s) := by
    intro p q r s
    have s1 : (p + q) - (r + s) = (p + q) + -(r + s) := Int.sub_eq_add_neg
    have s2 : p - r = p + -r := Int.sub_eq_add_neg
    have s3 : q - s = q + -s := Int.sub_eq_add_neg
    rw [s1, Int.neg_add, s2, s3]
    rw [Int.add_assoc p q (-r + -s), Int.add_comm q (-r + -s)]
    rw [Int.add_assoc (-r) (-s) q, ← Int.add_assoc p (-r) (-s + q), Int.add_comm (-s) q]
  have s1 : (a3 + b3) - (3 * a2 + 3 * b2) = (a3 - 3 * a2) + (b3 - 3 * b2) := hsub a3 b3 (3 * a2) (3 * b2)
  rw [s1]
  have hadd :
      ((a3 - 3 * a2) + (b3 - 3 * b2)) + (3 * a1 + 3 * b1) =
      ((a3 - 3 * a2) + 3 * a1) + ((b3 - 3 * b2) + 3 * b1) := by
    rw [Int.add_assoc (a3 - 3 * a2) (b3 - 3 * b2) (3 * a1 + 3 * b1)]
    rw [Int.add_comm (b3 - 3 * b2) (3 * a1 + 3 * b1)]
    rw [Int.add_assoc (3 * a1) (3 * b1) (b3 - 3 * b2)]
    rw [← Int.add_assoc (a3 - 3 * a2) (3 * a1) (3 * b1 + (b3 - 3 * b2))]
    rw [Int.add_comm (3 * b1) (b3 - 3 * b2)]
  rw [hadd]
  exact hsub (a3 - 3 * a2 + 3 * a1) (b3 - 3 * b2 + 3 * b1) a0 b0

theorem jerk_neg (a0 a1 a2 a3 : Int) :
    jerk3 (-a0) (-a1) (-a2) (-a3) = -(jerk3 a0 a1 a2 a3) := by
  unfold jerk3
  rw [Int.mul_neg 3 a2, Int.mul_neg 3 a1]
  have h1 : -a3 - -(3 * a2) = -(a3 - 3 * a2) := by
    have s1 : -a3 - -(3 * a2) = -a3 + -(-(3 * a2)) := Int.sub_eq_add_neg
    have s2 : a3 - 3 * a2 = a3 + -(3 * a2) := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add]
  have h2 : -(a3 - 3 * a2) + -(3 * a1) = -(a3 - 3 * a2 + 3 * a1) := (Int.neg_add).symm
  have h3 : -(a3 - 3 * a2 + 3 * a1) - -a0 = -(a3 - 3 * a2 + 3 * a1 - a0) := by
    have s1 : -(a3 - 3 * a2 + 3 * a1) - -a0 = -(a3 - 3 * a2 + 3 * a1) + -(-a0) := Int.sub_eq_add_neg
    have s2 : (a3 - 3 * a2 + 3 * a1) - a0 = (a3 - 3 * a2 + 3 * a1) + -a0 := Int.sub_eq_add_neg
    rw [s1, s2, (Int.neg_add).symm]
  rw [h1, h2, h3]

theorem jerk_sq_parity (a0 a1 a2 a3 : Int) :
    jerkSq (-a0) (-a1) (-a2) (-a3) = jerkSq a0 a1 a2 a3 := by
  unfold jerkSq
  rw [jerk_neg, Int.neg_mul_neg]

theorem jerk_translation_invariant (a0 a1 a2 a3 c : Int) :
    jerk3 (a0 + c) (a1 + c) (a2 + c) (a3 + c) = jerk3 a0 a1 a2 a3 := by
  rw [jerk_add, jerk_const_zero, Int.add_zero]

theorem jerk_sq_translation_invariant (a0 a1 a2 a3 c : Int) :
    jerkSq (a0 + c) (a1 + c) (a2 + c) (a3 + c) = jerkSq a0 a1 a2 a3 := by
  unfold jerkSq
  rw [jerk_translation_invariant]

theorem jerk_scale (k a0 a1 a2 a3 : Int) :
    jerk3 (k * a0) (k * a1) (k * a2) (k * a3) = k * jerk3 a0 a1 a2 a3 := by
  unfold jerk3
  have hm2 : 3 * (k * a2) = k * (3 * a2) := by
    rw [← Int.mul_assoc 3 k a2, Int.mul_comm 3 k, Int.mul_assoc k 3 a2]
  have hm1 : 3 * (k * a1) = k * (3 * a1) := by
    rw [← Int.mul_assoc 3 k a1, Int.mul_comm 3 k, Int.mul_assoc k 3 a1]
  rw [hm2, hm1, ← Int.mul_sub, ← Int.mul_add, ← Int.mul_sub]

theorem jerk_sq_scale (k a0 a1 a2 a3 : Int) :
    jerkSq (k * a0) (k * a1) (k * a2) (k * a3) = (k * k) * jerkSq a0 a1 a2 a3 := by
  unfold jerkSq
  rw [jerk_scale]
  rw [Int.mul_assoc k (jerk3 a0 a1 a2 a3) (k * jerk3 a0 a1 a2 a3)]
  rw [Int.mul_comm (jerk3 a0 a1 a2 a3) (k * jerk3 a0 a1 a2 a3)]
  rw [Int.mul_assoc k (jerk3 a0 a1 a2 a3) (jerk3 a0 a1 a2 a3)]
  rw [← Int.mul_assoc k k (jerk3 a0 a1 a2 a3 * jerk3 a0 a1 a2 a3)]

theorem jerk_linear_zero (c0 d : Int) :
    jerk3 c0 (c0 + d) (c0 + 2 * d) (c0 + 3 * d) = 0 := by
  have hd := jerk_add c0 c0 c0 c0 0 d (2 * d) (3 * d)
  rw [Int.add_zero] at hd
  rw [hd, jerk_const_zero, Int.zero_add]
  unfold jerk3
  have hm2 : 3 * (2 * d) = 6 * d := by rw [← Int.mul_assoc 3 2 d]; exact congrArg (· * d) rfl
  have hadd : 3 * d - 6 * d + 3 * d = 0 := by
    rw [← Int.sub_mul, ← Int.add_mul]
    have h0 : (3 : Int) - 6 + 3 = 0 := rfl
    rw [h0, Int.zero_mul]
  rw [hm2, hadd]
  exact Int.sub_self 0

theorem jerk_quad_basis_zero : jerk3 0 1 4 9 = 0 := by decide

theorem jerk_quad_step_zero (c : Int) :
    jerk3 (0 * c) (1 * c) (4 * c) (9 * c) = 0 := by
  have hc : jerk3 (0 * c) (1 * c) (4 * c) (9 * c) = jerk3 (c * 0) (c * 1) (c * 4) (c * 9) := by
    rw [Int.mul_comm 0 c, Int.mul_comm 1 c, Int.mul_comm 4 c, Int.mul_comm 9 c]
  rw [hc, jerk_scale, jerk_quad_basis_zero, Int.mul_zero]

theorem jerk_quadratic_zero (c0 c1 c2 : Int) :
    jerk3 c0 (c0 + c1 + c2) (c0 + 2 * c1 + 4 * c2) (c0 + 3 * c1 + 9 * c2) = 0 := by
  have hlin : jerk3 c0 (c0 + c1) (c0 + 2 * c1) (c0 + 3 * c1) = 0 := jerk_linear_zero c0 c1
  have hq : jerk3 (0 * c2) (1 * c2) (4 * c2) (9 * c2) = 0 := jerk_quad_step_zero c2
  have hsum := jerk_add c0 (c0 + c1) (c0 + 2 * c1) (c0 + 3 * c1) (0 * c2) (1 * c2) (4 * c2) (9 * c2)
  rw [hlin, hq, Int.add_zero, Int.zero_mul, Int.add_zero, Int.one_mul] at hsum
  exact hsum

theorem jerk_cubic_basis : jerk3 0 1 8 27 = 6 := by decide

theorem jerk_cubic_term (c : Int) : jerk3 (0 * c) (1 * c) (8 * c) (27 * c) = 6 * c := by
  have hc : jerk3 (0 * c) (1 * c) (8 * c) (27 * c) = jerk3 (c * 0) (c * 1) (c * 8) (c * 27) := by
    rw [Int.mul_comm 0 c, Int.mul_comm 1 c, Int.mul_comm 8 c, Int.mul_comm 27 c]
  rw [hc, jerk_scale, jerk_cubic_basis, Int.mul_comm c 6]

theorem jerk_endpoint_only_zero : jerk3 0 0 0 0 = 0 := by decide

theorem jerk_monotone_a3 {a0 a1 a2 a3a a3b : Int} (h : a3a <= a3b) :
    jerk3 a0 a1 a2 a3a <= jerk3 a0 a1 a2 a3b := by
  unfold jerk3
  exact Int.sub_le_sub_right (Int.add_le_add_right (Int.sub_le_sub_right h (3 * a2)) (3 * a1)) a0

theorem jerk_antitone_a0 {a0a a0b a1 a2 a3 : Int} (h : a0a <= a0b) :
    jerk3 a0b a1 a2 a3 <= jerk3 a0a a1 a2 a3 := by
  unfold jerk3
  exact Int.sub_le_sub_left h (a3 - 3 * a2 + 3 * a1)

theorem jerk_zero_pair_diff (a0 a1 a2 a3 : Int) :
    jerk3 a0 a1 a2 a3 = (a3 - 2 * a2 + a1) - (a2 - 2 * a1 + a0) := by
  unfold jerk3
  have h1 : (a3 - 2 * a2 + a1) - (a2 - 2 * a1 + a0) =
      a3 + -(2 * a2) + a1 + (-(a2 + -(2 * a1)) + -a0) := by
    have p1 : a3 - 2 * a2 = a3 + -(2 * a2) := Int.sub_eq_add_neg
    have p2 : a2 - 2 * a1 = a2 + -(2 * a1) := Int.sub_eq_add_neg
    have p3 : (a3 - 2 * a2 + a1) - (a2 - 2 * a1 + a0) =
        (a3 - 2 * a2 + a1) + -(a2 - 2 * a1 + a0) := Int.sub_eq_add_neg
    rw [p3, Int.neg_add, p1, p2]
  have h3a : (3 : Int) * a2 = 2 * a2 + a2 := by
    have h3 : (2 : Int) + 1 = 3 := rfl
    rw [← h3, Int.add_mul, Int.one_mul]
  have h3b : (3 : Int) * a1 = 2 * a1 + a1 := by
    have h3 : (2 : Int) + 1 = 3 := rfl
    rw [← h3, Int.add_mul, Int.one_mul]
  rw [h3a, h3b, h1]
  have l1 : a3 - (2 * a2 + a2) = a3 + -(2 * a2 + a2) := Int.sub_eq_add_neg
  have l2 : (a3 + -(2 * a2 + a2) + (2 * a1 + a1)) - a0 =
      (a3 + -(2 * a2 + a2) + (2 * a1 + a1)) + -a0 := Int.sub_eq_add_neg
  rw [l1, l2, Int.neg_add]
  have m1 : a3 + (-(2 * a2) + -a2) + (2 * a1 + a1) = a3 + -(2 * a2) + a1 + (-(a2 + -(2 * a1))) := by
    rw [Int.neg_add, Int.neg_neg]
    rw [← Int.add_assoc a3 (-(2 * a2)) (-a2), Int.add_assoc (a3 + -(2 * a2)) (-a2) (2 * a1 + a1)]
    rw [← Int.add_assoc (-a2) (2 * a1) a1, Int.add_comm (-a2 + 2 * a1) a1]
    rw [Int.add_assoc (a3 + -(2 * a2)) a1 (-a2 + 2 * a1)]
  rw [m1, Int.add_assoc (a3 + -(2 * a2) + a1) (-(a2 + -(2 * a1))) (-a0)]

end ActionChunkDiscreteJerk
