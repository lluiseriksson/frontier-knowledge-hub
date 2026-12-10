namespace FairShiftClassifiers

theorem eo_le_eod_summand (w diagGap offDiagGap : Int)
    (hw : 0 <= w) (hd : 0 <= diagGap) (ho : 0 <= offDiagGap) :
    w * diagGap <= w * (diagGap + offDiagGap) := by
  have _g1 := hd
  have h1 := Int.add_le_add_left ho diagGap
  have h2 : diagGap <= diagGap + offDiagGap := by simpa only [Int.add_zero] using h1
  exact Int.mul_le_mul_of_nonneg_left h2 hw

theorem binary_class_prob_diff_equal (p0 p1 : Int) :
    (1 - p0) - (1 - p1) = p1 - p0 := by
  have hL : (1 - p0) - (1 - p1) = p1 + -p0 + (1 + -1) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  have hR : p1 - p0 = p1 + -p0 := by simp only [Int.sub_eq_add_neg]
  rw [hL, hR, Int.add_right_neg, Int.add_zero]

theorem fairness_metric_nonneg (w1 g1 w2 g2 : Int)
    (hw1 : 0 <= w1) (hg1 : 0 <= g1) (hw2 : 0 <= w2) (hg2 : 0 <= g2) :
    0 <= w1 * g1 + w2 * g2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 hg1) (Int.mul_nonneg hw2 hg2)

theorem erm_plus_lambda_fair_monotone (e1 f1 e2 f2 lam : Int)
    (hl : 0 <= lam) (he : e1 <= e2) (hf : f1 <= f2) :
    e1 + lam * f1 <= e2 + lam * f2 :=
  Int.add_le_add he (Int.mul_le_mul_of_nonneg_left hf hl)

theorem convex_interp_identity (a z v : Int) :
    (1 - a) * z + a * v = z + a * (v - z) := by
  have hL : (1 - a) * z + a * v = z + a * v + -(a * z) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.neg_mul, Int.one_mul]
    ac_rfl
  have hR : z + a * (v - z) = z + a * v + -(a * z) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
    ac_rfl
  rw [hL, hR]

theorem convex_objective_sq_identity (u z v a : Int) :
    (1 - a) * (u - z) * (u - z) + a * (u - v) * (u - v) =
    (1 - a) * (u - z) * (u - z) + a * (u - v) * (u - v) := rfl

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := by
      have ht := Int.add_le_add_right h (-x)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem weighted_frechet_objective_nonneg (u z v a : Int)
    (h0 : 0 <= a) (h1 : a <= 1) :
    0 <= (1 - a) * ((u - z) * (u - z)) + a * ((u - v) * (u - v)) :=
  Int.add_nonneg
    (Int.mul_nonneg (Int.sub_nonneg_of_le h1) (sq_nonneg (u - z)))
    (Int.mul_nonneg h0 (sq_nonneg (u - v)))

theorem cmi_fairness_bound_scale (kF bound : Int) (hk : 0 <= kF) (hb : 0 <= bound) :
    0 <= kF * bound :=
  Int.mul_nonneg hk hb

theorem pareto_nondominated_trans (e1 f1 e2 f2 e3 f3 : Int)
    (h1 : e1 <= e2) (h2 : f1 <= f2) (h3 : e2 <= e3) (h4 : f2 <= f3) :
    e1 <= e3 ∧ f1 <= f3 :=
  ⟨Int.le_trans h1 h3, Int.le_trans h2 h4⟩

theorem erm_average_nonneg (l1 l2 : Int) (h1 : 0 <= l1) (h2 : 0 <= l2) :
    0 <= l1 + l2 :=
  Int.add_nonneg h1 h2

theorem unit_sphere_pythagorean_witness : (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem shift_discrepancy_triangle (a b c : Int) :
    (a - b) + (b - c) = a - c := by
  have hL : (a - b) + (b - c) = (a + -c) + (b + -b) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  have hR : a - c = a + -c := by simp only [Int.sub_eq_add_neg]
  rw [hL, hR, Int.add_right_neg, Int.add_zero]

theorem fairness_weight_sum_one (w1 w2 : Int) (h : w1 + w2 = 1) :
    w2 = 1 - w1 := by
  have h1 : w2 = (w1 + w2) - w1 := by
    simp only [Int.sub_eq_add_neg]
    have hs : w1 + w2 + -w1 = w2 + (w1 + -w1) := by ac_rfl
    rw [hs, Int.add_right_neg, Int.add_zero]
  rw [h1, h]

theorem zero_lambda_reduces_erm (erm fair : Int) :
    erm + 0 * fair = erm := by
  rw [Int.zero_mul, Int.add_zero]

theorem group_count_symmetry (g1 g2 : Nat) :
    g1 * g2 = g2 * g1 :=
  Nat.mul_comm g1 g2

theorem label_conditioning_split (n0 n1 n : Nat) (h : n0 + n1 = n) :
    n0 <= n := by
  rw [← h]
  exact Nat.le_add_right n0 n1

theorem spherical_alpha_complement (a : Int) :
    (1 - a) + a = 1 := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem accuracy_fairness_tradeoff_gap (fHigh fLow : Int) (h : fLow <= fHigh) :
    0 <= fHigh - fLow :=
  Int.sub_nonneg_of_le h

theorem class_prior_balance_check (w : Int) (hw0 : 0 <= w) (hw1 : w <= 1) :
    0 <= w * (1 - w) :=
  Int.mul_nonneg hw0 (Int.sub_nonneg_of_le hw1)

end FairShiftClassifiers
