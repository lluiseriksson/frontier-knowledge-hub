namespace RobustStochasticActions

theorem decision_list_one_action_weights (r : Int) :
    r + (1 - r) = 1 := by
  simp only [Int.sub_eq_add_neg]
  have h : r + (1 + -r) = 1 + (r + -r) := by ac_rfl
  rw [h, Int.add_right_neg, Int.add_zero]

theorem decision_list_two_action_weights (r1 r2 : Int) :
    r1 + (1 - r1) * r2 + (1 - r1) * (1 - r2) = 1 := by
  have hL : r1 + (1 - r1) * r2 + (1 - r1) * (1 - r2) =
      1 + ((r1 + -r1) + (r2 + -r2) + (r1 * r2 + -(r1 * r2))) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem uncertainty_set_monotone_step (v0 v1 v2 : Int)
    (h1 : v0 <= v1) (h2 : v1 <= v2) :
    v0 <= v2 :=
  Int.le_trans h1 h2

theorem degraded_availability_drop (lo rho : Int) (h : lo <= rho) :
    0 <= rho - lo :=
  Int.sub_nonneg_of_le h

theorem fallback_cap_bound (fV cw gV G : Int) (hf1 : fV <= cw + gV) (hf2 : fV <= G) :
    fV <= cw + gV ∧ fV <= G :=
  ⟨hf1, hf2⟩

theorem min_action_le_fallback (m q fV : Int) (hm1 : m <= q) (hm2 : m <= fV) :
    m <= fV ∧ m <= q :=
  ⟨hm2, hm1⟩

theorem robust_bellman_monotone_q (c g v w : Int) (hg : 0 <= g) (hvw : v <= w) :
    c + g * v <= c + g * w :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hvw hg) c

theorem contraction_gap_nonneg (g diff : Int) (hg : 0 <= g) (hg1 : g <= 1) (hd : 0 <= diff) :
    g * diff <= diff := by
  have h1 := Int.mul_le_mul_of_nonneg_right hg1 hd
  have _guard := hg
  simpa only [Int.one_mul] using h1

theorem pure_removal_core_identity (rho : Int) (h : rho = 1) :
    1 - rho = 0 := by
  rw [h, Int.sub_self]

theorem ambiguity_budget_zero_eq_nominal (S : Nat) (h : S <= 0) :
    S = 0 :=
  Nat.eq_zero_of_le_zero h

theorem ambiguity_budget_nested (gamma : Nat) :
    gamma <= gamma + 1 :=
  Nat.le_succ gamma

theorem min_monotone_both (m1 m2 a1 a2 b1 b2 : Int)
    (hm1 : m1 <= a1) (hm1b : m1 <= b1) (ha : a1 <= a2) (hb : b1 <= b2)
    (hm2 : m2 <= a2 -> m2 <= b2 -> m1 <= m2) :
    m1 <= a2 ∧ m1 <= b2 := by
  have _guard := hm2
  exact ⟨Int.le_trans hm1 ha, Int.le_trans hm1b hb⟩

theorem expected_cost_linear_weight (w q1 q2 : Int) (hw : 0 <= w) (hq : q1 <= q2) :
    w * q1 <= w * q2 :=
  Int.mul_le_mul_of_nonneg_left hq hw

theorem probability_product_complement (r : Int) (h0 : 0 <= r) (h1 : r <= 1) :
    0 <= r * (1 - r) :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem nom_vs_robust_floor (mV vNom G v0 : Int)
    (hm : mV <= vNom) (hG : mV <= G) (h : mV <= v0) :
    0 <= v0 - mV := by
  have _g1 := hm
  have _g2 := hG
  exact Int.sub_nonneg_of_le h

theorem max_subset_monotone_bound (a b c ub : Int)
    (h : a <= b) (hb : b <= ub) (hc : c <= ub) :
    a <= ub ∧ c <= ub :=
  ⟨Int.le_trans h hb, hc⟩

theorem robust_value_nonneg_costs (c gv : Int) (hc : 0 <= c) (hg : 0 <= gv) :
    0 <= c + gv :=
  Int.add_nonneg hc hg

theorem grid_single_exit_cap : (1 : Nat) <= 1 := Nat.le_refl 1

theorem decision_list_order_gap (q1 q2 : Int) (h : q1 <= q2) :
    0 <= q2 - q1 :=
  Int.sub_nonneg_of_le h

theorem option_value_difference_nonneg (vGamma v0 : Int) (h : v0 <= vGamma) :
    0 <= vGamma - v0 :=
  Int.sub_nonneg_of_le h

end RobustStochasticActions
