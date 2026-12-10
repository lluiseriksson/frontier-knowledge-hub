namespace CappoPolicyContraction

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem mgda_norm_nonneg (g1 g2 : Int) :
    0 <= g1 * g1 + g2 * g2 :=
  Int.add_nonneg (sq_nonneg g1) (sq_nonneg g2)

theorem common_descent_opposite_sign (n : Int) (hn : 0 <= n) :
    -n <= 0 :=
  Int.neg_nonpos_of_nonneg hn

theorem simplex_three_weights_sum (l1 l2 l3 : Int) (h : l1 + l2 + l3 = 1) :
    1 - (l1 + l2) = l3 := by
  rw [<- h, Int.add_comm (l1 + l2) l3, Int.add_sub_cancel]

theorem ppo_clip_interval_width (eps : Int) (he : 0 <= eps) :
    1 - eps <= 1 + eps := by
  have h1 : 1 - eps <= 1 := Int.sub_le_self 1 he
  have h2 : 1 <= 1 + eps := Int.le_add_of_nonneg_right he
  exact Int.le_trans h1 h2

theorem entropy_ema_weight_sum (a : Int) :
    (1 - a) + a = 1 :=
  Int.sub_add_cancel 1 a

theorem dual_beta_clamp_ordered (bmin bmax : Int) (h : bmin <= bmax) :
    0 <= bmax - bmin :=
  Int.sub_nonneg_of_le h

theorem kl_constraint_slack (kl eps : Int) (h : kl <= eps) :
    0 <= eps - kl :=
  Int.sub_nonneg_of_le h

theorem entropy_floor_slack (h_cur eps : Int) (h : eps <= h_cur) :
    0 <= h_cur - eps :=
  Int.sub_nonneg_of_le h

theorem gradient_norm_zero_pareto (n : Int) (hn : n = 0) :
    n * n = 0 := by
  rw [hn, Int.zero_mul]

theorem orthogonal_grad_dot_zero : (2 : Int) * (-1) + 1 * 2 = 0 := rfl

theorem clip_advantage_pos_bound (r c a : Int) (h : r <= c) (ha : 0 <= a) :
    r * a <= c * a :=
  Int.mul_le_mul_of_nonneg_right h ha

theorem clip_advantage_neg_bound (r c a : Int) (h : c <= r) (ha : a <= 0) :
    r * a <= c * a := by
  have hna : 0 <= -a := Int.neg_nonneg_of_nonpos ha
  have hm := Int.mul_le_mul_of_nonneg_right h hna
  rw [Int.mul_neg, Int.mul_neg] at hm
  exact Int.neg_le_neg_iff.mp hm

theorem token_count_positive (y : Nat) : 0 < y + 1 := Nat.zero_lt_succ y

theorem objective_count_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem policy_ratio_positive (p1 p2 : Int) (h1 : 0 < p1) (h2 : 0 < p2) :
    0 < p1 * p2 :=
  Int.mul_pos h1 h2

theorem update_step_assoc (t lr g : Int) :
    t + (lr + g) = (t + lr) + g :=
  (Int.add_assoc t lr g).symm

theorem dual_step_eta_nonneg (eta : Int) (he : 0 <= eta) :
    0 <= 2 * eta :=
  Int.mul_nonneg (Int.le.intro 2 rfl) he

theorem contraction_gap_nonneg (ht h : Int) (hh : h <= ht) :
    0 <= ht - h :=
  Int.sub_nonneg_of_le hh

theorem symmetric_dot_product (a b : Int) :
    a * b = b * a :=
  Int.mul_comm a b

theorem zero_learning_rate_fixed (b : Int) :
    b + 0 = b :=
  Int.add_zero b

end CappoPolicyContraction
