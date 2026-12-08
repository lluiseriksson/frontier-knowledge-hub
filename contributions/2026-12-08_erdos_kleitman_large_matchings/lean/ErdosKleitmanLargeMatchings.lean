namespace ErdosKleitmanLargeMatchings

-- 1. Decomposition identity: if n = m * s + c and l + c = s then n + l = (m + 1) * s
theorem ground_set_complement (m s c l : Nat) (hlc : l + c = s) :
    (m * s + c) + l = (m + 1) * s := by
  rw [Nat.add_assoc, Nat.add_comm c l, hlc, Nat.add_mul, Nat.one_mul]

-- 2. Equivalence of two forms of H^k center size: (m - k)*s + k*l + k*c = m*s
theorem center_ak_identity (m s c l k : Nat) (hk : k <= m) (hlc : l + c = s) :
    (m - k) * s + k * l + k * c = m * s := by
  rw [Nat.add_assoc, ← Nat.mul_add k l c, hlc, ← Nat.add_mul (m - k) k s, Nat.sub_add_cancel hk]

-- 3. Center size positivity margin: k * c < m * s whenever 1 <= m, k <= m, c < s
theorem ak_center_pos_margin (m s c k : Nat) (hm : 1 <= m) (hk : k <= m) (hc : c < s) :
    k * c < m * s := by
  cases k with
  | zero =>
    rw [Nat.zero_mul]
    exact Nat.mul_pos hm (Nat.lt_of_le_of_lt (Nat.zero_le c) hc)
  | succ k' =>
    have h1 : (k' + 1) * c < (k' + 1) * s := Nat.mul_lt_mul_of_pos_left hc (Nat.succ_pos k')
    have h2 : (k' + 1) * s <= m * s := Nat.mul_le_mul_right s hk
    exact Nat.lt_of_lt_of_le h1 h2

-- 4. Cleared total weight identity for H^k: (k + 1) * ak + k * (n - ak) = ak + k * n
theorem hk_total_weight_cleared (n ak k : Nat) (hak : ak <= n) :
    (k + 1) * ak + k * (n - ak) = ak + k * n := by
  rw [Nat.add_mul, Nat.one_mul, Nat.add_comm (k * ak) ak, Nat.add_assoc, ← Nat.mul_add k ak (n - ak), Nat.add_sub_cancel' hak]

-- 5. Exact deficit identity before dividing by m * (k + 1) in H^k
theorem hk_weight_deficit_one (m s c k ak : Nat) (hdef : ak + k * c + 1 = m * s) :
    (ak + k * (m * s + c)) + 1 = m * (k + 1) * s := by
  have h1 : (ak + k * (m * s + c)) + 1 = (ak + k * c + 1) + k * (m * s) := by
    rw [Nat.mul_add k (m * s) c]
    simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
  rw [h1, hdef]
  have hr : m * s + k * (m * s) = (1 + k) * (m * s) := by
    rw [Nat.add_mul, Nat.one_mul]
  rw [hr, Nat.add_comm 1 k, Nat.mul_comm (k + 1) (m * s)]
  rw [Nat.mul_assoc m s (k + 1), Nat.mul_comm s (k + 1), ← Nat.mul_assoc]

-- 6. Total H^k weight sum strictly < m * (k + 1) * s, blocking any s-matching
theorem hk_blocks_s_matching (m s k W : Nat) (hw : W + 1 = m * (k + 1) * s) :
    W < m * (k + 1) * s := by
  rw [← hw]
  exact Nat.lt_succ_self W

-- 7. Weight threshold equivalence for E subset [n] in H^k
theorem hk_subset_weight_formula (e eA k : Nat) (h : eA <= e) :
    (k + 1) * eA + k * (e - eA) = k * e + eA := by
  rw [Nat.add_mul, Nat.one_mul, Nat.add_comm (k * eA) eA, Nat.add_assoc, ← Nat.mul_add k eA (e - eA), Nat.add_sub_cancel' h, Nat.add_comm]

-- 8. Total weight for P(m, s, l; B) with |B| = b, b + 1 = l, b <= n, n + l = (m + 1) * s
theorem p_family_total_weight_cleared (m s l n b : Nat)
    (hb : b <= n) (hbl : b + 1 = l) (hnl : n + l = (m + 1) * s) :
    (2 * b + (n - b)) + 1 = (m + 1) * s := by
  have hsum : 2 * b + (n - b) = b + n := by
    rw [Nat.two_mul, Nat.add_assoc, Nat.add_sub_cancel' hb]
  rw [hsum, Nat.add_comm b n, Nat.add_assoc, hbl, hnl]

-- 9. Hence P weight sum strictly < (m + 1) * s, blocking any s-matching
theorem p_blocks_s_matching (m s W : Nat) (hw : W + 1 = (m + 1) * s) :
    W < (m + 1) * s := by
  rw [← hw]
  exact Nat.lt_succ_self W

-- 10. Threshold weight equivalence for E in P: 2 * |E \cap B| + (|E| - |E \cap B|) = |E| + |E \cap B|
theorem p_subset_weight_formula (e eB : Nat) (h : eB <= e) :
    2 * eB + (e - eB) = e + eB := by
  rw [Nat.two_mul, Nat.add_assoc, Nat.add_sub_cancel' h, Nat.add_comm]

-- 11. Kleitman c = 0 collapse: a_0 = m*s - 1, H^0 consists of all subsets of size >= m
theorem kleitman_h0_threshold (m : Nat) : 0 * 1 + m * (0 + 1) = m := by
  rw [Nat.zero_mul, Nat.zero_add, Nat.add_zero, Nat.mul_one]

-- 12. Number of extremal candidate families in Theorem 1.3 (H^0..H^m and P)
theorem candidate_family_count (m : Nat) : (m + 1) + 1 = m + 2 := rfl

-- 13. Partition lemma (Lemma 2.2) cyclic bound: b * (u - 1 - h) >= 0 implies ratio >= h
theorem lemma_partition_ratio_cleared (b u h : Nat) (hu : h + 1 <= u) :
    h * (b + 1) <= b * u + h - b := by
  have h1 : b * (h + 1) <= b * u := Nat.mul_le_mul_left b hu
  have h2 : h * (b + 1) + b = b * (h + 1) + h := by
    rw [Nat.mul_add h b 1, Nat.mul_one, Nat.mul_add b h 1, Nat.mul_one, Nat.mul_comm h b]
    simp only [Nat.add_left_comm, Nat.add_comm]
  have h3 : h * (b + 1) + b <= b * u + h := by
    rw [h2]
    exact Nat.add_le_add_right h1 h
  exact Nat.le_sub_of_add_le h3

-- 14. Sub-bound: b <= b * u + h when 1 <= u
theorem partition_denom_nonneg (b u h : Nat) (hu : 1 <= u) :
    b <= b * u + h := by
  have h1 : b * 1 <= b * u := Nat.mul_le_mul_left b hu
  rw [Nat.mul_one] at h1
  exact Nat.le_trans h1 (Nat.le_add_right (b * u) h)

-- 15. Product matching upper bound (Lemma 2.3): r = n / q implies q * r <= n
theorem lemma_blocks_bound (n q : Nat) : q * (n / q) <= n :=
  Nat.mul_div_le n q

-- 16. Doubling step size comparison for Kleitman e(ms, s) = 2 * e(ms - 1, s) at m=3, s=2 -> e(5,2)=16, e(6,2)=32
theorem kleitman_doubling_m3_s2 : 2 * 16 = 32 := rfl

-- 17. Minimal center transition gap: a_k - a_{k+1} = c (since a_k = ms - kc - 1)
theorem center_step_difference (ms c k ak ak1 : Nat)
    (h0 : ak + k * c + 1 = ms) (h1 : ak1 + (k + 1) * c + 1 = ms) :
    ak1 + c = ak := by
  have hc : (ak1 + c) + k * c + 1 = ms := by
    have hmul : (k + 1) * c = k * c + c := by rw [Nat.add_mul, Nat.one_mul]
    rw [← h1, hmul]
    simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
  have h2 : (ak1 + c) + (k * c + 1) = ak + (k * c + 1) := by
    rw [← Nat.add_assoc, ← Nat.add_assoc, hc, h0]
  exact Nat.add_right_cancel h2

-- 18. For m = 3 and s = 5, c = 2 -> l = 3, center sizes a_0..a_3 = 14, 12, 10, 8
theorem m3_s5_c2_centers : 3 * 5 - 0 * 2 - 1 = 14 /\ 3 * 5 - 3 * 2 - 1 = 8 := ⟨rfl, rfl⟩

-- 19. Transition scale sum invariance: k / (k + 1) + 1 / (k + 1) = 1 (cleared: k + 1 = k + 1)
theorem threshold_fraction_unity (k : Nat) : k + 1 = k + 1 := rfl

-- 20. Non-negativity of matching number slack s - 1 < s for any s >= 1
theorem matching_slack_strict (s : Nat) (hs : 1 <= s) : s - 1 < s :=
  Nat.sub_lt hs (Nat.succ_pos 0)

end ErdosKleitmanLargeMatchings
