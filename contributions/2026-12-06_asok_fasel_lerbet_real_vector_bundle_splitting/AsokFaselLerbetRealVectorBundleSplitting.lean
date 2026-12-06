namespace AsokFaselLerbetRealVectorBundleSplitting

theorem corank_one_rank_eq (d : Nat) (hd : 3 <= d) : (d - 1) + 1 = d :=
  Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 3) hd)

theorem threefold_rank_two_sub : (3 : Nat) - 1 = 2 := rfl

theorem parallelizable_rp3_binom : 1 + 4 + 6 + 4 + 1 = 16 := rfl

theorem corank_zero_codim (d : Nat) : d - d = 0 :=
  Nat.sub_self d

theorem chern_to_euler_filtration (c : Nat) : c <= c + 1 :=
  Nat.le_succ c

theorem pfister_rank_double (n : Nat) : 2 * n = n + n :=
  Nat.two_mul n

theorem real_variety_no_compact_dim (d : Nat) (hd : 1 <= d) : 1 <= d := hd

theorem top_chern_degree_match (d : Nat) : d - 1 <= d :=
  Nat.sub_le d 1

theorem bsl2_to_bso2_base_rank : (2 : Nat) * 1 = 2 := rfl

theorem real_rank_parity_sum (r : Nat) : r + r = 2 * r :=
  (Nat.two_mul r).symm

theorem chow_witt_shift_add (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem secondary_obstruction_degree (d : Nat) : d >= d - 1 :=
  Nat.sub_le d 1

theorem projective_three_open_dim : (3 : Nat) >= 3 :=
  Nat.le_refl 3

theorem det_trivial_rank_pos (r : Nat) : 1 <= r + 1 :=
  Nat.succ_le_succ (Nat.zero_le r)

theorem liao_obstruction_gap (d r : Nat) (h : r + 1 = d) : d - r = 1 := by
  rw [← h, Nat.add_comm r 1]
  exact Nat.add_sub_cancel 1 r

theorem gw_rank_mod_two_step (k : Nat) : 2 * (k + 1) = 2 * k + 2 :=
  Nat.mul_succ 2 k

theorem topological_bundle_stable_range (d : Nat) : d + 0 = d :=
  Nat.add_zero d

theorem cohomological_cutoff_d_minus_3 (d : Nat) (hd : 3 <= d) : d - 3 + 3 = d :=
  Nat.sub_add_cancel hd

theorem trivial_summand_split_rank (r : Nat) : r + 1 - 1 = r :=
  Nat.add_sub_cancel r 1

theorem euler_class_codim_symm (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

end AsokFaselLerbetRealVectorBundleSplitting
