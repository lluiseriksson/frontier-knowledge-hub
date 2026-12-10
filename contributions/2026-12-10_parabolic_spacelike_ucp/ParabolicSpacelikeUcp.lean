namespace ParabolicSpacelikeUcp

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem ellipticity_sandwich_width (lam cl nnorm g p e z : Int)
    (hl : lam <= cl) (hn : 0 <= nnorm) (hg : 0 <= g) (hp : 0 <= p) (he : 0 <= e) (hz : 0 <= z) :
    lam * nnorm - g * p - e * z <= cl * nnorm + g * p + e * z := by
  have h1 : lam * nnorm <= cl * nnorm := Int.mul_le_mul_of_nonneg_right hl hn
  have h2 : lam * nnorm - g * p <= lam * nnorm :=
    Int.sub_le_self (lam * nnorm) (Int.mul_nonneg hg hp)
  have h3 : lam * nnorm - g * p - e * z <= lam * nnorm - g * p :=
    Int.sub_le_self (lam * nnorm - g * p) (Int.mul_nonneg he hz)
  have hlo : lam * nnorm - g * p - e * z <= cl * nnorm :=
    Int.le_trans (Int.le_trans h3 h2) h1
  have h4 : cl * nnorm <= cl * nnorm + g * p :=
    Int.le_add_of_nonneg_right (Int.mul_nonneg hg hp)
  have h5 : cl * nnorm + g * p <= cl * nnorm + g * p + e * z :=
    Int.le_add_of_nonneg_right (Int.mul_nonneg he hz)
  exact Int.le_trans hlo (Int.le_trans h4 h5)

theorem parabolic_metric_nonneg (dx dt : Int) (ht : 0 <= dt) :
    0 <= dx * dx + dt :=
  Int.add_nonneg (sq_nonneg dx) ht

theorem backward_time_cone (t t0 : Int) (h : t <= t0) :
    0 <= t0 - t :=
  Int.sub_nonneg_of_le h

theorem ellipticity_lambda_order (lam clam : Int)
    (h1 : 0 < lam) (h2 : lam <= clam) :
    0 < clam :=
  Int.lt_of_lt_of_le h1 h2

theorem vanishing_order_monotone (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem linear_drift_gradient_bound (g dp : Int) (hg : 0 <= g) (hdp : 0 <= dp) :
    0 <= g * dp :=
  Int.mul_nonneg hg hdp

theorem zeroth_order_potential_bound (eta dz : Int) (he : 0 <= eta) (hdz : 0 <= dz) :
    0 <= eta * dz :=
  Int.mul_nonneg he hdz

theorem symmetric_hessian_trace (m11 m22 : Int) :
    m11 + m22 = m22 + m11 :=
  Int.add_comm m11 m22

theorem spacelike_slice_constant_time (t0 : Int) :
    t0 - t0 = 0 :=
  Int.sub_self t0

theorem unique_continuation_zero_data (u : Int) (hu : u = 0) :
    u * u = 0 := by
  rw [hu, Int.zero_mul]

theorem carleman_weight_exponent_pos (s : Nat) (hs : 1 <= s) :
    0 < s :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hs

theorem ambient_space_dim_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem divergence_matrix_coercive (x1 x2 : Int) :
    0 <= 2 * (x1 * x1) + (x1 + x2) * (x1 + x2) + (x2 * x2) :=
  Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg (Int.le.intro 2 rfl) (sq_nonneg x1)) (sq_nonneg (x1 + x2)))
    (sq_nonneg x2)

theorem parabolic_cylinder_nesting (r1 r2 : Int) (h : r1 <= r2) :
    0 <= r2 - r1 :=
  Int.sub_nonneg_of_le h

theorem difference_operator_shift (a b : Int) :
    a + b - b = a :=
  Int.add_sub_cancel a b

theorem lipschitz_constant_sum (g e : Int) (hg : 0 <= g) (he : 0 <= e) :
    0 <= g + e :=
  Int.add_nonneg hg he

theorem norm_matrix_nonneg (n : Int) (hn : 0 <= n) :
    0 <= 4 * n :=
  Int.mul_nonneg (Int.le.intro 4 rfl) hn

theorem polynomial_decay_step (c : Int) (hc : 0 <= c) :
    0 <= c * 1 := by
  rw [Int.mul_one]
  exact hc

theorem spatial_coordinate_assoc (x1 x2 x3 : Int) :
    (x1 + x2) + x3 = x1 + (x2 + x3) :=
  Int.add_assoc x1 x2 x3

theorem boundary_cylinder_zero : (0 : Int) + 0 = 0 := rfl

end ParabolicSpacelikeUcp
