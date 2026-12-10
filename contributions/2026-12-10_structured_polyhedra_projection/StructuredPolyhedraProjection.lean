namespace StructuredPolyhedraProjection

theorem bracket_monotone_shrink (lo hi mid : Int)
    (h2 : mid <= hi) :
    mid - lo <= hi - lo :=
  Int.sub_le_sub_right h2 lo

theorem bracket_upper_shrink (lo hi mid : Int)
    (h1 : lo <= mid) :
    hi - mid <= hi - lo :=
  Int.sub_le_sub_left h1 hi

theorem bisection_root_inside (tl ths tu : Int)
    (h1 : tl <= ths) (h2 : ths <= tu) :
    tl <= tu :=
  Int.le_trans h1 h2

theorem hyperplane_residual_monotone (p1 p2 : Int) (h1 : p2 <= 0) (h2 : 0 <= p1) :
    p2 <= p1 :=
  Int.le_trans h1 h2

theorem isotonic_chain_step (x1 x2 x3 : Int)
    (h1 : x2 <= x1) (h2 : x3 <= x2) :
    x3 <= x1 :=
  Int.le_trans h2 h1

theorem box_constraint_interval (lo x hi : Int)
    (h1 : lo <= x) (h2 : x <= hi) :
    0 <= hi - lo :=
  Int.sub_nonneg_of_le (Int.le_trans h1 h2)

theorem lagrangian_primal_gap (fx fstar : Int) (h : fstar <= fx) :
    0 <= fx - fstar :=
  Int.sub_nonneg_of_le h

theorem hoffman_bound_scaled (dist tau res : Int)
    (h : dist <= tau * res) :
    0 <= tau * res - dist :=
  Int.sub_nonneg_of_le h

theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem squared_dist_nonneg (d1 d2 : Int) :
    0 <= d1 * d1 + d2 * d2 :=
  Int.add_nonneg (int_sq_nonneg d1) (int_sq_nonneg d2)

theorem dual_slope_nonpos (a1 a2 : Int) (h1 : 0 <= a1) (h2 : 0 <= a2) :
    -(a1 + a2) <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.add_nonneg h1 h2)

theorem dual_step_shift (v th a : Int) :
    (v - th * a) + th * a = v :=
  Int.sub_add_cancel v (th * a)

theorem projection_dimension_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem isotonic_ordered_pair (x y : Int) (h : y <= x) :
    0 <= x - y :=
  Int.sub_nonneg_of_le h

theorem bisection_steps_assoc (k1 k2 k3 : Nat) :
    (k1 + k2) + k3 = k1 + (k2 + k3) :=
  Nat.add_assoc k1 k2 k3

theorem face_minimum_le_point (m ax : Int) (h : m <= ax) :
    0 <= ax - m :=
  Int.sub_nonneg_of_le h

theorem face_maximum_ge_point (ax bigm : Int) (h : ax <= bigm) :
    0 <= bigm - ax :=
  Int.sub_nonneg_of_le h

theorem hyperplane_equality_zero (b : Int) :
    b - b = 0 :=
  Int.sub_self b

theorem active_set_cardinality (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem dual_multiplier_shift (t1 t2 d : Int) (h : t1 <= t2) :
    t1 + d <= t2 + d :=
  Int.add_le_add_right h d

end StructuredPolyhedraProjection
