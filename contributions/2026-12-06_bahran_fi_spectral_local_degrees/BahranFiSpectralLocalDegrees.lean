namespace BahranFiSpectralLocalDegrees

theorem fi_cmnr_deg_double (d : Nat) : 2 * d = d + d := by
  exact Nat.two_mul d

theorem higher_locoh_deg_step (d j : Nat) : 2 * j <= 2 * d + 2 -> (2 * d + 2) - 2 * j + 2 * j = 2 * d + 2 := by
  intro h
  exact Nat.sub_add_cancel h

theorem bahran_bound_two_delta (d : Nat) : 1 <= d -> (2 * d - 2) + 2 = 2 * d := by
  intro h
  have h2 : 2 <= 2 * d := Nat.mul_le_mul_left 2 h
  exact Nat.sub_add_cancel h2

theorem page_independent_index_shift (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem finite_difference_degree_drop (d : Nat) : d + 1 >= 1 := by
  exact Nat.le_add_left 1 d

theorem fi_shift_cardinality_add (n : Nat) : n + 1 = 1 + n := by
  exact Nat.add_comm n 1

theorem regularity_index_assoc (t i j : Nat) : (t + i) + j = t + (i + j) := by
  exact Nat.add_assoc t i j

theorem local_degree_max_sym (a b : Nat) : max a b = max b a := by
  exact Nat.max_comm a b

theorem local_degree_max_le_left (a b : Nat) : a <= max a b := by
  exact Nat.le_max_left a b

theorem local_degree_max_le_right (a b : Nat) : b <= max a b := by
  exact Nat.le_max_right a b

theorem spectral_page_monotone (r0 s : Nat) : r0 <= r0 + s := by
  exact Nat.le_add_right r0 s

theorem polynomial_stable_range (n d : Nat) : d <= d + n := by
  exact Nat.le_add_right d n

theorem presentation_degree_sum (t0 t1 : Nat) : t0 + t1 = t1 + t0 := by
  exact Nat.add_comm t0 t1

theorem torsion_degree_zero_sub (k : Nat) : k - k = 0 := by
  exact Nat.sub_self k

theorem derived_functor_zero_shift (n : Nat) : n + 0 = n := by
  exact Nat.add_zero n

theorem double_delta_pair_bound (a b : Nat) : a <= b -> 2 * a <= 2 * b := by
  intro h
  exact Nat.mul_le_mul_left 2 h

theorem fi_homology_step_one (i : Nat) : 1 <= i + 1 := by
  exact Nat.le_add_left 1 i

theorem binomial_row_double (n : Nat) : n + n = 2 * n := by
  rw [← Nat.two_mul]

theorem differential_target_offset (k r : Nat) : k + r - r = k := by
  exact Nat.add_sub_cancel k r

theorem page_r_independent_const (c1 c2 : Nat) : c1 <= c2 -> max c1 c2 = c2 := by
  intro h
  exact Nat.max_eq_right h

end BahranFiSpectralLocalDegrees
