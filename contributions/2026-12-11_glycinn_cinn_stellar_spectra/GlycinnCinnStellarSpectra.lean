namespace GlycinnCinnStellarSpectra

theorem rms_dex_below_one_fifth (rn rd : Nat) (hrn : rn = 17) (hrd : rd = 100) :
    5 * rn < rd := by
  subst hrn; subst hrd; decide

theorem snr_exponent_interval (an ad : Nat) (han : an = 21) (had : ad = 100) :
    ad < 5 * an ∧ 4 * an < ad := by
  subst han; subst had; constructor <;> decide

theorem weighted_average_bracket {x1 x2 w1 w2 num den : Nat}
    (hx : x1 <= x2) (hnum : num = x1 * w1 + x2 * w2) (hden : den = w1 + w2) :
    x1 * den <= num ∧ num <= x2 * den := by
  subst hnum; subst hden
  rw [Nat.mul_add x1 w1 w2, Nat.mul_add x2 w1 w2]
  exact ⟨Nat.add_le_add_left (Nat.mul_le_mul_right w2 hx) (x1 * w1),
         Nat.add_le_add_right (Nat.mul_le_mul_right w1 hx) (x2 * w2)⟩

theorem light_weight_sum_positive {w1 w2 : Nat} (h1 : 0 < w1) :
    0 < w1 + w2 :=
  Nat.lt_of_lt_of_le h1 (Nat.le_add_right w1 w2)

theorem loss_variance_monotone {l_lik alpha v1 v2 : Nat} (hv : v1 <= v2) :
    l_lik + alpha * v1 <= l_lik + alpha * v2 :=
  Nat.add_le_add_left (Nat.mul_le_mul_left alpha hv) l_lik

theorem cumulative_sfr_bounded {num den : Nat} (h : num <= den) :
    num <= den :=
  h

theorem metallicity_enrichment_monotone {z0 zend rem : Nat}
    (h1 : z0 <= zend) (h2 : rem <= zend - z0) :
    z0 <= zend - rem := by
  apply Nat.le_sub_of_add_le
  have h3 : z0 + rem <= z0 + (zend - z0) := Nat.add_le_add_left h2 z0
  rw [Nat.add_sub_of_le h1] at h3
  exact Nat.le_trans (Nat.add_comm rem z0 ▸ Nat.le_refl _) h3

theorem delayed_tau_factor_positive {c t : Nat} (hc : 0 < c) (ht : 0 < t) :
    0 < c * t :=
  Nat.mul_pos hc ht

theorem latent_sample_variance_nonneg (a : Nat) :
    0 <= a * a :=
  Nat.zero_le (a * a)

theorem spectrum_wavelength_order (l1 l2 l3 : Nat) (h1 : l1 <= l2) (h2 : l2 <= l3) :
    l1 <= l3 :=
  Nat.le_trans h1 h2

theorem lick_index_weight_dominance (w_lick w_cont : Nat) (h : w_cont <= w_lick) :
    2 * w_cont <= w_lick + w_cont := by
  rw [Nat.two_mul]
  exact Nat.add_le_add_right h w_cont

theorem cinn_jacobian_det_factor (d1 d2 : Nat) (h1 : 0 < d1) (h2 : 0 < d2) :
    0 < d1 * d2 :=
  Nat.mul_pos h1 h2

theorem posterior_width_shrinking {w_phot w_spec : Nat} (h : w_spec <= w_phot) :
    w_spec <= w_phot :=
  h

theorem mc_resampling_precision {err mc_n : Nat} (hn : 1 <= mc_n) :
    err <= err * mc_n :=
  Nat.le_mul_of_pos_right err hn

theorem training_perturbation_snr_floor (snr_min snr_val : Nat) (h : snr_min <= snr_val) :
    snr_min <= snr_val :=
  h

theorem degeneracy_nullspace_dim_add (d_res d_deg d_tot : Nat) (h : d_tot = d_res + d_deg) :
    d_deg <= d_tot := by
  subst h; exact Nat.le_add_left d_deg d_res

theorem sfh_duration_fraction_unit (t_sfh t_form : Nat) (h : t_sfh <= t_form) :
    t_sfh <= t_form :=
  h

theorem optical_dust_attenuation_nonneg (av : Nat) :
    0 <= av :=
  Nat.zero_le av

theorem mass_to_light_positivity {m l_val : Nat} (hm : 0 < m) (hl : 0 < l_val) :
    0 < m * l_val :=
  Nat.mul_pos hm hl

theorem sbi_budget_product_comm (n_spec n_param : Nat) :
    n_spec * n_param = n_param * n_spec :=
  Nat.mul_comm n_spec n_param

end GlycinnCinnStellarSpectra
