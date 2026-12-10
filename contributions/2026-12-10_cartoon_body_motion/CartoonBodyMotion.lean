namespace CartoonBodyMotion

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by
      simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem film_zero_modulation_identity (wh : Int) :
    wh * (1 + 0) + 0 = wh := by
  rw [Int.add_zero, Int.add_zero, Int.mul_one]

theorem residual_skip_step (z h : Int) :
    (z + h) - z = h := by
  rw [Int.add_comm, Int.add_sub_cancel]

theorem two_layer_residual_sum (h0 d1 d2 : Int) :
    (h0 + d1) + d2 = h0 + (d1 + d2) :=
  Int.add_assoc h0 d1 d2

theorem decoder_body_weight_five : (5 : Nat) > 1 :=
  Nat.lt_succ_of_lt (Nat.lt_succ_of_lt (Nat.lt_succ_of_lt (Nat.lt_succ_self 1)))

theorem weighted_mse_nonneg (w e : Int) (hw : 0 <= w) :
    0 <= w * (e * e) :=
  Int.mul_nonneg hw (sq_nonneg e)

theorem body_background_pixel_split (w_body e_body w_bg e_bg : Int)
    (hwb : 0 <= w_body) (hwg : 0 <= w_bg) :
    0 <= w_body * (e_body * e_body) + w_bg * (e_bg * e_bg) :=
  Int.add_nonneg (Int.mul_nonneg hwb (sq_nonneg e_body))
    (Int.mul_nonneg hwg (sq_nonneg e_bg))

theorem one_step_mse_nonneg (e1 e2 : Int) :
    0 <= e1 * e1 + e2 * e2 :=
  Int.add_nonneg (sq_nonneg e1) (sq_nonneg e2)

theorem rollout_horizon_monotone (l_one l_extra : Int) (he : 0 <= l_extra) :
    l_one <= l_one + l_extra :=
  Int.le_add_of_nonneg_right he

theorem sig_zero_freq_match (n : Int) (hn : 0 < n) :
    n - n = 0 := by
  have _hn := hn
  exact Int.sub_self n

theorem body_context_permutation_inv (g1 g2 g3 : Int) :
    g1 + (g2 + g3) = g3 + (g1 + g2) := by
  ac_rfl

theorem latent_prediction_exact_zero (zhat z : Int) (h : zhat = z) :
    (zhat - z) * (zhat - z) = 0 := by
  rw [h, Int.sub_self, Int.mul_zero]

theorem film_scaling_linearity (wh g b : Int) :
    wh * (1 + g) + b = wh + wh * g + b := by
  rw [Int.mul_add, Int.mul_one]

theorem total_loss_combination (l1 l2 l3 : Int)
    (h1 : 0 <= l1) (h2 : 0 <= l2) (h3 : 0 <= l3) :
    0 <= l1 + l2 + l3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem rollout_window_count (l : Nat) (hl : 2 <= l) :
    0 < l - 1 := by
  have hk := Nat.sub_le_sub_right hl 1
  exact Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hk

theorem stop_gradient_copy_invariant (z : Int) :
    z + 0 = z :=
  Int.add_zero z

theorem pixel_weight_sum_bound (nbody nbg ntot : Int)
    (hb : 0 <= nbody) (hg : 0 <= nbg) (ht : nbody + nbg = ntot) :
    5 * nbody + 1 * nbg <= 5 * ntot := by
  rw [<- ht, Int.mul_add, Int.one_mul]
  have h4 : nbg <= 5 * nbg := by
    rw [show (5 : Int) = 1 + 4 by rfl, Int.add_mul, Int.one_mul]
    exact Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.le.intro 4 rfl) hg)
  have _hb := hb
  exact Int.add_le_add_left h4 (5 * nbody)

theorem clip_context_count_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem multi_step_error_dom (e1 e2 e3 : Int) :
    e1 * e1 + e2 * e2 <= e1 * e1 + e2 * e2 + e3 * e3 :=
  Int.le_add_of_nonneg_right (sq_nonneg e3)

theorem sig_norm_sq_nonneg (re im : Int) :
    0 <= re * re + im * im :=
  Int.add_nonneg (sq_nonneg re) (sq_nonneg im)

theorem decoder_gain_five_vs_one : (5 : Int) - 1 = 4 := rfl

end CartoonBodyMotion
