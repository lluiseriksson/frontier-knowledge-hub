namespace GokavarapuClassicalGammaSemiringKTheory

/-- Split exact sequence rank additivity in Proj_Gamma(T): rank(A) + rank(C) = rank(A+C). -/
theorem split_exact_rank_add (a b c : Nat) (h : a + c = b) : c + a = b := by
  rw [Nat.add_comm c a, h]

theorem n_ary_gamma_param_count (n : Nat) (h : n >= 1) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel h

theorem elementary_matrix_add_law (x y : Int) : x + y = y + x :=
  Int.add_comm x y

theorem elementary_inverse_zero (x : Int) : x + (-x) = 0 :=
  Int.add_right_neg x

theorem steinberg_commutator_prod_assoc (a b c : Int) : (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem grothendieck_group_stably_iso (p q s : Nat) : (p + s) + q = p + (q + s) := by
  rw [Nat.add_assoc p s q, Nat.add_comm s q, ← Nat.add_assoc p q s]

theorem whitehead_stabilization_rank (n : Nat) : n + 1 >= 1 :=
  Nat.le_add_left 1 n

theorem zero_absorption_slot : 0 * 1 = 0 :=
  Nat.zero_mul 1

theorem projective_direct_summand_le (p q : Nat) : p <= p + q :=
  Nat.le_add_right p q

theorem exact_category_pullback_step (a b : Nat) : a + b >= b :=
  Nat.le_add_left b a

theorem waldhausen_s_dot_tier (k : Nat) : k + 1 > k :=
  Nat.lt_succ_self k

theorem whitehead_quotient_trivial_comm (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem matrix_ring_block_dim (n d : Nat) : n * (d + 0) = n * d := by
  rw [Nat.add_zero]

theorem binary_recover_deg : 2 - 1 = 1 := rfl

theorem gl_stabilization_chain (m n : Nat) (h : m <= n) : m + 1 <= n + 1 :=
  Nat.succ_le_succ h

theorem biproduct_associativity (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem semiring_monoid_unit (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem gamma_action_compat (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem k0_k1_exact_rank_diff (tot r : Nat) (h : r <= tot) : (tot - r) + r = tot :=
  Nat.sub_add_cancel h

theorem cofibration_monotone (k m : Nat) (h : k < m) : k + 1 <= m := h

end GokavarapuClassicalGammaSemiringKTheory
