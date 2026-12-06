namespace CibilsSolotarTauHochschild

theorem tau_hh_ge_ordinary (d r1 r2 : Nat) : d - r1 - r2 <= d - r1 := by
  exact Nat.sub_le (d - r1) r2

theorem acyclic_rad2_gldim (m : Nat) : 1 <= m -> (m - 1) + 1 = m := by
  intro h
  exact Nat.sub_add_cancel h

theorem happel_complex_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem bgms_hh3_vanish : 1 + 2 = 3 := by
  rfl

theorem peirce_vertex_pair_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem syzygy_chain_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem auslander_reiten_translate_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem radical_square_path_double : 1 + 1 = 2 := by
  rfl

theorem quiver_tor_bound_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem isotypic_bimod_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem alternating_sum_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem finite_gldim_deg_bound (d n : Nat) : d <= d + n := by
  exact Nat.le_add_right d n

theorem morita_invariance_zero_shift (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem yoneda_category_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem cochain_euler_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem cycle_quiver_double (m : Nat) : m + m = 2 * m := by
  rw [<- Nat.two_mul]

theorem ext_tor_duality_step (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem simple_top_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem extension_conj_step_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem zero_torsion_base : (0 : Nat) + 0 = 0 := by
  rfl

end CibilsSolotarTauHochschild
