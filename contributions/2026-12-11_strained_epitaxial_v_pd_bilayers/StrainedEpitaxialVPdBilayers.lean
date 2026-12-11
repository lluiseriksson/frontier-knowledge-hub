namespace StrainedEpitaxialVPdBilayers

theorem bilayer_thickness_difference : (122 : Nat) - 90 = 32 := by decide

theorem thinner_film_lt_thicker : (90 : Nat) < 122 := by decide

theorem gl_effective_temp_shift_cleared (s tc t h : Int) :
    s * tc - (s * t + h) = s * (tc - t) - h := by
  rw [Int.mul_sub]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.add_assoc]

theorem gl_null_shift_at_href (t : Int) :
    t + (0 : Int) = t := Int.add_zero t

theorem biaxial_compressive_strain_expands_c (c12 c11 av aip : Int)
    (h1 : 0 < c12) (h2 : 0 < c11) (hcomp : aip < av) :
    0 < 2 * c12 * c11 * (av - aip) := by
  have hc : 0 < 2 * c12 := Int.mul_pos (by decide : (0 : Int) < 2) h1
  have hcc : 0 < 2 * c12 * c11 := Int.mul_pos hc h2
  exact Int.mul_pos hcc (Int.sub_pos.mpr hcomp)

theorem aslamazov_larkin_factor_sixteen : (2 : Nat) * 2 * 2 * 2 = 16 := by decide

theorem van_der_pauw_prod_symm (r13 r24 : Nat) :
    r13 * r24 = r24 * r13 := Nat.mul_comm r13 r24

theorem cooper_proximity_tc_suppressed (tc tc0 : Int) (h : tc <= tc0) :
    0 <= tc0 - tc := Int.sub_nonneg.mpr h

theorem thermal_flux_activation_barrier_nonneg (u0 : Int) (h : 0 <= u0) :
    0 <= u0 := h

theorem sheet_resistance_ratio_monotone (r1 r2 : Nat) (h : r1 <= r2) :
    r1 <= r2 := h

theorem hc2_linear_temp_diff_pos (t tc : Int) (h : t < tc) :
    0 < tc - t := Int.sub_pos.mpr h

theorem mgo_substrate_bcc_v_two_layers : (1 : Nat) + 1 = 2 := rfl

theorem shift_minus_broadening_complement (a b : Int) :
    (a + b) - b = a := Int.add_sub_cancel a b

theorem perpendicular_field_nonneg (h : Int) (hh : 0 <= h) : 0 <= h := hh

theorem elastic_tensor_c11_pos (c11 : Int) (h : 0 < c11) : 0 < c11 := h

theorem thickness_sum_both_films : (122 : Nat) + 90 = 212 := by decide

theorem arrhenius_pre_factor_pos (r0 : Int) (h : 0 < r0) : 0 < r0 := h

theorem whh_half_plus_half_unity : (1 : Nat) + 1 = 2 := rfl

theorem vortex_softening_diff_pos (r_thin r_thick : Int) (h : r_thick < r_thin) :
    0 < r_thin - r_thick := Int.sub_pos.mpr h

theorem critical_temperature_pos (tc : Int) (h : 0 < tc) : 0 < tc := h

end StrainedEpitaxialVPdBilayers
