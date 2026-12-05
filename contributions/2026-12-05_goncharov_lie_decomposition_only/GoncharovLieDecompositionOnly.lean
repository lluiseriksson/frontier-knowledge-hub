namespace GoncharovLieDecompositionOnly

theorem t01_total_star_sum_n1 : (2 : Nat) ^ 0 = 1 := by rfl

theorem t02_total_star_sum_n2 : (2 : Nat) ^ 1 = 2 := by rfl

theorem t03_total_star_sum_n3 : (2 : Nat) ^ 2 = 4 := by rfl

theorem t04_total_star_sum_n4 : (2 : Nat) ^ 3 = 8 := by rfl

theorem t05_star_binomial_sum_step (n : Nat) :
    (2 : Nat) ^ (n + 1) = 2 ^ n + 2 ^ n := by
  rw [Nat.pow_succ', Nat.two_mul]

theorem t06_spanning_tree_edges (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem t07_e_inf_bideg_diff (n : Nat) : (2 * n - 1) - n = n - 1 ∨ n = 0 := by
  cases n with
  | zero => right; rfl
  | succ k =>
    left
    have h : 2 * (k + 1) - 1 = (k + 1) + k := by
      have hmul : 2 * (k + 1) = ((k + 1) + k) + 1 := by
        calc 2 * (k + 1) = 2 * k + 2 * 1 := Nat.mul_add 2 k 1
          _ = (k + k) + (1 + 1) := by rw [Nat.two_mul k]
          _ = ((k + k) + 1) + 1 := (Nat.add_assoc (k + k) 1 1).symm
          _ = (k + (k + 1)) + 1 := by rw [Nat.add_assoc k k 1]
          _ = ((k + 1) + k) + 1 := by rw [Nat.add_comm k (k + 1)]
      rw [hmul, Nat.add_sub_cancel]
    rw [h, Nat.add_comm (k + 1) k]
    exact Nat.add_sub_cancel k (k + 1)

theorem t08_shuffle_sum_len (p q : Nat) : p + q = q + p :=
  Nat.add_comm p q

theorem t09_shuffle_pos_terms (p q : Nat) (hp : 1 ≤ p) (hq : 1 ≤ q) :
    2 ≤ p + q :=
  Nat.add_le_add hp hq

theorem t10_star_sign_period : ((-1 : Int) * (-1)) = 1 := by rfl

theorem t11_k4_cayley_trees : (4 : Nat) ^ 2 = 16 := by rfl

theorem t12_k3_cayley_trees : (3 : Nat) ^ 1 = 3 := by rfl

theorem t13_corr_rel_num_reduction : (4 : Nat) - 3 = 1 := by rfl

theorem t14_left_right_star_lens (n j : Nat) (hj1 : 1 ≤ j) (hjn : j ≤ n) :
    (j - 1) + (n - j) = n - 1 := by
  have h1 : j - 1 + (n - j) + 1 = (j - 1 + 1) + (n - j) := by
    rw [Nat.add_assoc (j - 1) (n - j) 1, Nat.add_comm (n - j) 1, ← Nat.add_assoc (j - 1) 1 (n - j)]
  have hj : j - 1 + 1 = j := Nat.sub_add_cancel hj1
  have hn : j + (n - j) = n := Nat.add_sub_of_le hjn
  have htot : (j - 1) + (n - j) + 1 = n := by rw [h1, hj, hn]
  calc (j - 1) + (n - j) = ((j - 1) + (n - j) + 1) - 1 :=
        (Nat.add_sub_cancel ((j - 1) + (n - j)) 1).symm
    _ = n - 1 := by rw [htot]

theorem t15_decomp_pair_count (n : Nat) : 0 + (n + 1) = n + 1 :=
  Nat.zero_add (n + 1)

theorem t16_cyclic_shift_order (n : Nat) : (n + 1) % (n + 1) = 0 :=
  Nat.mod_self (n + 1)

theorem t17_edge_pair_symm (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem t18_sgn_range_two : (1 : Int) + (-1) = 0 := by rfl

theorem t19_tensor_arity_step (n : Nat) : (n - 1) + 1 = n ∨ n = 0 := by
  cases n with
  | zero => right; rfl
  | succ k => left; exact rfl

theorem t20_homogeneity_redundancy : (1 : Nat) + 0 = 1 := by rfl

end GoncharovLieDecompositionOnly