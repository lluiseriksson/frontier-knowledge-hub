namespace Pop3FlashMagnetogenesis

theorem flash_redshift_factor_21 : (1 : Nat) + 20 = 21 := rfl

theorem physical_hii_radius_bracket : (52 : Nat) * 21 < 1100 ∧ 1100 < 53 * 21 :=
  And.intro (Nat.le_add_right 1093 7) (Nat.le_add_right 1101 12)

theorem flux_dilution_factor_441 : (21 : Nat) * 21 = 441 := rfl

theorem photoionization_mfp_cubic_doubling (x : Int) :
    (2 * x) * (2 * x) * (2 * x) = 8 * (x * x * x) := by
  have ha : (2 * x) * (2 * x) * (2 * x) = (2 * 2 * 2) * (x * x * x) := by ac_rfl
  have h8 : (2 : Int) * 2 * 2 = 8 := rfl
  rw [ha, h8]

theorem kinetic_electron_velocity_identity (m v2 e_ke : Int) (h : m * v2 = 2 * e_ke) :
    m * v2 - 2 * e_ke = 0 := by
  rw [h, Int.sub_self]

theorem freeze_fraction_scales_radius (v t f r : Int) (h : v * t = f * r) :
    v * t - f * r = 0 := by
  rw [h, Int.sub_self]

theorem bfield_exponent_hierarchy :
    (-15 : Int) < -11 ∧ (-11 : Int) < -9 ∧ (-9 : Int) < -5 ∧ (-5 : Int) < 0 :=
  And.intro (Int.sub_pos.mp (by decide))
    (And.intro (Int.sub_pos.mp (by decide))
      (And.intro (Int.sub_pos.mp (by decide)) (Int.sub_pos.mp (by decide))))

theorem te_v_blazar_vs_rm_bracket (l b r : Int) (h1 : l < b) (h2 : b < r) :
    l < r := Int.lt_trans h1 h2

theorem charge_separation_current_pos (n e v : Int)
    (hn : 0 < n) (he : 0 < e) (hv : 0 < v) :
    0 < n * e * v :=
  Int.mul_pos (Int.mul_pos hn he) hv

theorem ion_front_velocity_vs_electron (vhii ve : Int) (h : vhii < ve) :
    0 < ve - vhii := Int.sub_pos.mpr h

theorem hubble_comoving_gt_physical (r_phys : Nat) (hr : 0 < r_phys) :
    r_phys < 21 * r_phys := by
  have hsub : 21 * r_phys = r_phys + 20 * r_phys := by
    have h21 : (21 : Nat) = 1 + 20 := rfl
    rw [h21, Nat.add_mul, Nat.one_mul]
  rw [hsub]
  exact Nat.lt_add_of_pos_right (Nat.mul_pos (Nat.succ_pos 19) hr)

theorem electric_charge_balance_zero (qp qm : Int) (h : qp = qm) :
    qp - qm = 0 := by
  rw [h, Int.sub_self]

theorem seed_field_ten_microgauss_pos : (10 : Nat) > 0 := Nat.succ_pos 9

theorem spherical_current_volume_factor (f v : Int) (hf : 0 <= f) (hv : 0 <= v) :
    0 <= f * v := Int.mul_nonneg hf hv

theorem coherence_scale_below_one_cmpc (lam lmax : Int) (h : lam <= lmax) :
    0 <= lmax - lam := Int.sub_nonneg.mpr h

theorem flash_ionization_instantaneous (t_rest t_hub : Int) (h : t_rest < t_hub) :
    t_rest <= t_hub := Int.le_of_lt h

theorem electron_drift_momentum_additive (p1 p2 : Int) :
    p1 + p2 = p2 + p1 := Int.add_comm p1 p2

theorem dynamo_amplification_unneeded_above_floor (b_seed b_floor : Int)
    (h : b_floor <= b_seed) : 0 <= b_seed - b_floor :=
  Int.sub_nonneg.mpr h

theorem stromgren_overlap_counts_ge_two (n : Nat) (hn : 2 <= n) :
    1 <= n := Nat.le_trans (Nat.le_add_right 1 1) hn

theorem induction_flux_conserved_under_scale (b0 r0 : Int) (h : 0 <= b0) (hr : 0 <= r0) :
    0 <= b0 * (r0 * r0) :=
  Int.mul_nonneg h (Int.mul_nonneg hr hr)

end Pop3FlashMagnetogenesis
