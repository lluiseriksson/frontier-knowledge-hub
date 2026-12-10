namespace CausalDedupDistillation

theorem reward_diff_upper (r1 r2 : Int) (h1 : 0 <= r1) (h2 : r2 <= 1) :
    r2 - r1 <= 1 := by
  have hle : r2 - r1 <= r2 := by
    rw [Int.sub_eq_add_neg]
    have hneg : -r1 <= 0 := Int.neg_nonpos_of_nonneg h1
    have hsum : r2 + -r1 <= r2 + 0 := Int.add_le_add_left hneg r2
    rw [Int.add_zero] at hsum
    exact hsum
  exact Int.le_trans hle h2

theorem reward_diff_lower (r1 r2 : Int) (h1 : r1 <= 1) (h2 : 0 <= r2) :
    -1 <= r2 - r1 := by
  have h1neg : -1 <= -r1 := Int.neg_le_neg h1
  have hsum : 0 + -1 <= r2 + -r1 := Int.add_le_add h2 h1neg
  rw [Int.zero_add, ← Int.sub_eq_add_neg] at hsum
  exact hsum

theorem triangle_error_upper (s m c eta eps : Int)
    (h1 : s - m <= eta) (h2 : m - c <= eps) :
    s - c <= eta + eps := by
  have hsum : (s - m) + (m - c) <= eta + eps := Int.add_le_add h1 h2
  have heq : (s - m) + (m - c) = s - c := by
    have hm : m + -m = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.add_assoc, ← Int.add_assoc (-m) m (-c), Int.add_comm (-m) m, hm, Int.zero_add]
  rw [heq] at hsum
  exact hsum

theorem triangle_error_lower (s m c eta eps : Int)
    (h1 : m - s <= eta) (h2 : c - m <= eps) :
    c - s <= eta + eps := by
  have hsum : (m - s) + (c - m) <= eta + eps := Int.add_le_add h1 h2
  have heq : (m - s) + (c - m) = c - s := by
    have hm : m + -m = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.add_comm (m + -s) (c + -m)]
    rw [Int.add_assoc, ← Int.add_assoc (-m) m (-s), Int.add_comm (-m) m, hm, Int.zero_add]
  rw [heq] at hsum
  exact hsum

theorem selector_regret_bound (cs ch ss sh rho : Int)
    (h1 : cs - ss <= rho) (h2 : sh - ch <= rho) (h3 : ss <= sh) :
    cs - ch <= rho + rho := by
  have hA : cs - sh <= cs - ss := Int.sub_le_sub_left h3 cs
  have hB : cs - sh <= rho := Int.le_trans hA h1
  have hsum : (cs - sh) + (sh - ch) <= rho + rho := Int.add_le_add hB h2
  have heq : (cs - sh) + (sh - ch) = cs - ch := by
    have hsh : sh + -sh = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.add_assoc, ← Int.add_assoc (-sh) sh (-ch), Int.add_comm (-sh) sh, hsh, Int.zero_add]
  rw [heq] at hsum
  exact hsum

theorem double_rho_eq (rho : Int) : rho + rho = 2 * rho := by
  rw [Int.two_mul]

theorem strict_margin_forces_recovery (gap two_rho : Int)
    (hgap : two_rho < gap) (hregret : gap <= two_rho) : False :=
  Int.lt_irrefl two_rho (Int.lt_of_lt_of_le hgap hregret)

theorem atlas_pos_diff_bound (d1 d2 : Int) (hd2 : 0 <= d2) :
    d1 - d2 <= d1 := by
  rw [Int.sub_eq_add_neg]
  have hneg : -d2 <= 0 := Int.neg_nonpos_of_nonneg hd2
  have hs : d1 + -d2 <= d1 + 0 := Int.add_le_add_left hneg d1
  rw [Int.add_zero] at hs
  exact hs

theorem atlas_denom_pos (d eps : Int) (hd : 0 <= d) (he : 0 < eps) :
    0 < d + eps :=
  Int.lt_of_lt_of_le he (Int.le_add_of_nonneg_left hd)

theorem atlas_sum_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem gumbel_shift_invariant (a b g : Int) (h : a <= b) :
    a + g <= b + g :=
  Int.add_le_add_right h g

theorem shadow_count_step (s : Nat) : s <= s + 1 :=
  Nat.le_succ s

theorem shadow_count_two_steps (s : Nat) : s <= s + 2 :=
  Nat.le_trans (Nat.le_succ s) (Nat.le_succ (s + 1))

theorem explained_ratio_denom_monotone (s eps d : Int) (hd : 0 <= d) :
    s + eps <= s + d + eps := by
  have h1 : s <= s + d := Int.le_add_of_nonneg_right hd
  exact Int.add_le_add_right h1 eps

theorem mc_pair_diff_zero (r : Int) : r - r = 0 :=
  Int.sub_self r

theorem rho_nonneg (eta eps : Int) (h1 : 0 <= eta) (h2 : 0 <= eps) :
    0 <= eta + eps :=
  Int.add_nonneg h1 h2

theorem margin_gap_positive (cs c2 : Int) (h : c2 < cs) :
    0 < cs - c2 :=
  Int.sub_pos_of_lt h

theorem trajectory_length_add (q1 q2 : Nat) :
    q1 + q2 = q2 + q1 :=
  Nat.add_comm q1 q2

theorem clipped_diff_nonneg (a b : Int) (h : b <= a) :
    0 <= a - b :=
  Int.sub_nonneg_of_le h

theorem predictor_error_symm (s m : Int) :
    (s - m) + (m - s) = 0 := by
  have hm : m + -m = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have hs : s + -s = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc, ← Int.add_assoc (-m) m (-s), Int.add_comm (-m) m, hm, Int.zero_add]
  exact hs

end CausalDedupDistillation
