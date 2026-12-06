namespace SuDifferentialKoCharacterEta

theorem ko_bott_period_eight (k : Nat) : 8 * (k + 1) = 8 * k + 8 :=
  Nat.mul_succ 8 k

theorem eta_dimension_parity (k : Nat) : 4 * (k + 1) - 1 = 4 * k + 3 := by
  rw [Nat.mul_succ, Nat.add_sub_assoc (by decide : 1 <= 4)]

theorem z2_index_dim_one (k : Nat) : (8 * k + 1) % 8 = 1 := by
  rw [Nat.add_comm, Nat.mul_comm, Nat.add_mul_mod_self_right]

theorem z2_index_dim_two (k : Nat) : (8 * k + 2) % 8 = 2 := by
  rw [Nat.add_comm, Nat.mul_comm, Nat.add_mul_mod_self_right]

theorem pontryagin_degree_4k (k : Nat) : 4 * k = 2 * (2 * k) := by
  rw [← Nat.mul_assoc]

theorem k3_rochlin_divisibility : 24 * 2 = 48 := rfl

theorem spin_fiber_dim_8k (k m : Nat) : 8 * k + 8 * m = 8 * (k + m) :=
  (Nat.mul_add 8 k m).symm

theorem cobordism_dim_shift (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem cs_form_odd_degree (k : Nat) : (4 * (k + 1) - 1) = 4 * k + 3 := by
  rw [Nat.mul_succ, Nat.add_sub_assoc (by decide : 1 <= 4)]

theorem freed_lott_rank_add (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem thom_isomorphism_degree (r n : Nat) (h : n <= r) : (r - n) + n = r :=
  Nat.sub_add_cancel h

theorem real_complex_dim_double (r : Nat) : r + r = 2 * r :=
  (Nat.two_mul r).symm

theorem curvature_power_degree (k : Nat) : 2 * k + 2 * k = 4 * k := by
  rw [← Nat.two_mul (2 * k), ← Nat.mul_assoc]

theorem hexagon_exact_split (a b c : Nat) (h : a + b = c) : c - a = b := by
  rw [← h, Nat.add_comm a b]
  exact Nat.add_sub_cancel b a

theorem flat_bundle_torsion_order (p : Nat) (hp : 1 <= p) : p <= p * p :=
  Nat.le_mul_of_pos_left p hp

theorem enriched_cycle_pullback_dim (b f : Nat) : b + f >= f :=
  Nat.le_add_left f b

theorem adiabatic_scaling_exponent (k : Nat) : k + 0 = k :=
  Nat.add_zero k

theorem differential_euler_odd_vanish (m : Nat) : 2 * m + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le (2 * m))

theorem signature_div_24_denom : 24 * 240 = 5760 := rfl

theorem spin_bordism_shift_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

end SuDifferentialKoCharacterEta
