namespace ConformalUncertainty3dgs

private theorem sq_nonneg (x : Int) : 0 <= x * x :=
  match Int.le_total 0 x with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem two_splat_variance_nonneg (w1 w2 c1 c2 : Int) (hw1 : 0 <= w1) (hw2 : 0 <= w2) :
    (w1 * c1 + w2 * c2) * (w1 * c1 + w2 * c2) <= (w1 + w2) * (w1 * (c1 * c1) + w2 * (c2 * c2)) := by
  have hid : (w1 + w2) * (w1 * (c1 * c1) + w2 * (c2 * c2)) =
      (w1 * c1 + w2 * c2) * (w1 * c1 + w2 * c2) + w1 * w2 * ((c1 - c2) * (c1 - c2)) := by
    have hl : (w1 + w2) * (w1 * (c1 * c1) + w2 * (c2 * c2)) =
        (w1 * w1) * (c1 * c1) + w1 * w2 * (c1 * c1 + c2 * c2) + (w2 * w2) * (c2 * c2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add]
      ac_rfl
    have hr : (w1 * c1 + w2 * c2) * (w1 * c1 + w2 * c2) =
        (w1 * w1) * (c1 * c1) + w1 * w2 * (2 * (c1 * c2)) + (w2 * w2) * (c2 * c2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.two_mul (c1 * c2), Int.mul_add]
      ac_rfl
    have hsq : w1 * w2 * ((c1 - c2) * (c1 - c2)) + w1 * w2 * (2 * (c1 * c2)) =
        w1 * w2 * (c1 * c1 + c2 * c2) := by
      rw [← Int.mul_add]
      have hs : (c1 - c2) * (c1 - c2) + 2 * (c1 * c2) = c1 * c1 + c2 * c2 := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm c2 c1]
        rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
        rw [Int.two_mul (c1 * c2)]
        have z : c1 * c2 + -(c1 * c2) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
        have har : (c1 * c1 + -(c1 * c2) + (-(c1 * c2) + c2 * c2)) + (c1 * c2 + c1 * c2) =
            (c1 * c2 + -(c1 * c2)) + (c1 * c2 + -(c1 * c2)) + (c1 * c1 + c2 * c2) := by ac_rfl
        rw [har, z, Int.zero_add, Int.zero_add]
      rw [hs]
    rw [hl, hr, ← hsq]
    ac_rfl
  rw [hid]
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.mul_nonneg hw1 hw2) (sq_nonneg (c1 - c2)))

theorem constant_color_zero_variance (w1 w2 c : Int) :
    (w1 + w2) * (w1 * (c * c) + w2 * (c * c)) - (w1 * c + w2 * c) * (w1 * c + w2 * c) = 0 := by
  rw [← Int.add_mul w1 w2 (c * c), ← Int.add_mul w1 w2 c]
  have heq : (w1 + w2) * ((w1 + w2) * (c * c)) = ((w1 + w2) * c) * ((w1 + w2) * c) := by ac_rfl
  rw [heq, Int.sub_self]

theorem rgb_mean_variance_nonneg (vr vg vb : Int) (hr : 0 <= vr) (hg : 0 <= vg) (hb : 0 <= vb) :
    0 <= vr + vg + vb :=
  Int.add_nonneg (Int.add_nonneg hr hg) hb

theorem conformal_interval_centered (chat rad : Int) (hr : 0 <= rad) :
    chat - rad <= chat + rad := by
  have h1 : chat - rad <= chat := by
    rw [Int.sub_eq_add_neg]
    have hneg : -rad <= 0 := Int.neg_nonpos_of_nonneg hr
    have hadd : chat + -rad <= chat + 0 := Int.add_le_add_left hneg chat
    rw [Int.add_zero] at hadd
    exact hadd
  exact Int.le_trans h1 (Int.le_add_of_nonneg_right hr)

theorem conformal_interval_width_double (rad : Int) :
    (0 : Int) + rad + rad = 2 * rad := by
  rw [Int.zero_add, Int.two_mul]

theorem conformal_width_monotone_in_u (u1 u2 q : Int) (hu : u1 <= u2) (hq : 0 <= q) :
    u1 * q <= u2 * q :=
  Int.mul_le_mul_of_nonneg_right hu hq

theorem conformal_coverage_rank_sample19 : (18 : Nat) * 10 = 9 * 20 := rfl

theorem conformal_coverage_rank_sample49 : (45 : Nat) * 10 = 9 * 50 := rfl

theorem conformal_coverage_rank_sample99 : (90 : Nat) * 10 = 9 * 100 := rfl

theorem depth_uncertainty_nonneg (w z1 z2 : Int) (hw : 0 <= w) :
    0 <= w * ((z1 - z2) * (z1 - z2)) :=
  Int.mul_nonneg hw (sq_nonneg (z1 - z2))

theorem splat_weight_sum_pos (w1 w2 : Int) (h1 : 0 < w1) (h2 : 0 <= w2) :
    0 < w1 + w2 :=
  Int.lt_of_lt_of_le h1 (Int.le_add_of_nonneg_right h2)

theorem gaussian_alpha_unit_bounded (a : Int) (h1 : 0 <= a) (h2 : a <= 1) :
    0 <= a ∧ a <= 1 :=
  And.intro h1 h2

theorem conformal_quantile_nonneg (s : Int) (h : 0 <= s) : 0 <= s * 1 := by
  rw [Int.mul_one]
  exact h

theorem active_view_selection_gain (u_max u_min : Int) (h : u_min < u_max) :
    0 < u_max - u_min :=
  Int.sub_pos.mpr h

theorem pruning_risk_below_budget (r budget : Int) (h : r <= budget) :
    0 <= budget - r :=
  Int.sub_nonneg.mpr h

theorem three_color_channels : (1 : Nat) + 1 + 1 = 3 := rfl

theorem free_space_threshold_pos (tau : Int) (h : 0 < tau) : 0 < 2 * tau :=
  Int.mul_pos (by decide) h

theorem exchangeability_rank_bound (k n : Nat) (h : k <= n) : k <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem pixel_variance_sum_symmetric (a b : Int) : a + b = b + a := Int.add_comm a b

theorem calibration_set_nonempty (n : Nat) : 0 < n + 1 := Nat.succ_pos n

end ConformalUncertainty3dgs
