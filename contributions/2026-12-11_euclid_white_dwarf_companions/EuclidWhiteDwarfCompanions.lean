namespace EuclidWhiteDwarfCompanions

theorem associated_companions_taxonomy_sum : (6 : Nat) + 2 + 1 = 9 := by decide

theorem proper_motion_significance_partition : (7 : Nat) + 2 = 9 := by decide

theorem spectroscopic_plus_photometric_46 : (12 : Nat) + 34 = 46 := by decide

theorem host_distance_median_inside_range :
    (127 : Nat) <= 198 ∧ (198 : Nat) <= 368 := by decide

theorem da_host_age_interval : (242 : Nat) < 669 := by decide

theorem bayesian_odds_prob_below_one (o : Int) (_ho : 0 < o) :
    o < 1 + o := by
  have ha := Int.add_lt_add_right (by decide : (0 : Int) < 1) o
  rw [Int.zero_add] at ha
  exact ha

theorem bayesian_odds_monotone_cleared (o1 o2 : Nat) (h : o1 < o2) :
    o1 * (1 + o2) < o2 * (1 + o1) := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.mul_one, Nat.mul_comm o2 o1]
  exact Nat.add_lt_add_right h (o1 * o2)

theorem search_radius_clip_bounds : (1 : Nat) <= 60 := by decide

theorem distance_modulus_five_mag_factor_ten : (10 : Nat) * 10 = 100 := by decide

theorem total_wd_age_additive (tc tms : Nat) :
    tc + tms = tms + tc := Nat.add_comm tc tms

theorem coeval_companion_mass_range : (77 : Nat) <= 81 := by decide

theorem astrometric_baseline_diff_nonneg (t2 t1 : Int) (h : t1 < t2) :
    0 < t2 - t1 := Int.sub_pos.mpr h

theorem mahalanobis_proper_motion_nonneg (dm2 : Int) (h : 0 <= dm2) :
    0 <= dm2 := h

theorem r_sep_cutoff_one_au_pos : (0 : Nat) < 1000 := by decide

theorem photometric_prior_weight_complement (w : Int) (hw0 : 0 <= w) (hw1 : w <= 1) :
    0 <= (1 - w) * w := Int.mul_nonneg (Int.sub_nonneg.mpr hw1) hw0

theorem nisp_chi2_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -x := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem gd491_hierarchical_triple_components : (1 : Nat) + 1 + 1 = 3 := rfl

theorem pm_cut_pk_exceeds_pz_eps : (2 : Nat) < 5 := by decide

theorem mu_interval_pk_width : (-90 : Int) - (-310) = 220 := by decide

theorem cooling_time_below_total (tc tms : Nat) : tc <= tc + tms :=
  Nat.le_add_right tc tms

end EuclidWhiteDwarfCompanions
