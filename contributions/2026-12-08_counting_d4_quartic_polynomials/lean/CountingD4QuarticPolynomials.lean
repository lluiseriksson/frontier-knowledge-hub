/-
  Lean 4.36.0 (Init-only, zero sorry/omega/simp/Classical) module for:
  arXiv:2612.11480 — Counting D4 quartic polynomials
-/

namespace CountingD4QuarticPolynomials

def det3 (a11 a12 a13 a21 a22 a23 a31 a32 a33 : Int) : Int :=
  a11 * (a22 * a33 - a23 * a32) - a12 * (a21 * a33 - a23 * a31) + a13 * (a21 * a32 - a22 * a31)

def symMatDet (a b x y d e : Int) : Int :=
  det3 (2 * a) b x b (2 * y) d x d (2 * e)

def adjPairDet (a b x y d e : Int) : Int :=
  (x * x - 4 * a * e) * (b * b - 4 * a * y) - (x * b - 2 * a * d) * (x * b - 2 * a * d)

def binaryDisc (a b c : Int) : Int := b * b - 4 * a * c

def resolventCoeff2 (a b d e y : Int) : Int :=
  b * d - 2 * a * e - 2 * y * e

def formHeightBound (a y e : Int) : Int := a * a + y * y + e * e

private theorem int_sq_nonneg (z : Int) : 0 ≤ z * z := by
  cases Int.le_total 0 z with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hneg : 0 ≤ -z := by
      have hs := Int.sub_nonneg.mpr h
      rw [Int.zero_sub] at hs
      exact hs
    have hp := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp
    exact hp

theorem diag_desnanot_jacobi (a y e : Int) :
    adjPairDet a 0 0 y 0 e = 2 * a * symMatDet a 0 0 y 0 e := by
  dsimp [adjPairDet, symMatDet, det3]
  rw [Int.zero_mul, Int.zero_sub, Int.zero_sub, Int.sub_zero]
  rw [Int.mul_zero, Int.zero_sub, Int.sub_zero]
  rw [Int.neg_zero, Int.zero_mul, Int.zero_mul, Int.sub_zero, Int.add_zero]
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  calc
    4 * a * e * (4 * a * y)
        = (4 * a * (4 * a)) * (e * y) := by
          rw [Int.mul_assoc, Int.mul_left_comm e (4 * a) y, ← Int.mul_assoc (4 * a) (4 * a) (e * y)]
    _ = ((2 * a) * (2 * a)) * ((2 * y) * (2 * e)) := by
          have hl : 4 * a * (4 * a) = (4 * 4) * (a * a) := by
            rw [Int.mul_assoc 4 a (4 * a), Int.mul_left_comm a 4 a, ← Int.mul_assoc 4 4 (a * a)]
          have hr1 : (2 * a) * (2 * a) = (2 * 2) * (a * a) := by
            rw [Int.mul_assoc 2 a (2 * a), Int.mul_left_comm a 2 a, ← Int.mul_assoc 2 2 (a * a)]
          have hr2 : (2 * y) * (2 * e) = (2 * 2) * (y * e) := by
            rw [Int.mul_assoc 2 y (2 * e), Int.mul_left_comm y 2 e, ← Int.mul_assoc 2 2 (y * e)]
          have h16 : (4 : Int) * 4 = (2 * 2) * (2 * 2) := rfl
          rw [hl, hr1, hr2, Int.mul_assoc (2 * 2) (a * a) ((2 * 2) * (y * e))]
          rw [Int.mul_left_comm (a * a) (2 * 2) (y * e), ← Int.mul_assoc (2 * 2) (2 * 2) ((a * a) * (y * e))]
          rw [← h16, Int.mul_comm y e, Int.mul_assoc (4 * 4) (a * a) (e * y)]
    _ = 2 * a * (2 * a * (2 * y * (2 * e))) := by rw [Int.mul_assoc]

theorem bhargava_example_1_form_a :
    symMatDet 1 0 (-4) 9 0 4 = 0 := by decide

theorem bhargava_example_1_form_b :
    symMatDet 1 0 5 0 0 4 = 0 := by decide

theorem bhargava_example_1_adj_a :
    adjPairDet 1 0 (-4) 9 0 4 = 2 * 1 * symMatDet 1 0 (-4) 9 0 4 := by decide

theorem bhargava_example_1_adj_b :
    adjPairDet 1 0 5 0 0 4 = 2 * 1 * symMatDet 1 0 5 0 0 4 := by decide

theorem quartic_desnanot_witness_general_1 :
    adjPairDet 1 3 (-2) 5 7 (-4) = 2 * 1 * symMatDet 1 3 (-2) 5 7 (-4) := by decide

