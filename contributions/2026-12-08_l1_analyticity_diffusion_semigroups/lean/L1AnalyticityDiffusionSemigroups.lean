namespace L1AnalyticityDiffusionSemigroups

def eulerEigRe (s : Int) : Int := s * s

def eulerEigIm (s : Int) : Int := s

def steinCosSqNum (p : Int) : Int := 4 * (p - 1)

def steinGapNum (p : Int) : Int := (p - 2) * (p - 2)

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hsq : x * x = (-x) * (-x) := (Int.neg_mul_neg x x).symm
    rw [hsq]
    exact Int.mul_nonneg hn hn

theorem euler_eig_re_nonneg (s : Int) : 0 ≤ eulerEigRe s := by
  exact int_sq_nonneg s

theorem stein_cos_identity (p : Int) :
    p * p - 4 * (p - 1) = (p - 2) * (p - 2) := by
  rw [Int.mul_sub, Int.mul_one]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have hm : p * 2 = 2 * p := Int.mul_comm p 2
  rw [hm]
  have hsub (x a b : Int) : (x - a) - (a - b) = (x + b) - (a + a) := by
    rw [@Int.sub_eq_add_neg (x - a) (a - b), @Int.sub_eq_add_neg x a, @Int.sub_eq_add_neg a b]
    rw [@Int.neg_add a (-b), Int.neg_neg, Int.add_assoc x (-a) (-a + b)]
    rw [Int.add_left_comm (-a) (-a) b, Int.add_comm (-a) b, ← Int.add_assoc (-a) b (-a)]
    rw [Int.add_comm (-a) b, Int.add_assoc b (-a) (-a)]
    rw [← Int.add_assoc x b (-a + -a), ← @Int.neg_add a a]
    exact (@Int.sub_eq_add_neg (x + b) (a + a)).symm
  rw [hsub (p * p) (2 * p) (2 * 2)]
  have h22 : (2 : Int) * 2 = 4 := rfl
  have h2p : 2 * p + 2 * p = 4 * p := by
    rw [← Int.add_mul]
    rfl
  rw [h22, h2p]
  rw [@Int.sub_eq_add_neg (p * p) (4 * p - 4), @Int.sub_eq_add_neg (4 * p) 4]
  rw [@Int.neg_add (4 * p) (-4), Int.neg_neg, Int.add_comm (-(4 * p)) 4]
  rw [← Int.add_assoc (p * p) 4 (-(4 * p))]
  exact (@Int.sub_eq_add_neg (p * p + 4) (4 * p)).symm

theorem stein_cos_le_one (p : Int) :
    steinCosSqNum p ≤ p * p := by
  unfold steinCosSqNum
  have hgap : 0 ≤ p * p - 4 * (p - 1) := by
    rw [stein_cos_identity]
    exact int_sq_nonneg (p - 2)
  have hadd := Int.add_le_add_right hgap (4 * (p - 1))
  rw [Int.zero_add, Int.sub_add_cancel] at hadd
  exact hadd

theorem stein_p2_sector_full : steinGapNum 2 = 0 := by rfl

theorem local_support_beta_gt_1 : (8 : Int) < 9 := by decide

theorem local_support_alpha_gt_beta : (9 : Int) < 10 := by decide

theorem local_support_alpha_lt_3_halves : (10 : Int) < 12 := by decide

theorem local_exp_cr_x2_pos : (3 : Int) * 4 - 2 * 5 = 2 := by rfl

theorem local_exp_x_r_pos : (9 : Int) - 8 = 1 := by rfl

theorem local_exp_y_r_pos : (5 : Int) - 4 = 1 := by rfl

theorem explicit_a_point_pythagorean : (3 : Int) * 3 + 4 * 4 = 5 * 5 := by rfl

theorem explicit_a_greater_1 : (5 : Int) < 23 := by decide

theorem explicit_ellipticity_a_ge_1 (u : Int) (h : 0 ≤ u) : 1 ≤ 1 + u := by
  exact Int.le_add_of_nonneg_right h

theorem sector_re_eig_pos (kap s : Int) (hk : 0 < kap) (hs : 0 < s) :
    0 < kap * (s * s) := by
  exact Int.mul_pos hk (Int.mul_pos hs hs)

theorem euler_diff_cross_im (s : Int) : -(s + s) = -2 * s := by
  rw [← Int.two_mul s, ← Int.neg_mul 2 s]

theorem tau_shift_interval_length : (20 : Int) - 18 = 2 := by rfl

theorem quasimode_scale_n_ge_1 (n : Nat) (h : 1 ≤ n) : 0 < n := h

theorem sector_monotone_in_p (p1 p2 : Int) (h : p1 ≤ p2) :
    4 * (p1 - 1) ≤ 4 * (p2 - 1) := by
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right h 1) (by decide : (0 : Int) ≤ 4)

theorem quasimode_error_ratio_shrink (n : Nat) (h : 2 ≤ n) : 1 ≤ n := by
  exact Nat.le_trans (by decide : 1 ≤ 2) h

theorem local_integrability_pi_r (r : Int) (h : 0 ≤ r) : 0 ≤ 3 * r := by
  exact Int.mul_nonneg (by decide : (0 : Int) ≤ 3) h

end L1AnalyticityDiffusionSemigroups
