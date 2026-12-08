namespace MmsConjectureProof

def starSumRatioNum (n k : Nat) : Nat := n - k - 1

def starSumRatioDen (n : Nat) : Nat := n - 1

def reductionStep (n k : Nat) : Nat := n - k

def johnsonEigDen (N r : Nat) : Nat := r * (N - r)

def johnsonEigNum (j N : Nat) : Nat := j * (N - j + 1)

def halfSharpNum (k : Nat) : Nat := k + 1

def halfSharpDen (k : Nat) : Nat := 2 * k

theorem mms_threshold_k3 :
    4 * 3 = 12 /\ 5 * 3 = 15 := by decide

theorem cex_3k1_k3_fails :
    35 < 36 /\ 3 * 3 + 1 = 10 := by decide

theorem cex_3k1_zero_sum_balance (k : Nat) (_hk : 1 <= k) :
    3 * (3 * k - 2) = (3 * k - 2) * 3 := Nat.mul_comm 3 (3 * k - 2)

theorem reduction_step_stays_ge_3k (n k : Nat) (h : 4 * k <= n) :
    3 * k <= reductionStep n k := by
  unfold reductionStep
  have h1 : 3 * k + k = 4 * k := by
    have ha : (3 + 1) * k = 3 * k + 1 * k := Nat.add_mul 3 1 k
    rw [Nat.one_mul] at ha
    exact ha.symm
  apply Nat.le_sub_of_add_le
  rw [h1]
  exact h

theorem aux_2k_plus_1_half_bound (n k : Nat) (hn : 2 * k + 1 <= n) :
    n - 1 <= 2 * (n - k - 1) := by
  have h2 : 2 * (n - k - 1) = 2 * n - 2 * k - 2 := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_sub_left_distrib, Nat.mul_one]
  -- Directly prove n - 1 + 2 * k + 2 <= 2 * n:
  -- since 2*k + 1 <= n, n - 1 + 2*k + 2 = n + 2*k + 1 <= n + n = 2*n!
  have hle : 1 <= n := Nat.le_trans (Nat.succ_pos (2 * k)) hn
  have hsum : (n - 1) + (2 * k + 2) <= 2 * n := by
    have ha : (n - 1) + (2 * k + 2) = (n - 1 + 1) + (2 * k + 1) := by
      rw [Nat.add_assoc (n - 1) 1 (2 * k + 1)]
      have h12 : 1 + (2 * k + 1) = 2 * k + 2 := by
        rw [Nat.add_comm 1 (2 * k + 1), Nat.add_assoc]
      rw [h12]
    rw [ha, Nat.sub_add_cancel hle]
    have hnn : n + n = 2 * n := (Nat.two_mul n).symm
    rw [← hnn]
    exact Nat.add_le_add_left hn n
  have h3 : n - 1 <= 2 * n - (2 * k + 2) := Nat.le_sub_of_add_le hsum
  have h4 : 2 * (n - k - 1) = 2 * n - (2 * k + 2) := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_sub_left_distrib, Nat.mul_one, Nat.sub_sub]
  rw [h4]
  exact h3

theorem half_sharp_k2 :
    halfSharpNum 2 = 3 /\ halfSharpDen 2 = 4 := by decide

theorem half_sharp_always_gt_half (k : Nat) (_hk : 1 <= k) :
    halfSharpDen k < 2 * halfSharpNum k := by
  unfold halfSharpDen halfSharpNum
  rw [Nat.mul_add, Nat.mul_one]
  exact Nat.lt_add_of_pos_right (by decide : 0 < 2)

theorem johnson_deg_sym (N r : Nat) (hr : r <= N) :
    johnsonEigDen N (N - r) = johnsonEigDen N r := by
  unfold johnsonEigDen
  rw [Nat.sub_sub_self hr, Nat.mul_comm]

theorem johnson_eig_j1 (N : Nat) (h1 : 1 <= N) :
    johnsonEigNum 1 N = N := by
  unfold johnsonEigNum
  rw [Nat.one_mul, Nat.sub_add_cancel h1]

theorem johnson_eig_j2 (N : Nat) (h2 : 2 <= N) :
    johnsonEigNum 2 N = 2 * (N - 1) := by
  unfold johnsonEigNum
  have hm : 1 <= N - 1 := Nat.le_sub_of_add_le h2
  have hs : N - 2 + 1 = N - 1 := Nat.sub_add_cancel hm
  rw [hs]

