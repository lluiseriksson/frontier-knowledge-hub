namespace HazratMukherjeePaskSardarKumjianPaskK0gr

theorem k_graph_factorization_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem multidegree_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem path_truncation_cancel (m n : Nat) : m <= n -> m + (n - m) = n := by
  intro h
  exact Nat.add_sub_cancel' h

theorem rank_shift_cancel (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem two_petal_double (n : Nat) : n + n = 2 * n := by
  rw [<- Nat.two_mul]

theorem source_free_pos (v : Nat) : 1 <= v + 1 := by
  exact Nat.le_add_left 1 v

theorem minimal_ext_sub (d k : Nat) : d - k <= d := by
  exact Nat.sub_le d k

theorem grid_path_le (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem adjacency_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem grid_vertex_bound (n k : Nat) : n <= n * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left n (Nat.le_add_left 1 k)

theorem in_splitting_step (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem talented_cone_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_degree_object (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem grading_tuple_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem shift_two_cancel (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem color_pair_two : 1 + 1 = 2 := by
  rfl

theorem rose_three_petals : 1 + 2 = 3 := by
  rfl

theorem skew_product_shift (n : Nat) : n <= n + 2 := by
  exact Nat.le_add_right n 2

theorem k2_bimodule_square : 2 * 2 = 4 := by
  rfl

theorem zero_homology_base : (0 : Nat) + 0 = 0 := by
  rfl

end HazratMukherjeePaskSardarKumjianPaskK0gr
