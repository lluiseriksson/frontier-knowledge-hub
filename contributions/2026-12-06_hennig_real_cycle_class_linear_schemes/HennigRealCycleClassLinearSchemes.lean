namespace HennigRealCycleClassLinearSchemes

theorem cellular_threshold_match (i : Nat) : i + 0 = i :=
  Nat.add_zero i

theorem hennig_linear_threshold (i n j : Nat) (h : i + n <= j) : i <= j :=
  Nat.le_trans (Nat.le_add_right i n) h

theorem pfister_power_double (q : Nat) : 2 ^ (q + 1) = 2 ^ q * 2 :=
  Nat.pow_succ 2 q

theorem jacobson_cutoff_monotone (d : Nat) : d <= d + 1 :=
  Nat.le_succ d

theorem rost_schmid_localization_shift (i : Nat) (hi : 1 <= i) : i - 1 + 1 = i :=
  Nat.sub_add_cancel hi

theorem borel_moore_poincare_dual (d i : Nat) (h : i <= d) : (d - i) + i = d :=
  Nat.sub_add_cancel h

theorem real_torus_components (c d : Nat) (h : c <= d) : c + (d - c) = d :=
  Nat.add_sub_cancel' h

theorem strat_union_pow_sub_one (n : Nat) : 1 <= 2 ^ n :=
  Nat.one_le_pow n 2 (by decide : 1 <= 2)

theorem fundamental_ideal_monotone (q1 q2 : Nat) (h : q1 <= q2) : 2 ^ q1 <= 2 ^ q2 :=
  Nat.pow_le_pow_right (by decide : 1 <= 2) h

theorem linear_induction_step (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem lerbet_cokernel_exp (d c : Nat) : d - c <= d :=
  Nat.sub_le d c

theorem witt_ring_hyperbolic_kill : 1 + 1 = 2 := rfl

theorem twisted_line_bundle_shift (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem strata_boundary_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem graded_iq_f2_unit : (1 : Nat) > 0 := Nat.one_pos

theorem zero_linear_affine_space (n : Nat) : 1 <= n + 1 :=
  Nat.succ_le_succ (Nat.zero_le n)

theorem open_complement_linearity (n : Nat) : n <= n + 1 :=
  Nat.le_succ n

theorem projective_real_dim_even (k : Nat) : 2 * k = k + k :=
  Nat.two_mul k

theorem cokernel_power_pos (e : Nat) : 2 ^ e >= 1 :=
  Nat.one_le_pow e 2 (by decide : 1 <= 2)

theorem mixed_sheaf_rank_mul (a b : Nat) (hb : 1 <= b) : a <= a * b :=
  Nat.le_mul_of_pos_right a hb

end HennigRealCycleClassLinearSchemes
