namespace SpectropolarimetryGammaNlsy1

theorem stokes_flux_conservation (qo io qc ic ql il : Int)
    (h : ql * il = qo * io - qc * ic) :
    ql * il + qc * ic = qo * io := by
  rw [h, Int.sub_eq_add_neg, Int.add_assoc]
  have hz : -(qc * ic) + qc * ic = 0 := by
    rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  rw [hz, Int.add_zero]

theorem polarization_degree_nonneg (q u : Int) :
    0 <= q * q + u * u := by
  have sq : forall x : Int, 0 <= x * x := by
    intro x
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (sq q) (sq u)

theorem stokes_pythagorean_triple : (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem detection_above_four_sigma_j1644 : (4 : Nat) * 48 < 221 := Nat.le_add_right 193 28

theorem detection_above_four_sigma_txs2116 : (4 : Nat) * 89 < 363 := Nat.le_add_right 357 6

theorem virial_fwhm_sq_broadening (v1 v2 : Int) (hv1 : 0 < v1) (h : v1 < v2) :
    v1 * v1 < v2 * v2 := by
  have hv2 := Int.lt_trans hv1 h
  exact Int.lt_trans (Int.mul_lt_mul_of_pos_right h hv1) (Int.mul_lt_mul_of_pos_left h hv2)

theorem doppler_redshift_positive (lobs lrest : Int) (h : lrest < lobs) :
    0 < lobs - lrest :=
  Int.sub_pos_of_lt h

theorem intensity_decomposition_add (ic il itot : Int) (h : ic + il = itot) :
    itot - ic = il := by
  rw [← h, Int.add_comm ic il, Int.add_sub_cancel]

theorem black_hole_mass_monotone (m1 m2 : Nat) (h : m1 <= m2) :
    m1 <= m2 + 1 :=
  Nat.le_trans h (Nat.le_succ m2)

theorem equatorial_scattering_rotation (a1 a2 : Nat) (h : a1 < a2) :
    0 < a2 - a1 :=
  Nat.sub_pos_of_lt h

theorem continuum_subtract_self (q : Int) :
    q - q = 0 :=
  Int.sub_self q

theorem broad_line_flux_nonneg (i : Nat) :
    0 <= i :=
  Nat.zero_le i

theorem orientation_angle_sum_comm (t1 t2 : Int) :
    t1 + t2 = t2 + t1 :=
  Int.add_comm t1 t2

theorem stokes_qu_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem polarimetry_bin_count_pos (b : Nat) :
    0 < b + 1 :=
  Nat.succ_pos b

theorem error_bar_symmetric_width (e : Int) (he : 0 < e) :
    0 < 2 * e :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) he

theorem wavelength_unit_scale (l : Int) :
    l * 1 = l :=
  Int.mul_one l

theorem relativistic_jet_power_pos (g m : Int) (hg : 0 < g) (hm : 0 < m) :
    0 < g * m :=
  Int.mul_pos hg hm

theorem velocity_offset_cancel (v dv : Int) :
    (v + dv) - dv = v :=
  Int.add_sub_cancel v dv

theorem optical_luminosity_index : (5100 : Nat) > 1000 := Nat.le_add_right 1001 4099

end SpectropolarimetryGammaNlsy1
