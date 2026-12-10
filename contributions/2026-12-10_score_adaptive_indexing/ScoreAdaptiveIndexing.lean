namespace ScoreAdaptiveIndexing

theorem sse_parallel_two_point (k1 k2 : Int) :
    (2 * k1 - (k1 + k2)) * (2 * k1 - (k1 + k2)) +
    (2 * k2 - (k1 + k2)) * (2 * k2 - (k1 + k2)) =
      2 * (k1 - k2) * (k1 - k2) := by
  have h1 : 2 * k1 - (k1 + k2) = k1 - k2 := by
    rw [Int.two_mul, Int.sub_eq_add_neg, Int.neg_add]
    have e : k1 + k1 + (-k1 + -k2) = (k1 + -k2) + (k1 + -k1) := by ac_rfl
    rw [e, Int.add_right_neg, Int.add_zero, Int.sub_eq_add_neg]
  have h2 : 2 * k2 - (k1 + k2) = -(k1 - k2) := by
    rw [Int.two_mul, Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have e : k2 + k2 + (-k1 + -k2) = (-k1 + k2) + (k2 + -k2) := by ac_rfl
    rw [e, Int.add_right_neg, Int.add_zero, Int.add_comm]
  rw [h1, h2, Int.neg_mul, Int.mul_neg, Int.neg_neg, ← Int.two_mul]
  ac_rfl

theorem sse_parallel_norm_identity (k1 k2 : Int) :
    2 * (2 * (k1 * k1 + k2 * k2) - (k1 + k2) * (k1 + k2)) =
      2 * (k1 - k2) * (k1 - k2) := by
  have hL : 2 * (k1 * k1 + k2 * k2) - (k1 + k2) * (k1 + k2) =
      (k1 - k2) * (k1 - k2) := by
    have a1 : (k1 + k2) * (k1 + k2) = k1 * k1 + k2 * k2 + 2 * k1 * k2 := by
      simp only [Int.add_mul, Int.mul_add]
      have e : k1 * k2 = k2 * k1 := Int.mul_comm k1 k2
      rw [← e]
      have e0 : k1 * k1 + k1 * k2 + (k1 * k2 + k2 * k2) =
          k1 * k1 + k2 * k2 + (k1 * k2 + k1 * k2) := by ac_rfl
      rw [e0, ← Int.two_mul]
      ac_rfl
    have a2 : (k1 - k2) * (k1 - k2) = k1 * k1 + k2 * k2 + -(2 * k1 * k2) := by
      simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
      simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      have e : k2 * k1 = k1 * k2 := Int.mul_comm k2 k1
      have e2 : -(k1 * k2) + -(k1 * k2) = -(2 * k1 * k2) := by
        rw [← Int.neg_add, ← Int.two_mul]
        ac_rfl
      rw [e]
      have e3 : (k1 * k1 + -(k1 * k2)) + (-(k1 * k2) + k2 * k2) =
          k1 * k1 + k2 * k2 + (-(k1 * k2) + -(k1 * k2)) := by ac_rfl
      rw [e3, e2]
    rw [a1, a2, Int.two_mul, Int.sub_eq_add_neg, Int.neg_add, Int.neg_add]
    have e4 : (k1 * k1 + k2 * k2) + (k1 * k1 + k2 * k2) + (-(k1 * k1) + -(k2 * k2) + -(2 * k1 * k2)) =
        (k1 * k1 + k2 * k2 + -(2 * k1 * k2)) + (k1 * k1 + -(k1 * k1)) + (k2 * k2 + -(k2 * k2)) := by ac_rfl
    rw [e4]
    simp only [Int.add_right_neg, Int.add_zero]
  rw [hL]
  ac_rfl

theorem ward_cost_nonneg (na nb diffSq : Int)
    (ha : 0 <= na) (hb : 0 <= nb) (hd : 0 <= diffSq) :
    0 <= na * nb * diffSq :=
  Int.mul_nonneg (Int.mul_nonneg ha hb) hd

theorem ward_merge_monotone (ekA ekB delta : Int)
    (hd : 0 <= delta) :
    ekA + ekB <= ekA + ekB + delta := by
  have ht := Int.add_le_add_left hd (ekA + ekB)
  rw [Int.add_zero] at ht
  exact ht

theorem ward_split_gain_positive (ekParent ekChildren delta : Int)
    (h : ekParent = ekChildren + delta) :
    ekParent - ekChildren = delta := by
  rw [h, Int.add_comm, Int.add_sub_cancel]

theorem split_rule_equiv (ekA ekB ekParent lam : Int)
    (h1 : (ekA + lam) + (ekB + lam) < ekParent + lam) :
    ekA + ekB + lam < ekParent := by
  have ht := Int.add_lt_add_right h1 (-lam)
  have eL : ((ekA + lam) + (ekB + lam)) + -lam = (ekA + ekB + lam) + (lam + -lam) := by ac_rfl
  have eR : (ekParent + lam) + -lam = ekParent + (lam + -lam) := by ac_rfl
  rw [eL, eR, Int.add_right_neg, Int.add_zero, Int.add_zero] at ht
  exact ht

theorem keep_vs_split_min_le_left (m a b : Int)
    (hm : (m = a ∧ a <= b) ∨ (m = b ∧ b <= a)) :
    m <= a := by
  match hm with
  | Or.inl h => rw [h.1]; exact Int.le_refl a
  | Or.inr h => rw [h.1]; exact h.2

theorem keep_vs_split_min_le_right (m a b : Int)
    (hm : (m = a ∧ a <= b) ∨ (m = b ∧ b <= a)) :
    m <= b := by
  match hm with
  | Or.inl h => rw [h.1]; exact h.2
  | Or.inr h => rw [h.1]; exact Int.le_refl b

theorem lagrangian_budget_sandwich (lVal eStar uVal : Int)
    (h1 : lVal <= eStar) (h2 : eStar <= uVal) :
    lVal <= uVal :=
  Int.le_trans h1 h2

theorem lagrangian_duality_gap_nonneg (lVal uVal : Int)
    (h : lVal <= uVal) :
    0 <= uVal - lVal :=
  Int.sub_nonneg_of_le h

theorem relu_lip_nonneg_case (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    (x - y) * (x - y) <= (x - y) * (x - y) := by
  have _gx := hx
  have _gy := hy
  exact Int.le_refl _

theorem relu_lip_mixed_case (x y : Int) (hx : 0 <= x) (hy : y <= 0) :
    0 <= x - y ∧ x <= x - y := by
  have hny : 0 <= -y := by
    have ht := Int.add_le_add_right hy (-y)
    rw [Int.zero_add, Int.add_right_neg] at ht
    exact ht
  have p1 : 0 <= x - y := by
    rw [Int.sub_eq_add_neg]
    exact Int.add_nonneg hx hny
  have p2 : x <= x - y := by
    rw [Int.sub_eq_add_neg]
    have ht := Int.add_le_add_left hny x
    rw [Int.add_zero] at ht
    exact ht
  exact ⟨p1, p2⟩

theorem global_sse_sum_nonneg (e1 e2 e3 : Int)
    (h1 : 0 <= e1) (h2 : 0 <= e2) (h3 : 0 <= e3) :
    0 <= e1 + e2 + e3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem score_bound_scaled_nonneg (aSq ek : Int)
    (ha : 0 <= aSq) (he : 0 <= ek) :
    0 <= aSq * ek :=
  Int.mul_nonneg ha he

theorem partition_token_conservation (na nb n : Int) (h : na + nb = n) :
    na + nb - n = 0 := by
  rw [h, Int.sub_self]

theorem mean_pool_sum_identity (m1 k1 k2 : Int) (h : 2 * m1 = k1 + k2) :
    m1 + m1 = k1 + k2 := by
  rw [← Int.two_mul]
  exact h

theorem sparse_attention_block_count_bound (b m0 : Int) (h : b <= m0) :
    0 <= m0 - b :=
  Int.sub_nonneg_of_le h

theorem dp_child_sum_comm (fl fr : Int) :
    fl + fr = fr + fl :=
  Int.add_comm fl fr

theorem lambda_monotone_keep (ek lam1 lam2 : Int) (h : lam1 <= lam2) :
    ek + lam1 <= ek + lam2 :=
  Int.add_le_add_left h ek

theorem adaptive_resolution_unit_block_sse : (0 : Int) * 0 = 0 := rfl

end ScoreAdaptiveIndexing
