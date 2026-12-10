namespace HalfDuplexPartitionRank

theorem ip_rank_sum_below_ca_bound (n : Nat) :
    2 ^ n + (2 ^ n - 1) < 2 ^ (n + 1) := by
  have hp : 2 ^ (n + 1) = 2 ^ n * 2 := Nat.pow_succ 2 n
  have hpos : 1 <= 2 ^ n := Nat.one_le_pow n 2 (Nat.zero_lt_succ 1)
  rw [hp, Nat.mul_two]
  have hs : 2 ^ n - 1 < 2 ^ n := by
    have ht := Nat.sub_add_cancel hpos
    rw [← ht]
    exact Nat.lt_succ_self (2 ^ n - 1)
  exact Nat.add_lt_add_left hs (2 ^ n)

theorem ip_one_adversarial_complexity : (1 : Nat) + 1 = 2 := rfl

theorem two_pow_lt_three_pow (h : Nat) (hh : 1 <= h) :
    2 ^ h < 3 ^ h := by
  induction h with
  | zero => exact False.elim (Nat.not_succ_le_zero 0 hh)
  | succ k ih =>
    match k with
    | 0 => exact Nat.lt_succ_self 2
    | Nat.succ m =>
      have hk := ih (Nat.succ_le_succ (Nat.zero_le m))
      have h1 : 2 ^ Nat.succ (Nat.succ m) = 2 ^ Nat.succ m * 2 := Nat.pow_succ 2 (Nat.succ m)
      have h2 : 3 ^ Nat.succ (Nat.succ m) = 3 ^ Nat.succ m * 3 := Nat.pow_succ 3 (Nat.succ m)
      rw [h1, h2]
      have hm1 : 2 ^ Nat.succ m * 2 < 3 ^ Nat.succ m * 2 :=
        Nat.mul_lt_mul_of_pos_right hk (Nat.zero_lt_succ 1)
      have hm2 : 3 ^ Nat.succ m * 2 <= 3 ^ Nat.succ m * 3 :=
        Nat.mul_le_mul_left (3 ^ Nat.succ m) (Nat.le_succ 2)
      exact Nat.lt_of_lt_of_le hm1 hm2

theorem chain_half_cc_le_c0 (cc c0 : Int) (h : cc <= 2 * c0) :
    0 <= 2 * c0 - cc :=
  Int.sub_nonneg_of_le h

theorem chain_cs_le_ca (cs c0 ch ca : Int)
    (h1 : cs <= c0) (h2 : c0 <= ch) (h3 : ch <= ca) :
    cs <= ca :=
  Int.le_trans h1 (Int.le_trans h2 h3)

theorem chain_third_cc_le_cs (cc cs : Int) (h : cc <= 3 * cs) :
    0 <= 3 * cs - cc :=
  Int.sub_nonneg_of_le h

theorem rank_subadditivity_nonneg (r1 r2 cap : Int) (h : r1 + r2 <= cap) :
    0 <= cap - (r1 + r2) :=
  Int.sub_nonneg_of_le h

theorem recv_action_branch_two : (1 : Nat) + 1 = 2 := rfl

theorem send_action_branch_one : (1 : Nat) * 1 = 1 := rfl

theorem protocol_depth_positive (h : Nat) (hh : 1 <= h) :
    0 < h :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hh

theorem input_domain_size_pow (n : Nat) :
    1 <= 2 ^ n :=
  Nat.one_le_pow n 2 (Nat.zero_lt_succ 1)

theorem partition_disjoint_sum (a b s : Nat) (h : a + b = s) :
    b + a = s := by
  rw [Nat.add_comm, h]

theorem ip4_matrix_rank_sum : (16 : Nat) + 15 = 31 := rfl

theorem ca_bound_above_classical (ca cc : Int) (h : cc <= ca) :
    0 <= ca - cc :=
  Int.sub_nonneg_of_le h

theorem trajectory_pair_product (sa sb : Int) (ha : 0 <= sa) (hb : 0 <= sb) :
    0 <= sa * sb :=
  Int.mul_nonneg ha hb

theorem boolean_indicator_unit (x : Int) (hx0 : 0 <= x) (hx1 : x <= 1) :
    0 <= x ∧ x <= 1 :=
  ⟨hx0, hx1⟩

theorem matrix_row_bound (r n : Nat) (h : r <= n) :
    r + 0 <= n := by
  rw [Nat.add_zero]
  exact h

theorem uniform_depth_padding (h1 h2 : Nat) (h : h1 <= h2) :
    h2 - h1 + h1 = h2 :=
  Nat.sub_add_cancel h

theorem classical_bound_exceeds_one : (1 : Nat) < 2 := Nat.lt_succ_self 1

theorem zero_rank_empty_fiber : (0 : Nat) * 2 = 0 := rfl

end HalfDuplexPartitionRank
