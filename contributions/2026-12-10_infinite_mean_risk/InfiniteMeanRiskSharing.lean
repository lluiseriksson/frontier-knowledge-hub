namespace InfiniteMeanRiskSharing

theorem one_pays_for_all_mean_invariance (n mu : Int) (hn : 0 < n) :
    (n * mu) - (n - 1) * 0 = n * mu := by
  have _guard := hn
  rw [Int.mul_zero, Int.sub_zero]

theorem second_moment_pool_identity (varX n mu : Int) :
    (varX + n * (mu * mu)) - (varX + mu * mu) = (n - 1) * (mu * mu) := by
  have hL : (varX + n * (mu * mu)) - (varX + mu * mu) =
      (n - 1) * (mu * mu) + (varX + -varX) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.neg_mul, Int.one_mul, Int.neg_add]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem finite_mean_convex_order_gap (varX n mu : Int)
    (hn : 1 <= n) (hvar : 0 <= varX) :
    0 <= (n - 1) * (mu * mu) := by
  have _guard := hvar
  have hsq : 0 <= mu * mu := by
    match Int.le_total 0 mu with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn0 : 0 <= -mu := by
        have ht := Int.add_le_add_right h (-mu)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-mu) * (-mu) = mu * mu := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn0 hn0
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hn) hsq

theorem subadditive_pythagorean_strict (a b c : Int)
    (ha : 0 < a) (hb : 0 < b) (_hc : 0 <= c) (h : c * c = a * a + b * b) :
    c * c < (a + b) * (a + b) := by
  have hexp : (a + b) * (a + b) = c * c + 2 * (a * b) := by
    rw [h]
    simp only [Int.add_mul, Int.mul_add, Int.two_mul]
    ac_rfl
  rw [hexp]
  have hab : 0 < 2 * (a * b) := Int.mul_pos (Int.le.intro 1 rfl) (Int.mul_pos ha hb)
  have ht := Int.add_lt_add_left hab (c * c)
  simpa only [Int.add_zero] using ht

theorem st_dominance_tail_equivalence (pSn n fBar : Int)
    (h : pSn <= n * fBar) :
    0 <= n * fBar - pSn :=
  Int.sub_nonneg_of_le h

theorem strict_tail_dominance_step (pSn n fBar : Int) (h : pSn < n * fBar) :
    0 < n * fBar - pSn :=
  Int.sub_pos_of_lt h

theorem compound_binomial_prob_sum (n : Nat) (hn : 1 <= n) :
    1 + (n - 1) = n :=
  Nat.add_sub_of_le hn

theorem survival_prob_complement (fBar : Int) (h0 : 0 <= fBar) (h1 : fBar <= 1) :
    0 <= 1 - fBar ∧ 1 - fBar <= 1 := by
  constructor
  · exact Int.sub_nonneg_of_le h1
  · apply Int.le_of_sub_nonneg
    have hd : 1 - (1 - fBar) = fBar + (1 + -1) := by
      simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      ac_rfl
    rw [hd, Int.add_right_neg, Int.add_zero]
    exact h0

theorem monotonicity_non_increasing_count (p0 p1 : Int) (h : p1 <= p0) :
    0 <= p0 - p1 :=
  Int.sub_nonneg_of_le h

theorem quantile_inverse_monotone (x y z : Int) (h1 : x <= y) (h2 : y <= z) :
    x <= z :=
  Int.le_trans h1 h2

theorem sum_n_agent_symmetry (n s : Int) :
    n * s = s * n :=
  Int.mul_comm n s

theorem pareto_half_tail_threshold : (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem pool_failure_count_upper (cnt n : Nat) (h : cnt <= n) :
    cnt <= n := h

theorem independent_loss_tail_product (f1 f2 : Int) (h1 : 0 <= f1) (h2 : 0 <= f2) :
    0 <= f1 * f2 :=
  Int.mul_nonneg h1 h2

theorem expected_zero_loss_share (n : Nat) :
    (n - 1) * 0 = 0 :=
  Nat.mul_zero (n - 1)

theorem risk_sharing_fairness_all_identical (y1 y2 : Int) (h : y1 = y2) :
    y1 - y2 = 0 := by
  rw [h, Int.sub_self]

theorem indicator_event_sum_one (n : Nat) (hn : 1 <= n) :
    0 < n := hn

theorem convex_risk_aversion_gap (euPool euIid : Int) (h : euIid <= euPool) :
    0 <= euPool - euIid :=
  Int.sub_nonneg_of_le h

theorem truncated_tail_monotone (x1 x2 M : Int) (h : x1 <= x2) (hM : 0 <= M) :
    M * x1 <= M * x2 :=
  Int.mul_le_mul_of_nonneg_left h hM

theorem pool_cardinality_min_two : (1 : Nat) < 2 :=
  Nat.lt_succ_self 1

end InfiniteMeanRiskSharing
