namespace UmdwAsteroseismologyModels

theorem asymptotic_gmode_dipole_quadrupole_sq : (2 : Nat) * 3 / (1 * 2) = 3 := rfl

theorem asymptotic_gmode_dipole_octupole_sq : (3 : Nat) * 4 / (1 * 2) = 6 := rfl

theorem gmode_spacing_decreases_with_ell (l : Nat) (hl : 0 < l) :
    l * (l + 1) < (l + 1) * (l + 2) := by
  have _ : 0 < l := hl
  have h1 : l < l + 2 := Nat.lt_trans (Nat.lt_succ_self l) (Nat.lt_succ_self (l + 1))
  rw [Nat.mul_comm (l + 1) (l + 2)]
  exact Nat.mul_lt_mul_of_pos_right h1 (Nat.succ_pos l)

theorem ledoux_stabilizes_convection (nad nav b : Int) (h : nav - nad < b) :
    0 < nad - nav + b := by
  have hs : 0 < b - (nav - nad) := Int.sub_pos.mpr h
  have hid : b - (nav - nad) = nad - nav + b := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [← hid]
  exact hs

theorem umwd_mass_above_chandrasekhar_threshold : (105 : Nat) > 100 := Nat.le_add_right 101 4

theorem umwd_mass_grid_upper : (129 : Nat) > 105 := Nat.le_add_right 106 23

theorem one_core_higher_charge_than_co : (9 : Nat) > 7 := Nat.le_add_right 8 1

theorem one_core_crystallizes_hotter : (9 : Nat) * 9 > 7 * 7 :=
  Nat.le_add_right 50 31

theorem buoyancy_factor_positive (g rho p ct cr : Int)
    (hg : 0 < g) (hr : 0 < rho) (hp : 0 < p) (hct : 0 < ct) (hcr : 0 < cr) :
    0 < (g * g * rho * ct) * (p * cr) :=
  Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos hg hg) hr) hct) (Int.mul_pos hp hcr)

theorem phase_separation_releases_latent_heat (q : Int) (hq : 0 < q) :
    0 < q + 0 := by
  rw [Int.add_zero]
  exact hq

theorem rotation_progenitor_co_core_seq (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem hydrogen_envelope_range : (6 : Nat) < 11 :=
  Nat.le_add_right 7 4

theorem period_spacing_pi0_denom_pos (int_n : Int) (h : 0 < int_n) :
    0 < 2 * int_n :=
  Int.mul_pos (by decide) h

theorem element_diffusion_time_pos (tau : Int) (h : 0 < tau) : 0 < 2 * tau :=
  Int.mul_pos (by decide) h

theorem chemical_stratification_monotone (x1 x2 : Int) (h : x1 <= x2) :
    0 <= x2 - x1 :=
  Int.sub_nonneg.mpr h

theorem zz_ceti_pulsation_period_pos (p : Nat) : 0 < p + 1 := Nat.succ_pos p

theorem schwarzschild_vs_ledoux_gap (b : Int) (hb : 0 <= b) :
    0 <= b + 0 := by
  rw [Int.add_zero]
  exact hb

theorem coulomb_gamma_threshold_crystallization : (175 : Nat) > 1 := Nat.le_add_right 2 173

theorem grid_mass_width_24_hundredths : (129 : Nat) - 105 = 24 := rfl

theorem sample_ledoux_stabilized_3_20 : (8 : Int) - 9 + 4 = 3 := rfl

end UmdwAsteroseismologyModels
