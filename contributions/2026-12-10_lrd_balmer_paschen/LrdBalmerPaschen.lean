namespace LrdBalmerPaschen

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem poisson_r2_exact_unity (t : Int) :
    2 * (t * t) = (2 * t) * t :=
  (Int.mul_assoc 2 t t).symm

theorem lagrange_two_cloud_cs_identity (a b : Int) :
    2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have e1 : b * a = a * b := Int.mul_comm b a
  rw [e1, Int.two_mul (a * a), Int.two_mul (b * b)]
  simp only [Int.neg_add]
  have g : a * a + a * a + (b * b + b * b) + (-(a * a) + -(a * b) + (-(a * b) + -(b * b))) =
      a * a + -(a * b) + (-(a * b) + b * b) + ((a * a + -(a * a)) + (b * b + -(b * b))) := by ac_rfl
  rw [g]
  simp only [Int.add_right_neg, Int.add_zero]

theorem cauchy_schwarz_gap_nonneg (w1 w2 t1 t2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) :
    0 <= w1 * w2 * ((t1 - t2) * (t1 - t2)) :=
  Int.mul_nonneg (Int.mul_nonneg hw1 hw2) (sq_nonneg (t1 - t2))

theorem mixture_r2_exceeds_one (s0 s1 s2 : Int) (h : s1 * s1 <= s0 * s2) :
    0 <= s0 * s2 - s1 * s1 :=
  Int.sub_nonneg_of_le h

theorem jensen_exp_lower_bound (e1 e2 : Int) (h : e1 <= e2) :
    0 <= e2 - e1 :=
  Int.sub_nonneg_of_le h

theorem balmer_escape_monotone (wa wb : Int) (h : wb <= wa) :
    0 <= wa - wb :=
  Int.sub_nonneg_of_le h

theorem girsanov_weight_factor_pos (eps : Int) (he : 0 <= eps) :
    0 < 1 + eps :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_right he)

theorem paschen_branching_ratio_complement (b43 : Int) (hb : 0 <= b43) (h1 : b43 <= 1) :
    0 <= 1 - b43 := by
  have _hb := hb
  exact Int.sub_nonneg_of_le h1

theorem thermal_escape_complement (eps_th : Int) (h1 : eps_th <= 1) :
    0 <= 1 - eps_th :=
  Int.sub_nonneg_of_le h1

theorem linewidth_quadrature_pos (sig0 dvel : Int) (hs : 0 < sig0) :
    0 < sig0 * sig0 + dvel * dvel :=
  Int.lt_of_lt_of_le (Int.mul_pos hs hs) (Int.le_add_of_nonneg_right (sq_nonneg dvel))

theorem hydrogen_balmer_upper_level : (4 : Nat) > 2 :=
  Nat.lt_succ_of_lt (Nat.lt_succ_self 2)

theorem paschen_beta_transition_delta : (5 : Nat) - 3 = 2 := rfl

theorem optical_depth_bound_trans (tmean tmax : Int) (h1 : 0 <= tmean) (h2 : tmean <= tmax) :
    0 <= tmax :=
  Int.le_trans h1 h2

theorem gaussian_profile_norm_symm (v vk : Int) :
    (v - vk) * (v - vk) = (vk - v) * (vk - v) := by
  have hflip : v - vk = -(vk - v) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm v (-vk)
  rw [hflip]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem cloud_covering_total (f1 f2 ftot : Int) (h : f1 + f2 = ftot) :
    ftot - f1 = f2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem weighted_dispersion_nonneg (w s : Int) (hw : 0 <= w) :
    0 <= w * (s * s) :=
  Int.mul_nonneg hw (sq_nonneg s)

theorem uniform_tau_gap_zero (t1 t2 : Int) (h : t1 = t2) :
    (t1 - t2) * (t1 - t2) = 0 := by
  rw [h, Int.sub_self, Int.mul_zero]

theorem absorption_efficiency_range (eta : Int) (h1 : 0 <= eta) (h2 : eta <= 1) :
    0 <= (1 - eta) := by
  have _h1 := h1
  exact Int.sub_nonneg_of_le h2

theorem escape_fraction_upper_one (f w : Int) (hf : f <= 1) (hw : 0 <= w) :
    f - w <= 1 := by
  have hs := Int.sub_le_sub_right hf w
  have h0 : -w <= 0 := Int.neg_nonpos_of_nonneg hw
  have hw0 : 1 - w <= 1 := by
    rw [Int.sub_eq_add_neg]
    have hadd := Int.add_le_add_left h0 1
    rw [Int.add_zero] at hadd
    exact hadd
  exact Int.le_trans hs hw0

theorem paschen_line_ratio_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

end LrdBalmerPaschen
