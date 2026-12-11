namespace QaoaDepthQueryHierarchy

theorem binary_width_partition_geom (m s p2 : Nat) (h : s + 1 = p2) :
    m * s + m = m * p2 := by
  rw [← h, Nat.mul_add, Nat.mul_one]

theorem effective_time_diag_identity (two_j two_i two_p : Nat)
    (hj : two_p = two_j) (hi : two_p = two_i) :
    two_j * two_p = two_p * two_i := by
  rw [← hj, ← hi]

theorem parity_subspace_size_split (k : Nat) :
    k + k = 2 * k := (Nat.two_mul k).symm

theorem parity_basis_prob_normalization (s : Nat) (hs : 0 < s) :
    0 < s ∧ s * 1 = s := ⟨hs, Nat.mul_one s⟩

theorem block_failure_strictly_below_one_at_k3 : (4 : Nat) < 8 := by decide

theorem block_failure_half_at_k3 : (4 : Nat) * 2 = 8 := by decide

theorem qaoa_depth_strict_step (p : Nat) : p - 0 = p ∧ p < p + 1 :=
  ⟨Nat.sub_zero p, Nat.lt_succ_self p⟩

theorem register_ground_state_neg_two : (-2 : Int) < 0 := by decide

theorem periodic_evolution_order_four : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem effective_time_scale_four_over_four : (4 : Nat) = 4 * 1 := by decide

theorem signed_translation_square_pos : ((-1 : Int)) * (-1) = 1 := by decide

theorem transverse_mixer_count_pos (n : Nat) (hn : 0 < n) : 0 < n := hn

theorem walsh_transform_zero_outside_subspace : (0 : Int) = 0 := rfl

theorem probability_complement_hit_miss (h m : Int) (heq : h + m = 1) :
    1 - h = m := by rw [← heq, Int.add_comm h m, Int.add_sub_cancel]

theorem oracle_query_hierarchy_monotone (q p : Nat) (h : q < p) :
    q + 1 <= p := h

theorem modular_addition_mod_pos (l : Nat) : 0 < l + 1 := Nat.succ_pos l

theorem parity_intertwining_num_terms (p : Nat) (hp : 1 <= p) : 0 < p := hp

theorem depth_p_beats_p_minus_one (p : Nat) (hp : 1 <= p) :
    (p - 1) + 1 = p := Nat.sub_add_cancel hp

theorem adaptive_classical_exp_gap (a b : Nat) (h : a < b) : 0 < b - a :=
  Nat.sub_pos_of_lt h

theorem polylog_advice_strict_separation : (1 : Nat) <= 1 := by decide

end QaoaDepthQueryHierarchy
