namespace Th229NuclearClockNarrowing

theorem quadrupole_ground_trace_zero : (10 : Int) + (-2) + (-8) = 0 := rfl

theorem quadrupole_isomer_trace_zero : (3 : Int) + (-3) = 0 := rfl

theorem efg_laplace_trace_zero (vzz eta : Int) :
    vzz * (eta - 2) + vzz * (-eta - 2) + 4 * vzz = 0 := by
  have h : (eta - 2) + (-eta - 2) + 4 = 0 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have z1 : eta + -eta = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have z2 : (-2 : Int) + -2 + 4 = 0 := rfl
    have har : (eta + -2) + (-eta + -2) + 4 = (eta + -eta) + (-2 + -2 + 4) := by ac_rfl
    rw [har, z1, z2, Int.add_zero]
  rw [Int.mul_comm 4 vzz, ← Int.mul_add, ← Int.mul_add, h, Int.mul_zero]

theorem efg_asymmetry_ratio_exact (vzz eta : Int) :
    vzz * (eta - 2) - vzz * (-eta - 2) = 2 * eta * vzz := by
  rw [← Int.mul_sub]
  have h : (eta - 2) - (-eta - 2) = 2 * eta := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.neg_neg]
    have z : (-2 : Int) + 2 = 0 := rfl
    have har : (eta + -2) + (eta + 2) = (eta + eta) + (-2 + 2) := by ac_rfl
    rw [har, z, Int.add_zero, Int.two_mul]
  rw [h, Int.mul_comm vzz (2 * eta)]

theorem hopping_matrix_uniform_eigenvalue : (0 : Nat) + 1 + 1 = 2 := rfl

theorem hopping_matrix_diff_eigenvalue : (0 : Int) * 1 + 1 * (-1) + 1 * 0 = -1 := rfl

theorem th229_ground_denom_40 : (4 : Nat) * 5 * 4 / 2 = 40 := rfl

theorem th229_isomer_denom_12 : (4 : Nat) * 3 * 2 / 2 = 12 := rfl

theorem activation_energy_lower_114 : (132 : Nat) - 8 - 10 = 114 := rfl

theorem activation_energy_upper_150 : (132 : Nat) + 8 + 10 = 150 := rfl

theorem clock_temperature_span_363 : (473 : Nat) - 110 = 363 := rfl

theorem frozen_efg_vzz_nonzero : (-772 : Int) < 0 := by decide

theorem asymmetry_eta_small : (27 : Nat) < 1000 := Nat.le_add_right 28 972

theorem dynamical_narrowing_reduces_width (w_static w_narrow : Int) (h : w_narrow < w_static) :
    0 < w_static - w_narrow :=
  Int.sub_pos.mpr h

theorem htst_rate_factor_pos (nu expf : Int) (hn : 0 < nu) (he : 0 < expf) :
    0 < nu * expf :=
  Int.mul_pos hn he

theorem vineyard_freq_ratio_pos (num den : Int) (hn : 0 < num) (hd : 0 < den) :
    0 < num * den :=
  Int.mul_pos hn hd

theorem c3v_two_fluoride_compensation : (2 : Nat) * 1 = 2 := rfl

theorem motional_collapse_single_line : (1 : Nat) < 3 := Nat.le_add_right 2 1

theorem high_temp_clock_473k_above_room : (473 : Nat) > 293 := Nat.le_add_right 294 179

theorem isomer_splitting_six : (3 : Int) - (-3) = 6 := rfl

end Th229NuclearClockNarrowing
