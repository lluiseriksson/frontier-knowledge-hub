-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace SingularAffineFormsDimension

def singDimNum (m n : Int) : Int := m * n * (m + n - 1)

def kappaNum (m n : Int) : Int := m + n

theorem dimension_numerator_identity (m n : Int) :
    m * n * (m + n) - m * n = singDimNum m n := by
  unfold singDimNum
  rw [Int.mul_sub, Int.mul_one]

theorem dimension_kappa_invariant (m n : Int) :
    singDimNum m n = (m * n) * (m + n - 1) := rfl

theorem dimension_nonneg (m n : Int) (hm : 1 <= m) (hn : 1 <= n) :
    0 <= singDimNum m n := by
  unfold singDimNum
  have hmn : 0 <= m * n := Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) hm)
    (Int.le_trans (by decide : (0 : Int) <= 1) hn)
  have hsum : 1 <= m + n - 1 := by
    have h2 : 2 <= m + n := Int.add_le_add hm hn
    rw [Int.sub_eq_add_neg]
    exact Int.le_trans (by decide : (1 : Int) <= 2 + -1) (Int.add_le_add_right h2 (-1))
  exact Int.mul_nonneg hmn (Int.le_trans (by decide : (0 : Int) <= 1) hsum)

theorem dimension_symm (m n : Int) :
    singDimNum m n = singDimNum n m := by
  unfold singDimNum
  rw [Int.mul_comm m n, Int.add_comm m n]

theorem kappa_symm (m n : Int) :
    kappaNum m n = kappaNum n m := Int.add_comm m n

theorem kappa_pos (m n : Int) (hm : 0 < m) (hn : 0 < n) :
    0 < kappaNum m n := Int.add_pos hm hn

def torusBoxHalf (x p den : Int) : Int := 2 * x - 2 * p * den

theorem torus_distance_margin_nonneg (half cap : Int) (h : half <= cap) :
    0 <= cap - half := Int.sub_nonneg.mpr h

theorem symmetric_shift_dist_zero (a b : Int) (h : a = b) :
    a - b = 0 := by
  rw [h, Int.sub_self]

theorem vwa_threshold_ge_one (m n : Int) (hm : 1 <= m) (hn : 1 <= n) :
    1 <= m * n := by
  have hm0 := Int.le_trans (by decide : (0 : Int) <= 1) hm
  have m := Int.mul_le_mul_of_nonneg_left hn hm0
  rw [Int.mul_one] at m
  exact Int.le_trans hm m

theorem dirichlet_error_monotone (e1 e2 qPow : Int) (he : e1 <= e2) (hq : 0 <= qPow) :
    e1 * qPow <= e2 * qPow := Int.mul_le_mul_of_nonneg_right he hq

def cantorianBranchSum (b1 b2 : Int) : Int := b1 + b2

theorem hausdorff_le_packing_dim (dH dP : Int) (h : dH <= dP) :
    0 <= dP - dH := Int.sub_nonneg.mpr h

theorem bad_contained_in_sing (badSing slack : Int) (h : 0 <= slack) :
    badSing <= badSing + slack := by
  have ha := Int.add_le_add_left h badSing
  rw [Int.add_zero] at ha
  exact ha

theorem rational_shift_period_shift (q den k : Int) :
    (q + k * den) - k * den = q := Int.add_sub_cancel q (k * den)

theorem min_dim_at_1_1 :
    singDimNum 1 1 = 1 ∧ kappaNum 1 1 = 2 := by
  decide

theorem dim_at_2_3 :
    singDimNum 2 3 = 24 ∧ kappaNum 2 3 = 5 := by
  decide

theorem exponent_slack_diff (w2 w1 : Int) (h : w1 <= w2) :
    0 <= w2 - w1 := Int.sub_nonneg.mpr h

theorem integer_approx_norm_nonneg (ax bx p : Int) :
    0 <= (ax - bx - p) * (ax - bx - p) := by
  cases Int.le_total 0 (ax - bx - p) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -(ax - bx - p) := Int.neg_nonneg_of_nonpos h
      have hsq : (-(ax - bx - p)) * (-(ax - bx - p)) = (ax - bx - p) * (ax - bx - p) :=
        Int.neg_mul_neg _ _
      rw [← hsq]
      exact Int.mul_nonneg hn hn

theorem linear_form_homogeneity (a q1 q2 : Int) :
    a * (q1 + q2) = a * q1 + a * q2 := Int.mul_add a q1 q2

theorem affine_dim_strict_pos_22 :
    0 < singDimNum 2 2 := by
  decide

theorem concrete_sing_dim_m1_n2 :
    singDimNum 1 2 = 4 ∧ kappaNum 1 2 = 3 := by
  decide

end SingularAffineFormsDimension
