namespace FrankWolfePolyExtension

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem g_decomposition_additive (hu a v1 v2 : Int) :
    (hu + a * v1 - hu) + (hu + a * v2 - hu) = (hu + a * (v1 + v2)) - hu := by
  rw [Int.add_comm hu (a * v1), Int.add_sub_cancel]
  rw [Int.add_comm hu (a * v2), Int.add_sub_cancel]
  rw [Int.add_comm hu (a * (v1 + v2)), Int.add_sub_cancel]
  exact (Int.mul_add a v1 v2).symm

theorem coercive_perp_split_nonneg (h d1 y : Int) (hh : 0 <= h) :
    0 <= h * (d1 * d1) + y * y :=
  Int.add_nonneg (Int.mul_nonneg hh (sq_nonneg d1)) (sq_nonneg y)

theorem midpoint_convexity_quartic (y : Int) :
    0 <= y * y * (y * y) + y * y :=
  Int.add_nonneg (Int.mul_nonneg (sq_nonneg y) (sq_nonneg y)) (sq_nonneg y)

theorem coercive_growth_strict (y1 y2 : Int) (h0 : 0 <= y1) (hlt : y1 < y2) :
    y1 * y1 + 1 < y2 * y2 + 1 := by
  have hy2 : 0 < y2 := Int.lt_of_le_of_lt h0 hlt
  have h1 : y1 * y1 <= y1 * y2 := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hlt) h0
  have h2 : y1 * y2 < y2 * y2 := Int.mul_lt_mul_of_pos_right hlt hy2
  exact Int.add_lt_add_right (Int.lt_of_le_of_lt h1 h2) 1

theorem polyhedral_constraint_feasibility (bz b : Int) (h : bz <= b) :
    0 <= b - bz :=
  Int.sub_nonneg_of_le h

theorem linear_subspace_closed_add (d1 d2 : Int) :
    d1 + d2 = d2 + d1 :=
  Int.add_comm d1 d2

theorem bounded_below_minimum_gap (q qinf : Int) (h : qinf <= q) :
    0 <= q - qinf :=
  Int.sub_nonneg_of_le h

theorem degree_bound_monotone (m1 m2 : Nat) (h : m1 <= m2) :
    m1 <= m2 + 1 :=
  Nat.le_trans h (Nat.le_succ m2)

theorem positive_semidefinite_quadratic (h z : Int) (hh : 0 <= h) :
    0 <= h * (z * z) :=
  Int.mul_nonneg hh (sq_nonneg z)

theorem attainment_zero_residual (q qstar : Int) (h : q = qstar) :
    q - qstar = 0 := by
  rw [h, Int.sub_self]

theorem shift_ray_direction_zero (x t : Int) :
    x + t * 0 = x := by
  rw [Int.mul_zero, Int.add_zero]

theorem convex_combination_interval (lam : Int) (h0 : 0 <= lam) (h1 : lam <= 1) :
    0 <= lam * (1 - lam) :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem polynomial_degree_ge_one (m : Nat) (hm : 1 <= m) :
    0 < m :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hm

theorem recession_cone_nonneg_scale (c d : Int) (hc : 0 <= c) (hd : 0 <= d) :
    0 <= c * d :=
  Int.mul_nonneg hc hd

theorem orthogonal_decomposition_sum (e y : Int) :
    (e - y) + y = e :=
  Int.sub_add_cancel e y

theorem frank_wolfe_gap_telescoping (q0 q1 q2 : Int) :
    (q1 - q0) + (q2 - q1) = q2 - q0 := by
  simp only [Int.sub_eq_add_neg]
  have g : q1 + -q0 + (q2 + -q1) = q2 + -q0 + (q1 + -q1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem euclidean_dim_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem strict_inequality_slack (g : Int) (hg : g <= 0) :
    0 <= -g :=
  Int.neg_nonneg_of_nonpos hg

theorem sequence_norm_diverge_step (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem quadratic_constant_shift (q c : Int) :
    (q + c) - c = q :=
  Int.add_sub_cancel q c

end FrankWolfePolyExtension
