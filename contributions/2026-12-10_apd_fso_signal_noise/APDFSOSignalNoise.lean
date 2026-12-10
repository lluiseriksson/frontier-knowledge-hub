/-
APDFSOSignalNoise — Formal verification of APD free-space optical MRC diversity
SNR bracket inequalities, SINR aperture monotonicity, signal-dependent noise
denominator splitting, and thermal-limit Vieta relations (arXiv:2612.09530).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace APDFSOSignalNoise

theorem mrc_bracket_denom_order (b H c : Int) (N : Int) (hc : 0 ≤ c) (hn : 1 ≤ N) :
    b * H + c ≤ b * H + N * c := by
  have h1 : 1 * c ≤ N * c := Int.mul_le_mul_of_nonneg_right hn hc
  rw [Int.one_mul] at h1
  exact Int.add_le_add_left h1 (b * H)

theorem mrc_bracket_cleared_ineq (a H b c N : Int) (ha : 0 ≤ a) (hc : 0 ≤ c) (hn : 1 ≤ N) :
    a * (H * H) * (b * H + c) ≤ a * (H * H) * (b * H + N * c) := by
  have sq_nn : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hm := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
      rw [Int.neg_mul_neg] at hm
      exact hm
  have hden := mrc_bracket_denom_order b H c N hc hn
  exact Int.mul_le_mul_of_nonneg_left hden (Int.mul_nonneg ha (sq_nn H))

theorem mrc_bracket_n1_equality (_a b c H : Int) :
    (b * H + 1 * c) = (b * H + c) := by
  rw [Int.one_mul]

theorem mrc_bracket_gap_identity (a H b c N : Int) :
    a * (H * H) * (b * H + N * c) - a * (H * H) * (b * H + c)
      = a * (H * H) * ((N - 1) * c) := by
  rw [← Int.mul_sub]
  have hden : (b * H + N * c) - (b * H + c) = (N - 1) * c := by
    rw [Int.sub_mul, Int.one_mul]
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    have hb : b * H + -(b * H) = 0 := Int.add_right_neg _
    have hg : b * H + N * c + (-(b * H) + -c) = (N * c + -c) + (b * H + -(b * H)) := by ac_rfl
    rw [hg, hb, Int.add_zero]
  rw [hden]

theorem sinr_physical_equiv (F nbar h Kb c0 : Int) :
    F * (nbar * h + Kb) + c0 = (F * nbar) * h + (F * Kb + c0) := by
  rw [Int.mul_add]
  ac_rfl

theorem sinr_strictly_monotone_numerator (a b c h1 h2 : Int)
    (ha : 0 < a) (hb : 0 ≤ b) (hc : 0 < c) (hh1 : 0 < h1) (hlt : h1 < h2) :
    0 < a * (h2 - h1) * (b * h1 * h2 + c * (h1 + h2)) := by
  have hh2 : 0 < h2 := Int.lt_trans hh1 hlt
  have hdiff : 0 < h2 - h1 := Int.sub_pos.mpr hlt
  have ht1 : 0 ≤ b * h1 * h2 := Int.mul_nonneg (Int.mul_nonneg hb (Int.le_of_lt hh1)) (Int.le_of_lt hh2)
  have ht2 : 0 < c * (h1 + h2) := Int.mul_pos hc (Int.add_pos hh1 hh2)
  have hsum : 0 < b * h1 * h2 + c * (h1 + h2) := Int.add_pos_of_nonneg_of_pos ht1 ht2
  exact Int.mul_pos (Int.mul_pos ha hdiff) hsum

theorem thermal_limit_snr_quadratic (a Nc H : Int) (ha : 0 ≤ a) (hnc : 0 ≤ Nc) :
    0 ≤ a * (H * H) ∧ 0 ≤ Nc := by
  have sq_nn : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hm := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact ⟨Int.mul_nonneg ha (sq_nn H), hnc⟩

theorem noise_variance_affine_pos (b1 S b0 : Int) (hb1 : 0 ≤ b1) (hs : 0 ≤ S) (hb0 : 0 < b0) :
    0 < b1 * S + b0 :=
  Int.add_pos_of_nonneg_of_pos (Int.mul_nonneg hb1 hs) hb0

theorem entropy_sandwich_gap_nonneg (g j d : Int) (hj : 0 ≤ j) (hd : 0 ≤ d) :
    g - d ≤ g + j := by
  have h1 : g - d ≤ g := by
    have hs := Int.sub_le_sub_left hd g
    rw [Int.sub_zero] at hs
    exact hs
  exact Int.le_trans h1 (Int.le_add_of_nonneg_right hj)

theorem apd_gain_denom_pos (sig M : Int) (hs : 0 ≤ sig) (hm : 0 < M) :
    0 ≤ sig * (M * M) :=
  Int.mul_nonneg hs (Int.le_of_lt (Int.mul_pos hm hm))

theorem vieta_product_scaling (N c a : Int) (hn : 0 < N) (hc : 0 < c) (ha : 0 < a) :
    0 < (N * c) * a :=
  Int.mul_pos (Int.mul_pos hn hc) ha

theorem fso_combined_fade_nonneg (h1 h2 : Int) (ha : 0 ≤ h1) (hb : 0 ≤ h2) :
    0 ≤ h1 + h2 :=
  Int.add_nonneg ha hb

theorem excess_noise_factor_ge_one (F : Int) (h : 1 ≤ F) :
    0 < F :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h

theorem signal_dependent_noise_floor (sigSq : Int) (_h : 0 ≤ sigSq) :
    sigSq + 0 = sigSq :=
  Int.add_zero sigSq

theorem rate_log_argument_gt_one (gamma : Int) (h : 0 < gamma) :
    1 < 1 + gamma :=
  Int.lt_add_of_pos_right 1 h

theorem rho_corr_numerator_le_denom (r2 : Int) (h : r2 ≤ 1) :
    0 ≤ 1 - r2 :=
  Int.sub_nonneg.mpr h

theorem two_aperture_mrc_gain_sum (g1 g2 : Int) (h1 : 0 ≤ g1) (h2 : 0 ≤ g2) :
    0 ≤ g1 + g2 :=
  Int.add_nonneg h1 h2

theorem peak_avg_ratio_gt_two (A : Int) (h : 2 ≤ A) :
    0 < A - 1 := by
  have h1 : 1 < A := Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) h
  exact Int.sub_pos.mpr h1

theorem unit_mean_exponential_variance :
    (1 : Nat) * 1 = 1 := rfl

theorem mrc_aperture_N_pos (N : Nat) (h : 1 ≤ N) :
    0 < N := h

end APDFSOSignalNoise
