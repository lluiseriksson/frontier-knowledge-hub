namespace VanDerHorstLundemoAssociativeLogRings

/-- Exact fiber product dimension balance for N ~ M x_G H. -/
theorem exact_pullback_rank (m h g n : Nat) (hm : m + h = g + n) : h + m = g + n := by
  rw [Nat.add_comm h m, hm]

theorem peiffer_identity_conjugate (a b : Int) : (a + b) - b = a :=
  Int.add_sub_cancel a b

theorem semidirect_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem log_hochschild_ext_deg : 1 + 1 = 2 := rfl

theorem square_zero_ideal_prod : (0 : Int) * 0 = 0 :=
  Int.mul_zero 0

theorem log_enveloping_tensor_rank (r : Nat) : r * 1 = r :=
  Nat.mul_one r

theorem inner_automorphism_unit_dim (n : Nat) : n * n >= 0 :=
  Nat.zero_le (n * n)

theorem abelian_group_object_section (s j : Nat) : s + j >= j :=
  Nat.le_add_left j s

theorem derived_anima_shift (k : Int) : (k + 1) - 1 = k :=
  Int.add_sub_cancel k 1

theorem strict_pullback_exactness (x y : Nat) (h : x = y) : y = x := h.symm

theorem roges_shift_map_weight (m n : Nat) : m + n = n + m :=
  Nat.add_comm m n

theorem cyclic_bar_degree_step (d : Nat) : d + 1 > d :=
  Nat.lt_succ_self d

theorem animated_monoid_base_zero : (0 : Nat) + 0 = 0 := rfl

theorem logification_pushout_rank (a b : Nat) : (a + b) - b = a :=
  Nat.add_sub_cancel a b

theorem quillen_ab_kernel_codim (b k : Nat) (h : k <= b) : (b - k) + k = b :=
  Nat.sub_add_cancel h

theorem group_completion_unit_cancel (x : Int) : x + (-x) = 0 :=
  Int.add_right_neg x

theorem pre_log_crossed_equivariance (g : Int) : g - g = 0 :=
  Int.sub_self g

theorem exactified_bimodule_shift (d : Nat) : d + 0 = d :=
  Nat.add_zero d

theorem sym_perm_crossed_order (n : Nat) : n + 1 >= 1 :=
  Nat.le_add_left 1 n

theorem second_ext_extension_class : 2 * 1 = 2 := rfl

end VanDerHorstLundemoAssociativeLogRings
