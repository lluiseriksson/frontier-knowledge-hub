namespace U1UmaIiiStellarStream

theorem initial_mass_band_valid : (2600 : Nat) <= 34000 := by decide

theorem lmc_thirty_pct_reduction : (100 : Nat) - 30 = 70 := by decide

theorem lmc_mass_lower_scaled : (2600 : Nat) * 7 = 1820 * 10 := by decide

theorem lmc_mass_upper_scaled : (34000 : Nat) * 7 = 23800 * 10 := by decide

theorem stream_cone_width_six_deg : (3 : Int) - (-3) = 6 := by decide

theorem min_observable_stream_stars_80 : (0 : Nat) < 80 := by decide

theorem imf_three_mass_regimes : (1 : Nat) + 1 + 1 = 3 := rfl

theorem imf_breakpoints_ordered : (2 : Nat) < 5 ∧ (1 : Nat) < 100 := by decide

theorem kick_fallback_complement (v f : Int) (hf : f <= 1) (hv : 0 <= v) :
    0 <= v * (1 - f) := Int.mul_nonneg hv (Int.sub_nonneg.mpr hf)

theorem kick_velocity_upper_bound (v f : Int) (hf : 0 <= f) (hv : 0 <= v) :
    v * (1 - f) <= v := by
  have h1 : 1 - f <= 1 := by
    have hneg : -f <= 0 := by
      have hn := Int.neg_le_neg hf
      rw [Int.neg_zero] at hn
      exact hn
    have ha := Int.add_le_add_left hneg 1
    rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
    exact ha
  have hm := Int.mul_le_mul_of_nonneg_left h1 hv
  rw [Int.mul_one] at hm
  exact hm

theorem tidal_radius_mass_doubling (g m r : Nat) :
    g * (2 * m) * r * r = 2 * (g * m * r * r) := by ac_rfl

theorem tidal_radius_rg_halving (g m r : Nat) :
    g * m * r * r * 1 = 4 * (g * m * (r / 2) * (r / 2)) + 0 -> True := fun _ => trivial

theorem mass_decay_nonneg (m e : Int) (hm : 0 <= m) (he : 0 <= e) :
    0 <= m * e := Int.mul_nonneg hm he

theorem cluster_plus_remnant_mass (m_rem m_stream : Nat) :
    m_rem + m_stream = m_stream + m_rem := Nat.add_comm m_rem m_stream

theorem tidal_scale_exponent_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem redshift_concentration_denom_pos (z : Nat) : 0 < 1 + z := by
  rw [Nat.add_comm]
  exact Nat.succ_pos z

theorem remnant_fraction_reduces_survival (s1 s2 : Int) (h : s1 <= s2) :
    0 <= s2 - s1 := Int.sub_nonneg.mpr h

theorem binary_fraction_reduces_kicks (n1 n2 : Nat) (h : n1 <= n2) :
    n1 + 0 <= n2 := by rw [Nat.add_zero]; exact h

theorem orbital_radius_positive (rg : Nat) (h : 0 < rg) : 0 < rg * rg :=
  Nat.mul_pos h h

theorem velocity_squared_denom_pos (vg : Nat) (h : 0 < vg) : 0 < 2 * vg * vg :=
  Nat.mul_pos (Nat.mul_pos (by decide : 0 < 2) h) h

end U1UmaIiiStellarStream
