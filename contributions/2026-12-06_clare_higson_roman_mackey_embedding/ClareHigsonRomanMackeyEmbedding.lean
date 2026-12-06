namespace ClareHigsonRomanMackeyEmbedding

theorem cartan_sum_comm (k s : Nat) : k + s = s + k := by
  exact Nat.add_comm k s

theorem symmetric_space_sub_cancel (k g : Nat) : k <= g -> k + (g - k) = g := by
  intro h
  exact Nat.add_sub_cancel' h

theorem iwasawa_triple_assoc (k a n : Nat) : (k + a) + n = k + (a + n) := by
  exact Nat.add_assoc k a n

theorem deformation_shift (t : Nat) : (t + 1) - 1 = t := by
  exact Nat.add_sub_cancel t 1

theorem real_split_double (d : Nat) : d + d = 2 * d := by
  rw [<- Nat.two_mul]

theorem parabolic_rank_le (r n : Nat) : r <= r + n := by
  exact Nat.le_add_right r n

theorem tempered_dual_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem nilpotent_dim_sub (g p : Nat) : g - p <= g := by
  exact Nat.sub_le g p

theorem haar_weight_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem r_group_order_le (w k : Nat) : w <= w * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left w (Nat.le_add_left 1 k)

theorem assembly_step_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem mapping_cone_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_rescaling_id (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem k_type_mult_nonneg (m : Nat) : 0 <= m := by
  exact Nat.zero_le m

theorem sl2_symmetric_dim : 2 + 1 = 3 := by
  rfl

theorem cartan_motion_pair : 1 + 1 = 2 := by
  rfl

theorem degree_step_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem sp2_dim_bound (n : Nat) : n <= n + 2 := by
  exact Nat.le_add_right n 2

theorem parabolic_count_four : 2 * 2 = 4 := by
  rfl

theorem zero_fiber_base : (0 : Nat) + 0 = 0 := by
  rfl

end ClareHigsonRomanMackeyEmbedding
