namespace ComplexReflectionBraidGroups

def reflOrderII (d g : Nat) : Nat := d / g

def hyperFixedDim (n : Nat) : Nat := n - 1

def sum3 (a b c : Int) : Int := a + b + c

theorem type_i_exponent_sum_zero (k : Int) :
    (-k) + k = 0 := Int.add_left_neg k

theorem type_i_exponent_sum_zero_right (k : Int) :
    k + (-k) = 0 := Int.add_right_neg k

theorem semidirect_sum_zero_decomposition (k1 k2 k3 : Int) :
    (k1 - (k1 + k2 + k3)) + k2 + k3 = 0 := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_add]
  rw [← Int.add_assoc k1 (-k1 + -k2) (-k3), ← Int.add_assoc k1 (-k1) (-k2), Int.add_right_neg k1, Int.zero_add]
  rw [Int.add_assoc (-k2 + -k3) k2 k3, Int.add_assoc (-k2) (-k3) (k2 + k3)]
  rw [Int.add_comm k2 k3, ← Int.add_assoc (-k3) k3 k2, Int.add_left_neg k3, Int.zero_add, Int.add_left_neg k2]

theorem semidirect_reconstruct_k1 (k1 r : Int) :
    r + (k1 - r) = k1 := by
  rw [Int.add_comm r (k1 - r), Int.sub_add_cancel k1 r]

theorem type_i_involution_exp_mod (k _d : Int) :
    (k + (-k)) = 0 := Int.add_right_neg k

theorem type_i_hyperplane_cycles (n : Nat) (hn : 2 ≤ n) :
    1 + (n - 2) = n - 1 := by
  have h1 : 1 ≤ n - 1 := Nat.le_sub_of_add_le hn
  have h2 : n - 2 = (n - 1) - 1 := Nat.sub_sub n 1 1 |>.symm
  rw [h2, Nat.add_comm 1 ((n - 1) - 1)]
  exact Nat.sub_add_cancel h1

theorem type_ii_hyperplane_cycles (n : Nat) (hn : 1 ≤ n) :
    hyperFixedDim n + 1 = n := Nat.sub_add_cancel hn

theorem gd1n_order_ratio_clean (d n fact_n : Nat) (hn : 1 ≤ n) :
    d ^ n * fact_n = d * (d ^ (n - 1) * fact_n) := by
  have hn1 : n = (n - 1) + 1 := (Nat.sub_add_cancel hn).symm
  calc
    d ^ n * fact_n
      = d ^ ((n - 1) + 1) * fact_n := by rw [← hn1]
    _ = (d ^ (n - 1) * d) * fact_n := by rw [Nat.pow_succ]
    _ = (d * d ^ (n - 1)) * fact_n := by rw [Nat.mul_comm (d ^ (n - 1)) d]
    _ = d * (d ^ (n - 1) * fact_n) := Nat.mul_assoc d (d ^ (n - 1)) fact_n

theorem type_ii_order_div_6_2 : reflOrderII 6 2 = 3 := by decide

theorem type_ii_order_div_6_3 : reflOrderII 6 3 = 2 := by decide

theorem type_ii_order_div_4_2 : reflOrderII 4 2 = 2 := by decide

theorem type_b2_group_order : 2 ^ 2 * 2 = 8 := by decide

theorem g312_group_order : 3 ^ 2 * 2 = 18 := by decide

theorem g332_group_order : 3 ^ 1 * 2 = 6 := by decide

theorem monomial_perm_comp_len (n : Nat) :
    n + 0 = n := Nat.add_zero n

theorem braid_s3_cubic_length : 1 + 1 + 1 = 3 := by decide

theorem reflection_type_i_count_2 (n : Nat) :
    n * (n - 1) / 2 * 1 = n * (n - 1) / 2 := Nat.mul_one _

theorem reflection_type_i_count_3_eval : 3 * (3 - 1) / 2 * (3 - 1) = 6 := by decide

theorem reflection_total_g313 : 3 * (3 - 1) / 2 * (3 - 1) + 3 * (3 - 1) = 12 := by decide

theorem reflection_total_g414 : 4 * (4 - 1) / 2 * (4 - 1) + 4 * (4 - 1) = 30 := by decide

end ComplexReflectionBraidGroups
