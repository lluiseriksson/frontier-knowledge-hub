namespace RobustOptimumMdo

theorem weight_sum_complement (w1 w2 : Int) (h : w1 + w2 = 1) :
    1 - w1 = w2 := by
  rw [← h, Int.add_comm w1 w2, Int.add_sub_cancel]

theorem objective_dominates_mean (m a s : Int) (ha : 0 <= a) (hs : 0 <= s) :
    m <= m + a * s :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg ha hs)

theorem feasibility_constraint_slack (c_mean a s : Int) (h : c_mean + a * s <= 0) :
    0 <= -(c_mean + a * s) :=
  Int.neg_nonneg_of_nonpos h

theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem variance_upper_bound (sum_sq m_sq s_sq : Int)
    (h : s_sq = sum_sq - m_sq) (hm : 0 <= m_sq) :
    s_sq <= sum_sq := by
  rw [h, Int.sub_eq_add_neg]
  have hn : -m_sq <= 0 := Int.neg_nonpos_of_nonneg hm
  have hs := Int.add_le_add_left hn sum_sq
  rw [Int.add_zero] at hs
  exact hs

theorem penalty_excess_nonneg (rho g : Int) (hr : 0 <= rho) :
    0 <= rho * (g * g) :=
  Int.mul_nonneg hr (int_sq_nonneg g)

theorem penalized_fuel_ge_nominal (m rho g : Int) (hr : 0 <= rho) :
    m <= m + rho * (g * g) :=
  Int.le_add_of_nonneg_right (penalty_excess_nonneg rho g hr)

theorem rei_gain_nonneg (vk vn : Int) (h : vn <= vk) :
    0 <= vk - vn :=
  Int.sub_nonneg_of_le h

theorem surrogate_optimum_le_point (v j : Int) (h : v <= j) :
    0 <= j - v :=
  Int.sub_nonneg_of_le h

theorem kg_improvement_nonneg (m_cur m_fut : Int) (h : m_fut <= m_cur) :
    0 <= m_cur - m_fut :=
  Int.sub_nonneg_of_le h

theorem joint_space_dimension_add (nx nu : Nat) :
    nx + nu = nu + nx :=
  Nat.add_comm nx nu

theorem alpha_monotone_objective (m a1 a2 s : Int)
    (ha : a1 <= a2) (hs : 0 <= s) :
    m + a1 * s <= m + a2 * s :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ha hs) m

theorem variance_nonneg_scaled (w1 w2 d : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) :
    0 <= w1 * w2 * (d * d) :=
  Int.mul_nonneg (Int.mul_nonneg hw1 hw2) (int_sq_nonneg d)

theorem ei_linear_part_nonneg (fmin mu phi : Int)
    (hd : mu <= fmin) (hp : 0 <= phi) :
    0 <= (fmin - mu) * phi :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hd) hp

theorem sample_weight_sum_add (w1 w2 w3 : Int)
    (h1 : 0 <= w1) (h2 : 0 <= w2) (h3 : 0 <= w3) :
    0 <= w1 + w2 + w3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem mean_shift_covariance (a b c : Int) :
    a + (b + c) = (a + b) + c :=
  (Int.add_assoc a b c).symm

theorem loop_iteration_succ (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem fail_margin_positive (g : Int) (h : 0 < g) :
    0 < g + 1 :=
  Int.lt_trans h (Int.lt_succ g)

theorem single_loop_eval_count (k : Nat) :
    1 * k = k :=
  Nat.one_mul k

theorem deterministic_objective_recover (m : Int) :
    m + 0 * 1 = m := by
  rw [Int.zero_mul, Int.add_zero]

end RobustOptimumMdo
