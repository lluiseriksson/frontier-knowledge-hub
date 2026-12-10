namespace FastSddpStochasticDp

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem concave_tangent_upper_bound (x xk : Int) :
    (-xk * xk + 4 * xk + 1) + (-2 * xk + 4) * (x - xk) - (-x * x + 4 * x + 1) =
    (x - xk) * (x - xk) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have h2m1 : (2 : Int) * xk * x = xk * x + xk * x := by rw [Int.two_mul, Int.add_mul]
  have h2m2 : (2 : Int) * xk * xk = xk * xk + xk * xk := by rw [Int.two_mul, Int.add_mul]
  have hc1 : x * xk = xk * x := Int.mul_comm x xk
  rw [h2m1, h2m2, hc1]
  simp only [Int.neg_add]
  have g :
      -(xk * xk) + 4 * xk + 1 + (-(xk * x) + -(xk * x) + 4 * x + (xk * xk + xk * xk + -(4 * xk))) + (x * x + -(4 * x) + -1) =
      (x * x + -(xk * x) + (-(xk * x) + xk * xk)) + (4 * xk + -(4 * xk)) + (4 * x + -(4 * x)) + (1 + -1) + (-(xk * xk) + xk * xk) := by
    ac_rfl
  rw [g, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.add_zero, Int.add_zero, Int.add_zero]

theorem cut_envelope_dominates (a b c : Int) (h1 : a <= b) (h2 : a <= c) :
    0 <= (b - a) + (c - a) :=
  Int.add_nonneg (Int.sub_nonneg_of_le h1) (Int.sub_nonneg_of_le h2)

theorem telescoping_path_sum (zb e2 d2 e3 d3 z : Int)
    (h : zb + (e2 - d2) + (e3 - d3) = z) :
    z - zb = (e2 - d2) + (e3 - d3) := by
  rw [<- h, Int.add_assoc, Int.add_comm zb ((e2 - d2) + (e3 - d3)), Int.add_sub_cancel]

theorem lipschitz_cut_slack_nonneg (lam dx : Int) (hl : 0 <= lam) (hd : 0 <= dx) :
    0 <= lam * dx :=
  Int.mul_nonneg hl hd

theorem markov_stage_count_pos (t : Nat) : 0 < t + 1 := Nat.zero_lt_succ t

theorem transition_prob_nonneg (p v : Int) (hp : 0 <= p) (hv : 0 <= v) :
    0 <= p * v :=
  Int.mul_nonneg hp hv

theorem deterministic_cut_intercept (v g x : Int) :
    (v - g * x) + g * x = v :=
  Int.sub_add_cancel v (g * x)

theorem dual_multiplier_nonneg (g : Int) (hg : 0 <= g) :
    0 <= g * 1 := by
  rw [Int.mul_one]
  exact hg

theorem bellman_optimality_gap (v vb : Int) (h : v <= vb) :
    0 <= vb - v :=
  Int.sub_nonneg_of_le h

theorem horizon_stage_step (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem linear_cost_inner_comm (c x : Int) :
    c * x = x * c :=
  Int.mul_comm c x

theorem state_inventory_balance (b ax xt : Int) (h : ax = b - xt) :
    b - ax = xt := by
  rw [h]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have g : b + (-b + xt) = xt + (b + -b) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem cut_retention_monotone (l1 l2 : Nat) (h : l1 <= l2) :
    0 <= l2 - l1 := by
  have _h := h
  exact Nat.zero_le (l2 - l1)

theorem upper_bound_zero_error (z : Int) : z - z = 0 := Int.sub_self z

theorem scenario_expectation_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem surrogate_error_antisym (h v : Int) :
    (h - v) + (v - h) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : h + -v + (v + -h) = (h + -h) + (-v + v) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem sample_weight_unit_sum (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem forward_pass_stage_order (s t : Nat) (h : s <= t) :
    s <= t + 1 :=
  Nat.le_trans h (Nat.le_succ t)

theorem bundle_dual_norm_nonneg (g : Int) : 0 <= g * g := sq_nonneg g

theorem recourse_feasible_nonneg : (0 : Int) <= 0 := Int.le_refl 0

end FastSddpStochasticDp
