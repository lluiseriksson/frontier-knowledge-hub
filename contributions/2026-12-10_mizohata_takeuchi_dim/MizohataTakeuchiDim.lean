namespace MizohataTakeuchiDim

theorem cleared_mainjj_beta (m n : Int) (hm : 1 <= m) (hn : 2 <= n) :
    0 <= (m - 1) * (n - 1) :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hm) (Int.sub_nonneg_of_le (Int.le_trans (Int.le.intro 1 rfl) hn))

theorem critical_k2_exponent_denom (n : Int) :
    (n - 1) + 2 = n + 1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc]
  rfl

theorem cleared_pm_integrability (m : Int) (hm : 1 <= m) :
    2 * m < 2 * (m + 1) := by
  rw [Int.mul_add, Int.mul_one]
  have _g := hm
  have ht := Int.add_lt_add_left (Int.le.intro 1 rfl : (0 : Int) < 2) (2 * m)
  rw [Int.add_zero] at ht
  exact ht

theorem tube_supremum_majorizes (wt wsup : Int) (h : wt <= wsup) :
    0 <= wsup - wt :=
  Int.sub_nonneg_of_le h

theorem parseval_weighted_l2_bound (w ef2 c rhs : Int)
    (hw : 0 <= w) (hef : 0 <= ef2) (hb : w * ef2 <= c * rhs) :
    0 <= c * rhs :=
  Int.le_trans (Int.mul_nonneg hw hef) hb

theorem frostman_ball_measure_nonneg (r beta : Int) (hr : 0 <= r) (hb : 0 <= beta) :
    0 <= r * beta :=
  Int.mul_nonneg hr hb

theorem sphere_dimension_n_ge_two (n : Int) (hn : 2 <= n) :
    1 <= n - 1 :=
  Int.sub_le_sub_right hn 1

theorem codimension_m_bound (m n : Int) (hm : m <= n - 1) :
    m + 1 <= n := by
  have ht := Int.add_le_add_right hm 1
  rw [Int.sub_add_cancel] at ht
  exact ht

theorem epsilon_loss_scale_nonneg (eps r : Int) (he : 0 <= eps) (hr : 0 <= r) :
    0 <= eps * r :=
  Int.mul_nonneg he hr

theorem x_ray_tube_sum_bound (w1 w2 wt : Int) (h : w1 + w2 <= wt) :
    w2 + w1 <= wt := by
  rw [Int.add_comm]
  exact h

theorem parabolic_cone_k_range (k n : Int) (hk : 1 <= k) (hkn : k <= n - 1) :
    1 <= n - 1 :=
  Int.le_trans hk hkn

theorem radius_ball_gt_one (r : Int) (hr : 2 <= r) :
    1 < r :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hr

theorem weight_nonneg_lebesgue (w : Int) (hw : 0 <= w) :
    0 <= w + 0 := by
  rw [Int.add_zero]
  exact hw

theorem multilinear_m1_beta_one : (1 : Int) - 1 = 0 := rfl

theorem m1_pm_equals_four : 2 * ((1 : Int) + 1) = 4 := rfl

theorem n3_best_loss_half_num : (3 : Int) - 1 = 2 := rfl

theorem n3_best_loss_half_den : (3 : Int) + 1 = 4 := rfl

theorem ball_intersection_shrink (m1 m2 : Int) (h : m1 <= m2) :
    0 <= m2 - m1 :=
  Int.sub_nonneg_of_le h

theorem Fourier_extension_norm_sq (f1 f2 : Int) (h1 : 0 <= f1) (h2 : 0 <= f2) :
    0 <= f1 + f2 :=
  Int.add_nonneg h1 h2

theorem zero_weight_integral_null : (0 : Int) * 16 = 0 := rfl

end MizohataTakeuchiDim
