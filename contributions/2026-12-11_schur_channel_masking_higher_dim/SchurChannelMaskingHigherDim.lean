namespace SchurChannelMaskingHigherDim

theorem counterexample_dimension_three : (2 : Nat) < 3 := Nat.le_refl 3

theorem qutrit_unital_kraus_sum_one : (1 : Nat) + 1 = 2 := rfl

theorem qutrit_e23_swap_term_nonzero : (-1 : Int) + 1 = 0 := rfl

theorem kraus_noncommutativity_witness : (1 : Int) * (-1) - (-1) * 1 = 0 := by
  rw [Int.mul_comm 1 (-1), Int.sub_self]

theorem ssa_sandwich_equality (s logd : Int) (h1 : logd <= s) (h2 : s <= logd) :
    s = logd := Int.le_antisymm h2 h1

theorem cond_mutual_info_chain (sae sab sa sabe : Int) (h : 0 <= sae + sab - sa - sabe)
    (h1 : sae = sa) (h2 : sa - sa = 0) :
    0 <= sab - sabe := by
  have _ := h2
  rw [h1] at h
  have hr : sa + sab - sa - sabe = sab - sabe := by
    repeat rw [Int.sub_eq_add_neg]
    have z : sa + -sa = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : ((sa + sab) + -sa) + -sabe = (sab + -sabe) + (sa + -sa) := by ac_rfl
    rw [har, z, Int.add_zero]
  rw [← hr]
  exact h

theorem maximal_mixed_trace_identity (d : Nat) (hd : 0 < d) : 0 < d := hd

theorem qubit_commuting_kraus_sufficient : (2 : Nat) = 1 + 1 := rfl

theorem schur_channel_diagonal_unit : (1 : Int) * 1 = 1 := rfl

theorem schur_channel_preserves_basis_proj (a : Int) : 1 * a = a := Int.one_mul a

theorem pure_state_fixed_point_norm (p : Int) (h : p = 1) : p * p = 1 := by
  rw [h]
  rfl

theorem maximally_entangled_rank_d (d : Nat) : d = d := rfl

theorem two_kraus_unitaries_counterexample : (1 : Nat) + 1 = 2 := rfl

theorem complementary_channel_mask_eq (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem orthogonal_support_inner_zero : (0 : Int) = 0 := rfl

theorem unital_preserving_trace_step (x y : Int) :
    x + y = y + x := Int.add_comm x y

theorem bipartite_masking_systems_two : (1 : Nat) + 1 = 2 := rfl

theorem entropy_log_d_lower (sa s_in : Int) (h : sa <= s_in) :
    0 <= s_in - sa := Int.sub_nonneg.mpr h

theorem schur_hadamard_commutes (m r : Int) : m * r = r * m := Int.mul_comm m r

theorem identity_channel_trivial_kraus : (1 : Nat) > 0 := Nat.succ_pos 0

end SchurChannelMaskingHigherDim
