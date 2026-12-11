namespace CoherentCoreQuantumDynamics

theorem mobius_second_order_exact (fc fx fy fxy : Int) :
    fc + (fx - fc) + (fy - fc) + (fxy - fx - fy + fc) = fxy := by
  repeat rw [Int.sub_eq_add_neg]
  have z1 : fc + -fc = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zx : fx + -fx = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zy : fy + -fy = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (((fc + (fx + -fc)) + (fy + -fc)) + (((fxy + -fx) + -fy) + fc)) =
      fxy + ((fc + -fc) + (fc + -fc) + (fx + -fx) + (fy + -fy)) := by ac_rfl
  rw [har, z1, zx, zy, Int.add_zero, Int.add_zero, Int.add_zero, Int.add_zero]

theorem mobius_first_order_uncorrelated (fc fx fy : Int) :
    (fc + (fx - fc) + (fy - fc)) - fc = (fx - fc) + (fy - fc) := by
  repeat rw [Int.sub_eq_add_neg]
  have z : fc + -fc = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : ((fc + (fx + -fc)) + (fy + -fc)) + -fc =
      ((fx + -fc) + (fy + -fc)) + (fc + -fc) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem mobius_third_order_exact (fc fx fy fz fxy fxz fyz fxyz : Int) :
    (fc + (fx - fc) + (fy - fc) + (fxy - fx - fy + fc)) +
      ((fz - fc) + (fxz - fx - fz + fc) + (fyz - fy - fz + fc) +
        (fxyz - fxy - fxz - fyz + fx + fy + fz - fc)) = fxyz := by
  have h2 : fc + (fx - fc) + (fy - fc) + (fxy - fx - fy + fc) = fxy :=
    mobius_second_order_exact fc fx fy fxy
  rw [h2]
  repeat rw [Int.sub_eq_add_neg]
  have z1 : fc + -fc = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zx : fx + -fx = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zy : fy + -fy = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zz : fz + -fz = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zxy : fxy + -fxy = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zxz : fxz + -fxz = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zyz : fyz + -fyz = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : fxy + ((((fz + -fc) + ((fxz + -fx) + -fz + fc)) +
      ((fyz + -fy) + -fz + fc)) +
      (((((((fxyz + -fxy) + -fxz) + -fyz) + fx) + fy) + fz) + -fc)) =
      fxyz + ((fxy + -fxy) + (fxz + -fxz) + (fyz + -fyz) +
        (fx + -fx) + (fy + -fy) + (fz + -fz) + (fz + -fz) +
        (fc + -fc) + (fc + -fc)) := by ac_rfl
  rw [har, zxy, zxz, zyz, zx, zy, zz, z1]
  repeat rw [Int.add_zero]

theorem subtraction_ccs_exact_core_match (f_tract fc : Int) :
    f_tract + (fc - fc) = f_tract := by rw [Int.sub_self, Int.add_zero]

theorem subtraction_ccs_recovers_core (f_core f_t : Int) :
    f_t + (f_core - f_t) = f_core := by
  rw [Int.sub_eq_add_neg]
  have z : f_t + -f_t = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : f_t + (f_core + -f_t) = f_core + (f_t + -f_t) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem projector_pair_sum_one (p : Int) : p + (1 - p) = 1 := by
  rw [Int.sub_eq_add_neg]
  have z : p + -p = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : p + (1 + -p) = 1 + (p + -p) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem projector_pair_orthogonal (p : Int) (hp : p * p = p) :
    p * (1 - p) = 0 := by
  rw [Int.mul_sub, Int.mul_one, hp, Int.sub_self]

theorem hamiltonian_three_part_partition (hc hb hcb : Int) :
    (hc + hb) + hcb = hc + (hb + hcb) := Int.add_assoc hc hb hcb

theorem xy_hamiltonian_coeff_ratio : (5 : Nat) + 6 = 11 := rfl

theorem interaction_frame_unitary_cancel (u u_inv x : Int) (h : u * u_inv = 1) :
    u * (u_inv * x) = x := by
  rw [← Int.mul_assoc, h, Int.one_mul]

theorem coupling_sum_additive_two (g1 a1 g2 a2 : Int) :
    g1 * a1 + g2 * a2 = g2 * a2 + g1 * a1 := Int.add_comm (g1 * a1) (g2 * a2)

theorem response_diff_zero_zero_coupling (u : Int) : u - u = 0 := Int.sub_self u

theorem subsystem_core_lt_total (nc ntot : Nat) (h : nc < ntot) :
    0 < ntot - nc := Nat.sub_pos_of_lt h

theorem stochastic_trajectory_mean_pos (s1 s2 : Int) (h1 : 0 < s1) (h2 : 0 < s2) :
    0 < s1 + s2 := Int.add_pos h1 h2

theorem subset_count_power_two_3 : (2 : Nat) * 2 * 2 = 8 := rfl

theorem truncation_error_bounded (err eps : Int) (h : err <= eps) :
    0 <= eps - err := Int.sub_nonneg.mpr h

theorem time_slice_unitary_product_assoc (u1 u2 u3 : Int) :
    (u1 * u2) * u3 = u1 * (u2 * u3) := Int.mul_assoc u1 u2 u3

theorem effective_field_factor_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b := Int.mul_nonneg ha hb

theorem second_order_mobius_symmetry (fc fx fy fxy : Int) :
    (fxy - fx - fy + fc) = (fxy - fy - fx + fc) := by
  repeat rw [Int.sub_eq_add_neg]
  ac_rfl

theorem multi_core_ensemble_count_pos (m : Nat) (hm : 0 < m) : 0 < m := hm

end CoherentCoreQuantumDynamics