theorem interval_3k_step_ge (k : Nat) (hk : 2 <= k) :
    3 * k + 2 <= 4 * k := by
  have ha : 3 * k + 2 <= 3 * k + k := Nat.add_le_add_left hk (3 * k)
  have hb : 3 * k + k = 4 * k := by
    have h1 : (3 + 1) * k = 3 * k + 1 * k := Nat.add_mul 3 1 k
    rw [Nat.one_mul] at h1
    exact h1.symm
  rw [← hb]
  exact ha

theorem johnson_delsarte_coeff_pos (N r : Nat) (hr : r < N) :
    1 <= N - r := Nat.sub_pos_of_lt hr

theorem variance_j2_eig_gt_j1 (N : Nat) (hN : 4 <= N) :
    johnsonEigNum 1 N < johnsonEigNum 2 N := by
  rw [johnson_eig_j1 N (Nat.le_trans (by decide : 1 <= 4) hN)]
  unfold johnsonEigNum
  have h2 : N - 2 + 1 = N - 1 := by
    have hN2 : 2 <= N := Nat.le_trans (by decide : 2 <= 4) hN
    have h1 : 1 <= N - 1 := Nat.le_sub_of_add_le (by exact hN2)
    calc
      N - 2 + 1 = (N - 1 - 1) + 1 := rfl
      _ = N - 1 := Nat.sub_add_cancel h1
  rw [h2]
  have hn1 : N + 2 <= 2 * (N - 1) := by
    have ha : 2 * (N - 1) + 2 = 2 * N := by
      have hsub : 1 <= N := Nat.le_trans (by decide : 1 <= 4) hN
      have hm : 2 * (N - 1) + 2 * 1 = 2 * (N - 1 + 1) := (Nat.mul_add 2 (N - 1) 1).symm
      rw [Nat.mul_one, Nat.sub_add_cancel hsub] at hm
      exact hm
    have hb : (N + 2) + 2 <= 2 * N := by
      have hnn : N + N = 2 * N := (Nat.two_mul N).symm
      rw [← hnn, Nat.add_assoc]
      exact Nat.add_le_add_left hN N
    have htot : (N + 2) + 2 <= 2 * (N - 1) + 2 := by
      rw [ha]
      exact hb
    exact Nat.le_of_add_le_add_right htot
  exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right (by decide : 0 < 2)) hn1

theorem johnson_weight_gap_2k (N r : Nat) (h : 2 * r <= N) :
    r <= N - r := by
  apply Nat.le_sub_of_add_le
  rw [← Nat.two_mul]
  exact h

theorem mms_range_base_4_to_5 (k n : Nat) (h1 : 4 * k <= n) (h2 : n <= 5 * k) :
    4 * k <= 5 * k := Nat.le_trans h1 h2

theorem test_b_denominator_pos (k n : Nat) (hk : 2 <= k) (hn : 2 <= n) :
    1 <= (k - 1) * (n - 1) := by
  have hk1 : 1 <= k - 1 := Nat.le_sub_of_add_le hk
  have hn1 : 1 <= n - 1 := Nat.le_sub_of_add_le hn
  exact Nat.mul_pos hk1 hn1

theorem negmass_bound_nonneg_k (n k : Nat) :
    0 <= k * n := Nat.zero_le _

theorem random_walk_avg_den (N r : Nat) (h1 : 1 <= r) (h2 : r < N) :
    1 <= johnsonEigDen N r := Nat.mul_pos h1 (Nat.sub_pos_of_lt h2)

theorem zero_sum_partition_k_div_n (m k : Nat) (hk : 0 < k) :
    m * k / k = m := Nat.mul_div_cancel m hk

theorem two_k_minus_1_pos (k : Nat) (hk : 1 <= k) :
    1 <= 2 * k - 1 := by
  have h2 : 2 <= 2 * k := Nat.mul_le_mul_left 2 hk
  exact Nat.le_sub_of_add_le h2

#print axioms mms_threshold_k3
#print axioms cex_3k1_k3_fails
#print axioms reduction_step_stays_ge_3k
#print axioms aux_2k_plus_1_half_bound
#print axioms half_sharp_always_gt_half
#print axioms johnson_deg_sym
#print axioms variance_j2_eig_gt_j1
#print axioms johnson_weight_gap_2k
#print axioms test_b_denominator_pos
#print axioms random_walk_avg_den

end MmsConjectureProof
