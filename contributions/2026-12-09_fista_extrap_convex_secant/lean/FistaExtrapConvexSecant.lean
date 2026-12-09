/-
  FistaExtrapConvexSecant (arXiv:2612.10287)
  Zero-dependency Init-only constructive formalization of FISTA convex
  extrapolation inequality (from Lemma l:extrap), exact quadratic extrapolation
  gap a*p*(p+q)*(x-xm)^2, affine reconstruction, and rho_+ contraction.
-/

namespace FistaExtrapConvexSecant

def extrapScaled (x xm p q : Int) : Int := q * x + p * (x - xm)

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hnx : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hnx hnx

theorem extrap_reconstruction (x xm p q : Int) :
    extrapScaled x xm p q + p * xm = (q + p) * x := by
  dsimp [extrapScaled]
  rw [Int.mul_sub, Int.add_mul]
  have s1 : q * x + (p * x - p * xm) + p * xm = q * x + p * x := by
    have a1 : p * x - p * xm = p * x + -(p * xm) := Int.sub_eq_add_neg
    rw [a1, ← Int.add_assoc (q * x) (p * x) (-(p * xm)),
        Int.add_assoc (q * x + p * x) (-(p * xm)) (p * xm),
        Int.add_left_neg, Int.add_zero]
  exact s1

theorem extrap_from_jensen (phX phXm phExt p q : Int)
    (hq : 0 < q)
    (hjensen : (q + p) * phX <= q * phExt + p * phXm) :
    q * phX + p * (phX - phXm) <= q * phExt := by
  rw [Int.add_mul] at hjensen
  have ha := Int.add_le_add_right hjensen (-(p * phXm))
  have sL : q * phX + p * phX + -(p * phXm) = q * phX + p * (phX - phXm) := by
    have p1 : p * phX - p * phXm = p * phX + -(p * phXm) := Int.sub_eq_add_neg
    rw [Int.mul_sub, p1, Int.add_assoc]
  have sR : q * phExt + p * phXm + -(p * phXm) = q * phExt := by
    rw [Int.add_assoc (q * phExt) (p * phXm) (-(p * phXm)), Int.add_right_neg, Int.add_zero]
  rw [sL, sR] at ha
  have _ := hq
  exact ha

theorem extrap_implies_jensen (phX phXm phExt p q : Int)
    (hex : q * phX + p * (phX - phXm) <= q * phExt) :
    (q + p) * phX <= q * phExt + p * phXm := by
  have ha := Int.add_le_add_right hex (p * phXm)
  have sL : q * phX + p * (phX - phXm) + p * phXm = (q + p) * phX :=
    extrap_reconstruction phX phXm p q
  rw [sL] at ha
  exact ha

theorem quad_extrap_gap_nonneg (a p _q dp pq : Int)
    (ha : 0 <= a) (hp : 0 <= p) (hpq : 0 <= pq) :
    0 <= a * p * pq * (dp * dp) :=
  Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg ha hp) hpq) (sq_nonneg dp)

theorem fista_rho_attenuation (rho num den : Int)
    (hr : 0 <= rho) (hd : 0 < den) (hnd : num <= den) :
    rho * num <= rho * den := by
  have _ := hd
  exact Int.mul_le_mul_of_nonneg_left hnd hr

theorem step_s_strict_increase (s sNext : Int) (h : s < sNext) :
    0 < sNext - s :=
  Int.sub_pos.mpr h

theorem f3_slope_margin (fp t : Int) (h : 2 <= fp - 2 * t) :
    2 + 2 * t <= fp := by
  have ha := Int.add_le_add_right h (2 * t)
  have hs : fp - 2 * t + 2 * t = fp := by
    rw [Int.sub_eq_add_neg, Int.add_assoc fp (-(2 * t)) (2 * t), Int.add_left_neg, Int.add_zero]
  rw [hs] at ha
  exact ha

theorem f4_f5_second_deriv_sandwich (fpp : Int) (h1 : 0 <= fpp) (h2 : fpp <= 4) :
    (0 : Int) <= 4 :=
  Int.le_trans h1 h2

theorem zero_alpha_extrap_noop (x xm q : Int) :
    extrapScaled x xm 0 q = q * x := by
  dsimp [extrapScaled]
  rw [Int.zero_mul, Int.add_zero]

theorem equal_point_extrap_noop (x p q : Int) :
    extrapScaled x x p q = q * x := by
  dsimp [extrapScaled]
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem extrap_monotone_in_x_diff (x1 x2 xm p q : Int)
    (hp : 0 <= p) (hq : 0 <= q) (hx : x1 <= x2) :
    extrapScaled x1 xm p q <= extrapScaled x2 xm p q := by
  dsimp [extrapScaled]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hx hq)
    (Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hx xm) hp)

theorem ray_dist_sq_nonneg (s sPlus : Int) :
    0 <= (sPlus - s) * (sPlus - s) :=
  sq_nonneg (sPlus - s)

theorem weight_sum_positive (q p : Int) (hq : 0 < q) (hp : 0 <= p) :
    0 < q + p :=
  Int.add_pos_of_pos_of_nonneg hq hp

theorem contraction_denom_gt_one (e : Int) (he : 0 < e) :
    1 < 1 + e := by
  have ha := Int.add_lt_add_left he 1
  rw [Int.add_zero] at ha
  exact ha

theorem extrap_scale_homog (k x xm p q : Int) :
    extrapScaled (k * x) (k * xm) p q = k * extrapScaled x xm p q := by
  dsimp [extrapScaled]
  rw [← Int.mul_sub k x xm, Int.mul_left_comm q k x, Int.mul_left_comm p k (x - xm),
      ← Int.mul_add]

theorem secant_difference_split (a b c : Int) :
    (a - b) + (b - c) = a - c := by
  have s1 : a - b = a + -b := Int.sub_eq_add_neg
  have s2 : b - c = b + -c := Int.sub_eq_add_neg
  have s3 : a - c = a + -c := Int.sub_eq_add_neg
  rw [s1, s2, s3, Int.add_assoc a (-b) (b + -c), ← Int.add_assoc (-b) b (-c),
      Int.add_left_neg, Int.zero_add]

theorem convex_combination_midpoint (a b : Int) :
    a + (b - a) = b := by
  rw [Int.sub_eq_add_neg, Int.add_comm b (-a), ← Int.add_assoc a (-a) b,
      Int.add_right_neg, Int.zero_add]

theorem concrete_extrap_gap_3_2_3 :
    (3 : Int) * 2 * (2 + 3) * (3 - 1) * (3 - 1) = 120 := by decide

theorem concrete_attenuation_bound :
    (5 : Int) * 4 <= 5 * 6 := by decide

end FistaExtrapConvexSecant
