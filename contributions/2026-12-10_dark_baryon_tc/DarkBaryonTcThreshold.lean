namespace DarkBaryonTcThreshold

theorem threshold_quadratic_expansion (mr mn ma mp delta : Int) :
    ((mr + 2 * mn - delta) * (mr + 2 * mn - delta) - (ma + mp) * (ma + mp)) =
    ((mr + 2 * mn) * (mr + 2 * mn) - (ma + mp) * (ma + mp)) -
    2 * (mr + 2 * mn) * delta + delta * delta := by
  have hsq : ∀ c : Int, (c - delta) * (c - delta) = c * c + -(c * delta + c * delta) + delta * delta := by
    intro c
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [Int.mul_comm delta c]
    simp only [Int.neg_add]
    ac_rfl
  rw [hsq (mr + 2 * mn)]
  have h2 : 2 * (mr + 2 * mn) * delta = (mr + 2 * mn) * delta + (mr + 2 * mn) * delta := by
    rw [Int.two_mul, Int.add_mul]
  rw [h2]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem mandelstam_threshold_match (mr mn ma mp delta : Int) :
    (ma + mp) * (ma + mp) + ((mr + 2 * mn - delta) * (mr + 2 * mn - delta) - (ma + mp) * (ma + mp)) =
    (mr + 2 * mn - delta) * (mr + 2 * mn - delta) := by
  have hL : (ma + mp) * (ma + mp) + ((mr + 2 * mn - delta) * (mr + 2 * mn - delta) - (ma + mp) * (ma + mp)) =
      (mr + 2 * mn - delta) * (mr + 2 * mn - delta) +
      ((ma + mp) * (ma + mp) + -((ma + mp) * (ma + mp))) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]

theorem subthreshold_deficit_lowers_energy (mr2mn delta : Int)
    (hd : 0 < delta) (hb : delta < 2 * mr2mn) :
    0 < (2 * mr2mn - delta) * delta :=
  Int.mul_pos (Int.sub_pos_of_lt hb) hd

theorem mass_deficit_identity (mn mx delta : Int)
    (h : delta = 2 * mn - mx) :
    mx + delta = 2 * mn := by
  rw [h]
  simp only [Int.sub_eq_add_neg]
  have hL : mx + (2 * mn + -mx) = 2 * mn + (mx + -mx) := by ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]

theorem two_chi_pair_deficit (mn mchi : Int) :
    2 * mn - 2 * mchi = 2 * (mn - mchi) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]

theorem effective_coupling_cleared (gChi cChi lam2 : Int)
    (h : gChi * lam2 = cChi) :
    lam2 * gChi = cChi := by
  rw [Int.mul_comm, h]

theorem mandelstam_beam_energy_monotone (ma tp1 tp2 mp : Int)
    (hma : 0 <= ma) (htp : tp1 <= tp2) :
    (ma + mp) * (ma + mp) + 2 * ma * tp1 <= (ma + mp) * (ma + mp) + 2 * ma * tp2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left htp (Int.mul_nonneg (Int.natCast_nonneg 2) hma)) _

theorem phase_space_q_value_pos (w thm : Int) (h : thm < w) :
    0 < w - thm :=
  Int.sub_pos_of_lt h

theorem dark_decay_width_nonneg (gF2 kd : Int) (hg : 0 <= gF2) (hk : 0 <= kd) :
    0 <= gF2 * kd :=
  Int.mul_nonneg hg hk

theorem baryon_number_conservation_mo_tc : (1 : Nat) + 100 = 99 + 2 := rfl

theorem atomic_charge_conservation_p_mo : (1 : Nat) + 42 = 43 := rfl

theorem heavy_target_mass_pos (ma : Int) (h : 0 < ma) :
    0 < 2 * ma :=
  Int.mul_pos (Int.le.intro 1 rfl) h

theorem two_neutron_mass_double (mn : Int) :
    mn + mn = 2 * mn := by
  rw [Int.two_mul]

theorem missing_mass_below_two_neutrons (mn mx : Int) (h : mx < 2 * mn) :
    0 < 2 * mn - mx :=
  Int.sub_pos_of_lt h

theorem chi_pair_threshold_double (mchi mn : Int) (h : mchi < mn) :
    2 * mchi < 2 * mn := by
  have ht := Int.add_lt_add h h
  simpa only [Int.two_mul] using ht

theorem form_factor_mod_sq_nonneg (reF imF : Int) :
    0 <= reF * reF + imF * imF := by
  have hsq : ∀ x : Int, 0 <= x * x := by
    intro x
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -x := by
        have ht := Int.add_le_add_right h (-x)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (hsq reF) (hsq imF)

theorem beam_energy_nonneg (tp : Int) (h : 0 <= tp) :
    0 <= tp + 0 := by
  rw [Int.add_zero]
  exact h

theorem dim_six_cutoff_scaling (c lam1 lam2 : Int)
    (hc : 0 <= c) (hl1 : 0 <= lam1) (h : lam1 <= lam2) :
    c * lam1 <= c * lam2 := by
  have _guard := hl1
  exact Int.mul_le_mul_of_nonneg_left h hc

theorem subthreshold_kinematic_gap (t0 tSub : Int) (h : tSub <= t0) :
    0 <= t0 - tSub :=
  Int.sub_nonneg_of_le h

theorem isomer_tc99m_excitation_nonneg (eEx : Int) (h : 0 <= eEx) :
    0 <= eEx := h

end DarkBaryonTcThreshold
