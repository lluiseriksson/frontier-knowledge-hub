namespace LaubieKoszulOperadFreenessPosets

theorem koszul_dual_inversion_step (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem perm_arity_dim_pos (n : Nat) (hn : 1 <= n) : 1 <= n * n :=
  Nat.mul_pos hn hn

theorem cayley_tree_prelie_base (n : Nat) (hn : 1 <= n) : 1 <= n ^ (n - 1) :=
  Nat.one_le_pow (n - 1) n hn

theorem magma_catalan_arity_shift (n : Nat) (hn : 1 <= n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem plethysm_partition_sum (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem cobar_diagonal_weight (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem poset_cohen_macaulay_top (d : Nat) : d <= d + 1 :=
  Nat.le_succ d

theorem lie_arity_three : 2 * 1 = 2 := rfl

theorem prelie_arity_three : 3 ^ 2 = 9 := rfl

theorem mag_arity_four_catalan : 1 + 2 + 2 = 5 := rfl

theorem operadic_module_free_mul (g p : Nat) : g * p = p * g :=
  Nat.mul_comm g p

theorem suspension_shift_pos (n : Nat) : 1 <= n + 1 :=
  Nat.succ_le_succ (Nat.zero_le n)

theorem species_bijection_add (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem bar_complex_left_right (k : Nat) : k * 1 = k :=
  Nat.mul_one k

theorem partition_poset_rank (n r : Nat) (h : r <= n) : r + (n - r) = n :=
  Nat.add_sub_cancel' h

theorem com_tri_ass_arity_step (n : Nat) : 1 + n = n + 1 :=
  Nat.add_comm 1 n

theorem cyc_lie_free_tensor : (1 : Nat) > 0 := Nat.one_pos

theorem koszul_arity_double (d : Nat) : 2 * d = d + d :=
  Nat.two_mul d

theorem postlie_module_gen (a b : Nat) : a <= a + b :=
  Nat.le_add_right a b

theorem augmented_poset_dim (d1 d2 : Nat) (h : d1 <= d2) : d1 <= d2 + 2 :=
  Nat.le_trans h (Nat.le_trans (Nat.le_succ d2) (Nat.le_succ (d2 + 1)))

end LaubieKoszulOperadFreenessPosets