theorem quartic_desnanot_witness_general_2 :
    adjPairDet 2 (-1) 3 4 (-5) 6 = 2 * 2 * symMatDet 2 (-1) 3 4 (-5) 6 := by decide

theorem quartic_desnanot_witness_general_3 :
    adjPairDet (-3) 2 5 (-1) 4 (-2) = 2 * (-3) * symMatDet (-3) 2 5 (-1) 4 (-2) := by decide

theorem quartic_desnanot_witness_general_4 :
    adjPairDet 5 (-3) 1 (-2) 6 3 = 2 * 5 * symMatDet 5 (-3) 1 (-2) 6 3 := by decide

theorem binary_disc_scale (k a b c : Int) :
    binaryDisc (k * a) (k * b) (k * c) = k * k * binaryDisc a b c := by
  dsimp [binaryDisc]
  have h1 : (k * b) * (k * b) = k * k * (b * b) := by
    rw [Int.mul_assoc k b (k * b), Int.mul_left_comm b k b, ← Int.mul_assoc k k (b * b)]
  have h2 : 4 * (k * a) * (k * c) = k * k * (4 * a * c) := by
    rw [Int.mul_assoc 4 (k * a) (k * c), Int.mul_left_comm (k * a) k c]
    rw [Int.mul_assoc k a c, Int.mul_left_comm 4 k (k * (a * c))]
    rw [Int.mul_left_comm 4 k (a * c), ← Int.mul_assoc k k (4 * (a * c))]
    rw [← Int.mul_assoc 4 a c]
  rw [h1, h2, ← Int.mul_sub]

theorem binary_disc_neg (a b c : Int) :
    binaryDisc (-a) (-b) (-c) = binaryDisc a b c := by
  dsimp [binaryDisc]
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [Int.mul_neg (4 * (-a)) c]
  have h4 : 4 * (-a) = -(4 * a) := Int.mul_neg 4 a
  rw [h4, Int.neg_mul, Int.neg_neg]

theorem sym_mat_det_transpose_diag (a y e : Int) :
    symMatDet a 0 0 y 0 e = 8 * a * y * e := by
  dsimp [symMatDet, det3]
  rw [Int.mul_zero, Int.sub_zero, Int.zero_mul, Int.sub_zero, Int.zero_mul, Int.add_zero]
  calc
    2 * a * (2 * y * (2 * e))
        = 2 * (a * (2 * (y * (2 * e)))) := by
          rw [Int.mul_assoc 2 a (2 * y * (2 * e)), Int.mul_assoc 2 y (2 * e)]
    _ = 2 * (2 * (a * (2 * (y * e)))) := by
          rw [Int.mul_left_comm a 2 (y * (2 * e)), Int.mul_left_comm y 2 e]
    _ = 2 * 2 * 2 * (a * (y * e)) := by
          rw [Int.mul_left_comm a 2 (y * e)]
          rw [← Int.mul_assoc 2 2 (2 * (a * (y * e))), ← Int.mul_assoc (2 * 2) 2 (a * (y * e))]
    _ = 8 * a * y * e := by
          have h8 : (2 : Int) * 2 * 2 = 8 := rfl
          rw [h8, ← Int.mul_assoc 8 a (y * e), ← Int.mul_assoc (8 * a) y e]

theorem form_height_nonneg (a y e : Int) :
    0 ≤ formHeightBound a y e := by
  dsimp [formHeightBound]
  exact Int.add_nonneg (Int.add_nonneg (int_sq_nonneg a) (int_sq_nonneg y)) (int_sq_nonneg e)

theorem binary_disc_square_bound (a c : Int) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    binaryDisc a 0 c ≤ 0 := by
  dsimp [binaryDisc]
  have h4 : 0 ≤ 4 * a * c := Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 4) ha) hc
  have hneg : -(4 * a * c) ≤ 0 := by
    rw [← Int.neg_zero]
    exact Int.neg_le_neg h4
  rw [Int.zero_sub]
  exact hneg

theorem d4_cubic_resolvent_pair_sum_witness :
    adjPairDet 1 0 (-4) 9 0 4 + adjPairDet 1 0 5 0 0 4 = 0 := by decide

theorem d4_quartic_x2_plus1_x2_plus4_trace_diff :
    (-4 + 9) - (5 + 0) = 0 := by decide

theorem adj_pair_zero_disc_witness :
    binaryDisc 1 (-4) 4 = 0 := by decide

theorem resolvent_coeff_zero_witness :
    resolventCoeff2 1 0 0 1 (-1) = 0 := by decide

theorem form_height_strict_pos_unit :
    0 < formHeightBound 1 0 0 := by decide

theorem d4_quadratic_pair_invariant_witness :
    binaryDisc 1 0 (-4) = 16 := by decide

end CountingD4QuarticPolynomials
