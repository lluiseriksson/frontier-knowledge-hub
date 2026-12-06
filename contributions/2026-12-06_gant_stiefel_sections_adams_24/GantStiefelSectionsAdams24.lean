namespace GantStiefelSectionsAdams24

theorem james_split_sphere_deg (n : Nat) : 1 <= n -> (4 * n - 4) + 4 = 4 * n := by
  intro h
  have h4 : 4 <= 4 * n := by
    simpa using Nat.mul_le_mul_left 4 h
  exact Nat.sub_add_cancel h4

theorem james_split_weight_step (n : Nat) : 1 <= n -> (2 * n - 1) + 1 = 2 * n := by
  intro h
  have h2 : 1 <= 2 * n := by
    have h12 : 2 <= 2 * n := by simpa using Nat.mul_le_mul_left 2 h
    exact Nat.le_trans (by decide : 1 <= 2) h12
  exact Nat.sub_add_cancel h2

theorem adams_denom_twenty_four : 3 * 8 = 24 := by
  rfl

theorem adams_sum_denom_twelve : 3 * 4 = 12 := by
  rfl

theorem raynaud_shift_three_to_one : 1 + 2 = 3 := by
  rfl

theorem projective_trunc_rank_two (n : Nat) : 2 <= n -> (n - 2) + 2 = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem stiefel_fiber_codim (r l : Nat) : r <= r + l := by
  exact Nat.le_add_right r l

theorem stably_free_type_sum (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem motivation_smash_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem blakers_massey_conn_add (m n : Nat) : (m + n + 1) - 1 = m + n := by
  exact Nat.add_sub_cancel (m + n) 1

theorem odd_parity_mod2_shift (k : Nat) : (2 * k + 1) - 1 = 2 * k := by
  exact Nat.add_sub_cancel (2 * k) 1

theorem suslin_raynaud_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem sl_gl_section_bound (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem truncated_p_k_rank (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem complex_realization_sub (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem adams_psi_pow_two : 2 * 2 = 4 := by
  rfl

theorem motivic_tate_twice (w : Nat) : w + w = 2 * w := by
  rw [<- Nat.two_mul]

theorem nisnevich_cd_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem zero_additive_identity (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem stably_free_bound_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

end GantStiefelSectionsAdams24
