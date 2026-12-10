namespace OrcaObjectiveReduction

theorem pythagorean_projection_split (cn cp ci : Int)
    (hcn : 0 <= cn) (h : cn + cp = ci) :
    cp <= ci := by
  have hle : cp <= cn + cp := Int.le_add_of_nonneg_left hcn
  rw [h] at hle
  exact hle

theorem source_balance_conservation (rs t u v : Int)
    (h : rs - (t + u + v) = 0) :
    rs = t + u + v := by
  have hs := congrArg (fun x => x + (t + u + v)) h
  rw [Int.sub_add_cancel, Int.zero_add] at hs
  exact hs

theorem sink_purity_slack (fk zmin rhs : Int) (h : fk * zmin <= rhs) :
    0 <= rhs - fk * zmin :=
  Int.sub_nonneg_of_le h

theorem weighted_sum_convex_pos (w1 w2 f1 f2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hf1 : 0 <= f1) (hf2 : 0 <= f2) :
    0 <= w1 * f1 + w2 * f2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 hf1) (Int.mul_nonneg hw2 hf2)

theorem objective_count_pos (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem epsilon_constraint_feasible (fx eps : Int) (h : fx <= eps) :
    0 <= eps - fx :=
  Int.sub_nonneg_of_le h

theorem cosine_similarity_unit_upper (s den : Int) (h : s <= den) :
    0 <= den - s :=
  Int.sub_nonneg_of_le h

theorem cosine_similarity_unit_lower (s den : Int) (h : -den <= s) :
    0 <= s + den := by
  have h1 := Int.add_le_add_right h den
  have hd : -den + den = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  rw [hd] at h1
  exact h1

theorem treatment_yield_balance (eta t v ys : Int) (h : eta * (t + v) = t * ys) :
    eta * t + eta * v = t * ys := by
  rw [← Int.mul_add]
  exact h

theorem sink_flow_partition (t u fk : Int) (hu : 0 <= u) (h : t + u = fk) :
    t <= fk := by
  have hle : t <= t + u := Int.le_add_of_nonneg_right hu
  rw [h] at hle
  exact hle

theorem carbon_ratio_scaled_pos (p i : Int) (hp : 0 < p) (hi : 0 < i) :
    0 < 1000 * p * i :=
  Int.mul_pos (Int.mul_pos (Int.le.intro 999 rfl : (0 : Int) < 1000) hp) hi

theorem projection_normal_cancel (c n : Int) :
    (c + n) - n = c :=
  Int.add_sub_cancel c n

theorem community_cluster_sum (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem orthogonal_norm_sq_nonneg (x1 x2 x3 : Int) :
    0 <= x1 * x1 + x2 * x2 + x3 * x3 := by
  have sq (z : Int) : 0 <= z * z := by
    match Int.le_total 0 z with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (Int.add_nonneg (sq x1) (sq x2)) (sq x3)

theorem pipeline_cost_add (c1 c2 c3 : Int)
    (h1 : 0 <= c1) (h2 : 0 <= c2) (h3 : 0 <= c3) :
    0 <= c1 + c2 + c3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem constraint_row_count_add (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem scaling_factor_pos (m : Int) (hm : 0 < m) :
    0 < m + 1 :=
  Int.lt_trans hm (Int.lt_succ m)

theorem synergy_weight_bound (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem exact_zero_slack (v : Int) :
    v - v = 0 :=
  Int.sub_self v

theorem nonlinear_delta_reg_pos (d : Int) (hd : 0 < d) :
    0 < d * d :=
  Int.mul_pos hd hd

end OrcaObjectiveReduction
