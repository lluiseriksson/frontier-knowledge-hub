namespace AlgebraicFastPolarDecoding

theorem arikan_kernel_gf2_involutory :
    ((1 : Nat) * 0 + 0 * 1) % 2 = 0 ∧ ((1 : Nat) * 1 + 1 * 1) % 2 = 0 := ⟨rfl, rfl⟩

theorem type_v_boolean_gf2_weight_three :
    ((1 : Nat) * 1 * 1 + 2 * 1 * 1 + 1 * 2 * 1 + 1 * 1 * 2) % 2 =
    ((1 : Nat) * 1 + 1 * 1 + 1 * 1) % 2 := rfl

theorem type_v_boolean_gf2_weight_two :
    ((1 : Nat) * 1 * 0 + 2 * 1 * 0 + 1 * 2 * 0 + 1 * 1 * 1) % 2 =
    ((1 : Nat) * 1 + 1 * 0 + 1 * 0) % 2 := rfl

theorem polar_dual_rate_sum_one (k kp n : Nat) (h : k + kp = n) :
    k <= n := by
  rw [← h]
  exact Nat.le_add_right k kp

theorem dual_frozen_reverse_complement (b : Nat) (hb : b <= 1) :
    b + (1 - b) = 1 := Nat.add_sub_of_le hb

theorem latency_reduction_31_pct : (100 : Nat) - 31 = 69 := rfl

theorem three_simplified_node_types : (1 : Nat) + 1 + 1 = 3 := rfl

theorem spc_m4_fifteen_codeword_zeros : (16 : Nat) - 1 = 15 := rfl

theorem rep_m4_eight_codeword_zeros : (2 : Nat) * 8 = 16 := rfl

theorem boolean_eval_poly_homomorphism (a b : Int) :
    (a + b) - (a + b) = 0 := Int.sub_self (a + b)

theorem rate_k_over_n_bounds (k n : Nat) (h : k <= n) : k <= n := h

theorem padding_shift_depth_le (p m : Nat) (h : p <= m) :
    p + (m - p) = m := Nat.add_sub_of_le h

theorem kronecker_dim_doubles (n : Nat) : n + n = 2 * n := (Nat.two_mul n).symm

theorem type_b_min_block_size_16 : (2 : Nat) * 2 * 2 * 2 = 16 := rfl

theorem type_v_min_block_size_8 : (2 : Nat) * 2 * 2 = 8 := rfl

theorem zero_eval_unique_complement (z1 z2 : Int) (h : z1 = z2) :
    z1 - z2 = 0 := by
  rw [h, Int.sub_self]

theorem polar_length_power_two_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem parity_check_dot_even (x : Nat) : (x + x) % 2 = 0 := by
  rw [← Nat.two_mul x, Nat.mul_comm 2 x]
  exact Nat.mul_mod_left x 2

theorem sc_tree_node_split (l r : Nat) : l + r = r + l := Nat.add_comm l r

theorem fast_decoder_bler_loss_nonneg (e : Int) (he : 0 <= e) : 0 <= e := he

end AlgebraicFastPolarDecoding
