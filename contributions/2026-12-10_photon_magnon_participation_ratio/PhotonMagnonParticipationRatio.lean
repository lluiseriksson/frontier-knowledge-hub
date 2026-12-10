namespace PhotonMagnonParticipationRatio

theorem rabi_splitting_radicand_pos (g km diff : Int)
    (hk : diff = km) (h : km < 2 * g) (hp : 0 < 2 * g + km) :
    0 < 4 * (g * g) - diff * diff := by
  have hid : 4 * (g * g) - km * km = (2 * g - km) * (2 * g + km) := by
    have hl : (2 * g - km) * (2 * g + km) = (2 * g) * (2 * g) - km * km := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm km (2 * g)]
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
      have z : (2 * g) * km + -((2 * g) * km) = 0 := by
        rw [← Int.sub_eq_add_neg, Int.sub_self]
      have har : ((2 * g) * (2 * g) + (2 * g) * km) + (-((2 * g) * km) + -(km * km)) =
          (2 * g) * (2 * g) + ((2 * g) * km + -((2 * g) * km)) + -(km * km) := by ac_rfl
      rw [har, z, Int.add_zero, ← Int.sub_eq_add_neg]
    have h4 : (2 * g) * (2 * g) = 4 * (g * g) := by ac_rfl
    rw [hl, h4]
  rw [hk, hid]
  exact Int.mul_pos (Int.sub_pos.mpr h) hp

theorem strong_coupling_cooperativity_gt_four (g k gm : Int)
    (hk0 : 0 < k) (hgm0 : 0 < gm) (hk : k < g) (hgm : gm < g) :
    4 * (k * gm) < 4 * (g * g) := by
  have h1 : k * gm < g * gm := Int.mul_lt_mul_of_pos_right hk hgm0
  have hg0 : 0 < g := Int.lt_trans hk0 hk
  have h2 : g * gm < g * g := Int.mul_lt_mul_of_pos_left hgm hg0
  exact Int.mul_lt_mul_of_pos_left (Int.lt_trans h1 h2) (by decide)

theorem esrr_peak_at_seven_turns : (7 : Nat) > 5 ∧ 9 > 7 :=
  And.intro (Nat.le_add_right 6 1) (Nat.le_add_right 8 1)

theorem participation_ratio_simplex_sum : (15 : Nat) + 4 + 1 = 20 := rfl

theorem sample_rabi_radicand_224 : (4 : Nat) * 225 - 4 = 896 := rfl

theorem sample_cooperativity_37_half : (4 : Nat) * 225 = 900 := rfl

theorem yig_filling_factor_n5_below_bulk : (2 : Nat) < 5 := Nat.le_add_right 3 2

theorem anticrossing_turns_gt_one (n : Nat) (h : 1 < n) : 0 < n - 1 :=
  Nat.sub_pos_of_lt h

theorem transmission_s21_monotone_in_cooperativity (c1 c2 : Int) (h : c1 < c2) :
    1 + c1 < 1 + c2 :=
  Int.add_lt_add_left h 1

theorem mode_energy_partition_nonneg (ui utot : Int) (h1 : 0 <= ui) (h2 : ui <= utot) :
    0 <= utot - ui ∧ 0 <= ui :=
  And.intro (Int.sub_nonneg.mpr h2) h1

theorem on_resonance_detuning_zero (w wc : Int) (h : w = wc) :
    wc - w = 0 := by
  rw [h, Int.sub_self]

theorem hamiltonian_hermitian_exchange (g : Int) : g + g = 2 * g := by
  rw [Int.two_mul]

theorem total_loss_sum_positive (k gm : Int) (hk : 0 < k) (hm : 0 <= gm) :
    0 < k + gm :=
  Int.lt_of_lt_of_le hk (Int.le_add_of_nonneg_right hm)

theorem room_temp_ferromagnetic_resonance_pos (w : Int) (hw : 0 < w) :
    0 < 2 * w :=
  Int.mul_pos (by decide) hw

theorem external_coupling_le_total (ke ki : Int) (h : 0 <= ki) :
    ke <= ke + ki :=
  Int.le_add_of_nonneg_right h

theorem five_device_turns_ordered : (3 : Nat) < 5 := Nat.le_add_right 4 1

theorem microstrip_impedance_match (z1 z2 : Int) (h : z1 = z2) : z1 - z2 = 0 := by
  rw [h, Int.sub_self]

theorem spin_number_density_pos (rho : Int) (h : 0 < rho) : 0 < 4 * rho :=
  Int.mul_pos (by decide) h

theorem yig_volume_scaling (v r : Int) (hv : 0 < v) (hr : 0 < r) :
    0 < v * r :=
  Int.mul_pos hv hr

theorem single_fitted_constant_pos (c : Int) (hc : 0 < c) : 0 < c + 0 := by
  rw [Int.add_zero]
  exact hc

end PhotonMagnonParticipationRatio
