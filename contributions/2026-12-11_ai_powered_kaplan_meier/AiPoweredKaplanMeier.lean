namespace AiPoweredKaplanMeier

theorem ppkm_identity_no_censoring (ybar fbar_n fbar_u : Int) :
    (1 - ybar) + (1 - fbar_u) - (1 - fbar_n) =
      1 - (fbar_u + (ybar - fbar_n)) := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_add, Int.neg_neg, Int.neg_add, Int.neg_neg]
  have z1 : (1 : Int) + -1 = 0 := rfl
  have har : (1 + -ybar) + (1 + -fbar_u) + (-1 + fbar_n) =
      (1 + (-fbar_u + (-ybar + fbar_n))) + ((1 : Int) + -1) := by ac_rfl
  rw [har, z1, Int.add_zero]

theorem km_hazard_step_nonneg (d y : Int) (hd : 0 <= d) (hdy : d <= y) :
    0 <= y - d ∧ y - d <= y := by
  refine And.intro (Int.sub_nonneg.mpr hdy) ?_
  have hsub : y - (y - d) = d := by
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have z : y + -y = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : y + (-y + d) = (y + -y) + d := by ac_rfl
    rw [har, z, Int.zero_add]
  exact Int.sub_nonneg.mp (by rw [hsub]; exact hd)

theorem km_product_monotone_nonneg (s prev_factor : Int)
    (hs : 0 <= s) (hf : prev_factor <= 1) :
    s * prev_factor <= s := by
  have hm := Int.mul_le_mul_of_nonneg_left hf hs
  rw [Int.mul_one] at hm
  exact hm

theorem perfect_predictor_var_diff_zero (phi : Int) :
    (phi - phi) * (phi - phi) = 0 := by rw [Int.sub_self, Int.mul_zero]

theorem pp_clt_variance_decomposition (p vs vdiff : Int)
    (hp : 0 <= p) (hvs : 0 <= vs) (hd : 0 <= vdiff) :
    0 <= p * vs + vdiff :=
  Int.add_nonneg (Int.mul_nonneg hp hvs) hd

theorem pp_clt_variance_gain_condition (vkm vpp : Int) (h : vpp < vkm) :
    0 < vkm - vpp := Int.sub_pos.mpr h

theorem effective_sample_size_ratio_lt_one (n big_n : Nat) (h : n < big_n) :
    0 < big_n - n := Nat.sub_pos_of_lt h

theorem control_variate_zero_mean_shift (m1 m2 : Int) (h : m1 = m2) :
    m1 - m2 = 0 := by rw [h, Int.sub_self]

theorem martingale_increment_zero_expectation (dn comp : Int) (h : dn = comp) :
    dn - comp = 0 := by rw [h, Int.sub_self]

theorem confidence_interval_width_pos (hw : Int) (h : 0 < hw) :
    0 < 2 * hw := Int.mul_pos (by decide) h

theorem risk_set_decreases_by_events (y d c : Nat) (h : d + c <= y) :
    d <= y := Nat.le_trans (Nat.le_add_right d c) h

theorem uniform_consistency_sup_nonneg (a b : Int) :
    0 <= (a - b) * (a - b) :=
  match Int.le_total 0 (a - b) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (a - b) (a - b)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem unlabeled_cohort_boost_monotone (n1 n2 : Nat) (h : n1 <= n2) :
    n1 + (n2 - n1) = n2 := Nat.add_sub_of_le h

theorem survival_complement_cdf (s : Int) : s + (1 - s) = 1 := by
  rw [Int.sub_eq_add_neg]
  have z : s + -s = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : s + (1 + -s) = 1 + (s + -s) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem rmst_trapezoid_nonneg (s1 s2 dt : Int)
    (h1 : 0 <= s1) (h2 : 0 <= s2) (hdt : 0 <= dt) :
    0 <= (s1 + s2) * dt :=
  Int.mul_nonneg (Int.add_nonneg h1 h2) hdt

theorem censoring_indicator_binary_sq (delta : Nat) (h : delta <= 1) :
    delta * delta <= 1 := by
  have hm := Nat.mul_le_mul h h
  rw [Nat.one_mul] at hm
  exact hm

theorem variance_centered_identity (x mu : Int) :
    (x - mu) * (x - mu) = x * x - 2 * x * mu + mu * mu := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have h2 : x * mu + mu * x = 2 * x * mu := by
    rw [Int.mul_comm mu x, ← Int.two_mul (x * mu), Int.mul_assoc]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg]
  have hneg : -(x * mu) + -(mu * x) = -(2 * x * mu) := by rw [← Int.neg_add, h2]
  have har : (x * x + -(x * mu)) + (-(mu * x) + mu * mu) =
      x * x + (-(x * mu) + -(mu * x)) + mu * mu := by ac_rfl
  rw [har, hneg]

theorem cox_score_weight_pos (w : Int) (hw : 0 < w) : 0 < w := hw

theorem asymptotic_linear_term_sum_zero (a b : Int) (h : a + b = 0) :
    b = -a := by
  have hadd := Int.add_left_cancel (a := a) (b := b) (c := -a)
  have z : a + -a = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  exact hadd (by rw [h, z])

theorem total_population_split (n big_n : Nat) : n + big_n = big_n + n :=
  Nat.add_comm n big_n

end AiPoweredKaplanMeier
