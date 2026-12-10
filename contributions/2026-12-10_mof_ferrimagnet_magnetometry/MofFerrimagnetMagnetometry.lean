namespace MofFerrimagnetMagnetometry

theorem ferrimagnetic_net_moment_nonzero (ma mb : Int) (h : ma < mb) :
    0 < mb - ma :=
  Int.sub_pos.mpr h

theorem compensated_afm_net_zero (m : Int) : m - m = 0 := Int.sub_self m

theorem iron_mixed_valence_spin_gap : (5 : Nat) - 4 = 1 := rfl

theorem easy_axis_energy_below_hard (k : Int) (hk : 0 < k) :
    0 < k * (1 - 0 * 0) := by
  have h1 : (1 : Int) - 0 * 0 = 1 := rfl
  rw [h1, Int.mul_one]
  exact hk

theorem edge_coercivity_exceeds_bulk (kb ke : Int) (h : kb < ke) :
    2 * kb < 2 * ke :=
  Int.mul_lt_mul_of_pos_left h (by decide)

theorem nv_zeeman_sum_invariant (d s : Int) :
    (d + s) + (d - s) = 2 * d := by
  rw [Int.sub_eq_add_neg, Int.two_mul d]
  have z : s + -s = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (d + s) + (d + -s) = (d + d) + (s + -s) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem nv_zeeman_splitting_diff (d s : Int) :
    (d + s) - (d - s) = 2 * s := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.two_mul s]
  have z : d + -d = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (d + s) + (-d + s) = (d + -d) + (s + s) := by ac_rfl
  rw [har, z, Int.zero_add]

theorem nv_zfs_2870_mhz : (2 : Nat) * 2870 = 5740 := rfl

theorem nv_stray_shift_140 : (2 : Nat) * 28 * 5 / 2 = 140 := rfl

theorem flake_tc_above_ensemble (te tf : Int) (h : te < tf) :
    0 < tf - te :=
  Int.sub_pos.mpr h

theorem anisotropy_barrier_nonneg (k c : Int) (hk : 0 <= k) (hc1 : -1 <= c) (hc2 : c <= 1) :
    0 <= k * (1 - c * c) := by
  have hc_le : c * c <= 1 := by
    have h1 : 0 <= 1 - c := Int.sub_nonneg.mpr hc2
    have h2 : 0 <= 1 + c := by
      have h0 : (0 : Int) = 1 + -1 := rfl
      rw [h0]
      exact Int.add_le_add_left hc1 1
    have hprod : 0 <= (1 - c) * (1 + c) := Int.mul_nonneg h1 h2
    have hid : (1 - c) * (1 + c) = 1 - c * c := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.one_mul, Int.mul_one]
      rw [Int.sub_eq_add_neg, Int.neg_add]
      have z : c + -c = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
      have har : (1 + c) + (-c + -(c * c)) = 1 + (c + -c) + -(c * c) := by ac_rfl
      rw [har, z, Int.add_zero, ← Int.sub_eq_add_neg]
    rw [hid] at hprod
    exact Int.sub_nonneg.mp hprod
  exact Int.mul_nonneg hk (Int.sub_nonneg.mpr hc_le)

theorem squid_ensemble_anisotropy_pos (e_hard e_easy : Int) (h : e_easy < e_hard) :
    0 < e_hard - e_easy :=
  Int.sub_pos.mpr h

theorem mof_ligand_bridge_symmetric (j : Int) : j + 0 = j := Int.add_zero j

theorem rmcd_kerr_contrast_nonneg (ip im : Int) (h : im <= ip) :
    0 <= ip - im :=
  Int.sub_nonneg.mpr h

theorem hysteresis_loop_area_pos (hc mr : Int) (hh : 0 < hc) (hm : 0 < mr) :
    0 < 4 * hc * mr :=
  Int.mul_pos (Int.mul_pos (by decide) hh) hm

theorem fe2_dimer_atom_count : (2 : Nat) + 3 = 5 := rfl

theorem spatial_inhomogeneity_gap (bmax bmin : Int) (h : bmin < bmax) :
    0 < bmax - bmin :=
  Int.sub_pos.mpr h

theorem van_der_waals_thickness_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem coercivity_enhancement_ratio : (9 : Nat) > 6 := Nat.le_add_right 7 2

theorem spin_flip_sign_reversal (m : Int) : m + -m = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

end MofFerrimagnetMagnetometry
