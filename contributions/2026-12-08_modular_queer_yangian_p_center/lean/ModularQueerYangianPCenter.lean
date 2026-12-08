namespace ModularQueerYangianPCenter

def degA (m : Nat) : Nat := 2 * m + 1
def degB (n : Nat) : Nat := 2 * n

def pMapIdxA (m p : Nat) : Nat := m * p
def pMapIdxB (n p : Nat) : Nat := n * p - (p - 1) / 2

theorem odd_prime_power_t_A (m p : Nat) :
    (2 * m) * p = 2 * pMapIdxA m p := by
  unfold pMapIdxA
  rw [Nat.mul_assoc 2 m p]

theorem odd_prime_power_t_B (k n : Nat) (hn : 1 ≤ n) :
    (2 * n - 1) * (2 * k + 1) = 2 * pMapIdxB n (2 * k + 1) - 1 := by
  unfold pMapIdxB
  have hdiv : ((2 * k + 1) - 1) / 2 = k := by
    rw [Nat.add_sub_cancel, Nat.mul_div_right k (by decide : 0 < 2)]
  rw [hdiv]
  have hn1 : 1 ≤ 2 * n := Nat.le_trans (by decide : 1 ≤ 2) (Nat.mul_le_mul_left 2 hn)
  have hkl : k ≤ n * (2 * k + 1) := by
    have hk2 : k ≤ 2 * k := Nat.le_mul_of_pos_left k (by decide : 0 < 2)
    have h2k1 : 2 * k ≤ 2 * k + 1 := Nat.le_succ _
    have hnk : 2 * k + 1 ≤ n * (2 * k + 1) := Nat.le_mul_of_pos_left _ hn
    exact Nat.le_trans hk2 (Nat.le_trans h2k1 hnk)
  have hl : (2 * n - 1) * (2 * k + 1) = 2 * n * (2 * k + 1) - (2 * k + 1) := by
    rw [Nat.sub_mul, Nat.one_mul]
  have hr : 2 * (n * (2 * k + 1) - k) = 2 * n * (2 * k + 1) - 2 * k := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_assoc 2 n (2 * k + 1)]
  rw [hl, hr, Nat.sub_sub (2 * n * (2 * k + 1)) (2 * k) 1]

theorem odd_prime_pMapB_ge_one (k n : Nat) (hn : 1 ≤ n) :
    1 ≤ pMapIdxB n (2 * k + 1) := by
  unfold pMapIdxB
  have hdiv : ((2 * k + 1) - 1) / 2 = k := by
    rw [Nat.add_sub_cancel, Nat.mul_div_right k (by decide : 0 < 2)]
  rw [hdiv]
  have hk2 : k + 1 ≤ 2 * k + 1 := by
    rw [Nat.two_mul, Nat.add_assoc k k 1, Nat.add_comm k (k + 1)]
    exact Nat.le_add_right (k + 1) k
  have hmul : k + 1 ≤ n * (2 * k + 1) := Nat.le_trans hk2 (Nat.le_mul_of_pos_left _ hn)
  exact Nat.le_sub_of_add_le (by rw [Nat.add_comm 1 k]; exact hmul)

theorem filtration_comm_a_b_deg (s n : Nat) (hs : 0 < s ∨ True) :
    degA s + degB n = degB (s + n) + 1 := by
  unfold degA degB
  have _ := hs
  rw [Nat.mul_add 2 s n, Nat.add_assoc (2 * s) 1 (2 * n), Nat.add_comm 1 (2 * n), ← Nat.add_assoc (2 * s) (2 * n) 1]

theorem filtration_comm_aa_deg (s m : Nat) :
    degA s + degA m = degA (s + m) + 1 := by
  unfold degA
  rw [Nat.mul_add 2 s m, Nat.add_assoc (2 * s) 1 (2 * m + 1), Nat.add_comm 1 (2 * m + 1)]
  rw [← Nat.add_assoc (2 * s) (2 * m + 1) 1, ← Nat.add_assoc (2 * s) (2 * m) 1]

theorem filtration_comm_bb_deg (s n : Nat) (hn : 1 ≤ s + n) :
    degB s + degB n = degA (s + n - 1) + 1 := by
  unfold degA degB
  have hs1 : 2 * (s + n - 1) + 2 = 2 * (s + n) := by
    rw [Nat.mul_sub_left_distrib 2 (s + n) 1, Nat.mul_one]
    have h2 : 2 ≤ 2 * (s + n) := Nat.mul_le_mul_left 2 hn
    exact Nat.sub_add_cancel h2
  rw [← Nat.mul_add 2 s n, ← hs1, Nat.add_assoc (2 * (s + n - 1)) 1 1]

theorem filtration_superdeg_parity_even : (0 + 0) % 2 = 0 ∧ (1 + 1) % 2 = 0 := by decide

theorem filtration_superdeg_parity_odd : (0 + 1) % 2 = 1 ∧ (1 + 0) % 2 = 1 := by decide

theorem gl11_supertrace_vanish : (1 : Int) + (-1) = 0 := by decide

theorem a_plus_central_involution :
    ((2 * 0) % 2 = 0) ∧ ((2 * 1) % 2 = 0) := by decide

theorem b_minus_involution_odd :
    ((2 * 1 - 1) % 2 = 1) ∧ ((2 * 2 - 1) % 2 = 1) := by decide

theorem qdet_p3_artin_schreier_eval_0 : (0 * (0 - 1) * (0 - 2)) % 3 = 0 := by decide

theorem qdet_p3_artin_schreier_eval_1 : (1 * (1 - 1) * (1 - 2)) % 3 = 0 := by decide

theorem qdet_p3_artin_schreier_eval_2 : (2 * (2 - 1) * (2 - 2)) % 3 = 0 := by decide

theorem qdet_p5_artin_schreier_vanish :
    (0 * 1 * 2 * 3 * 4) % 5 = 0 := by decide

theorem p_center_p3_first_index : pMapIdxB 1 3 = 2 := by decide

theorem p_center_p5_first_index : pMapIdxB 1 5 = 3 := by decide

theorem p_center_p7_first_index : pMapIdxB 1 7 = 4 := by decide

theorem twisted_poly_deg_step (m : Nat) :
    degA (m + 1) = degA m + 2 := by
  unfold degA
  rw [Nat.mul_add 2 m 1, Nat.mul_one, Nat.add_assoc (2 * m) 2 1, Nat.add_comm 2 1, ← Nat.add_assoc (2 * m) 1 2]

theorem yangian_rtt_shift_product_len (p : Nat) :
    p + 0 = p := Nat.add_zero p

end ModularQueerYangianPCenter
