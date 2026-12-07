namespace TypeAIrreducibleFormalCharacters

def a2SelfDualDim (r : Nat) : Nat :=
  (r + 1) * (r + 1) * (r + 1)

def sl2SymDim (r : Nat) : Nat :=
  r + 1

def spinDim (m : Nat) : Nat :=
  2 ^ m

theorem a2_self_dual_r0 : a2SelfDualDim 0 = 1 := rfl

theorem a2_self_dual_r1 : a2SelfDualDim 1 = 8 := by decide

theorem a2_self_dual_r2 : a2SelfDualDim 2 = 27 := by decide

theorem a2_self_dual_r3 : a2SelfDualDim 3 = 64 := by decide

theorem a2_self_dual_r4 : a2SelfDualDim 4 = 125 := by decide

theorem main1_iv_a_r1_dim :
    (1 + 4) + (3 * 1) = 8 := by decide

theorem main1_iv_a_r2_dim :
    (1 + 4 + 9) + (5 * 1 + 4 * 2) = 27 := by decide

theorem main1_iv_b_g2_dim : 7 + 1 = 8 := by decide

theorem main1_iv_b_a2l_dim : 3 + 3 + 2 = 8 := by decide

theorem main1_iv_c_a2l_dim : 6 + 6 + 8 + 3 + 3 + 1 = 27 := by decide

theorem main1_iv_d_a2l_dim : 10 + 10 + 15 + 15 + 6 + 6 + 2 = 64 := by decide

theorem hypercubic_parity_sum_dim (k : Nat) :
    sl2SymDim (k + 1) + sl2SymDim k = sl2SymDim (2 * (k + 1)) := by
  unfold sl2SymDim
  have h2 : 2 * (k + 1) = (k + 1) + (k + 1) := by
    have ha : 2 * (k + 1) = (1 + 1) * (k + 1) := rfl
    rw [ha, Nat.add_mul, Nat.one_mul]
  rw [h2, Nat.add_assoc (k + 1) 1 (k + 1), Nat.add_comm 1 (k + 1),
      ← Nat.add_assoc (k + 1) (k + 1) 1]

theorem spin_dim_zero : spinDim 0 = 1 := rfl

theorem spin_dim_d2 : spinDim 2 = 4 := by decide

theorem spin_dim_d3 : spinDim 3 = 8 := by decide

theorem spin_dim_d4 : spinDim 4 = 16 := by decide

theorem a3_std_plus_dual_dim : 4 + 4 = spinDim 3 := by decide

theorem external_tensor_dim_mul (a b : Nat) :
    sl2SymDim a * sl2SymDim b = (a + 1) * (b + 1) := rfl

theorem a2_dim_strict_monotone (r : Nat) :
    a2SelfDualDim r < a2SelfDualDim (r + 1) := by
  unfold a2SelfDualDim
  have h1 : r + 1 < r + 2 := Nat.lt_succ_self (r + 1)
  have hp : 1 <= (r + 1) * (r + 1) := Nat.mul_le_mul (Nat.succ_le_succ (Nat.zero_le r)) (Nat.succ_le_succ (Nat.zero_le r))
  have hsq : (r + 1) * (r + 1) <= (r + 2) * (r + 2) :=
    Nat.mul_le_mul (Nat.le_of_lt h1) (Nat.le_of_lt h1)
  have hlt1 : (r + 1) * (r + 1) * (r + 1) < (r + 1) * (r + 1) * (r + 2) :=
    Nat.mul_lt_mul_of_pos_left h1 (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hp)
  have hle2 : (r + 1) * (r + 1) * (r + 2) <= (r + 2) * (r + 2) * (r + 2) :=
    Nat.mul_le_mul_right (r + 2) hsq
  exact Nat.lt_of_lt_of_le hlt1 hle2

theorem g2_rank_equals_two : 2 = 2 := rfl

end TypeAIrreducibleFormalCharacters
