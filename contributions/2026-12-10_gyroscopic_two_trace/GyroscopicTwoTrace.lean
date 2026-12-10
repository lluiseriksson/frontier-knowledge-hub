namespace GyroscopicTwoTrace

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem trace_d_split_identity (d1 d2 d3 : Int)
    (h1 : d1 = 1) (h2 : d2 = -1) (h3 : d3 = 4) :
    d1 + d2 + d3 = 4 := by
  rw [h1, h2, h3]
  rfl

theorem two_by_two_trace_square_det (d11 d12 d22 : Int) :
    (d11 + d22) * (d11 + d22) - (d11 * d11 + 2 * (d12 * d12) + d22 * d22) =
    2 * (d11 * d22 - d12 * d12) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have h1 : d22 * d11 = d11 * d22 := Int.mul_comm d22 d11
  rw [h1]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.two_mul, Int.mul_add, Int.mul_neg]
  have g :
      (d11 * d11 + d11 * d22 + (d11 * d22 + d22 * d22)) +
      (-(d11 * d11) + (-(d12 * d12) + -(d12 * d12)) + -(d22 * d22)) =
      ((d11 * d11 + -(d11 * d11)) + (d22 * d22 + -(d22 * d22))) +
      (d11 * d22 + d11 * d22 + (-(d12 * d12) + -(d12 * d12))) := by
    ac_rfl
  rw [g, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem skew_frobenius_norm_nonneg (g : Int) :
    0 <= g * g + (-g) * (-g) :=
  Int.add_nonneg (sq_nonneg g) (sq_nonneg (-g))

theorem trace_sum_two_positives (t s : Int) (ht : 0 < t) (hs : 0 < s) :
    0 < t + s :=
  Int.add_pos ht hs

theorem rayleigh_interval_gap (f t : Int) (h : f < t) :
    0 < t - f :=
  Int.sub_pos_of_lt h

theorem subspace_dim_codim_two (n : Nat) (hn : 4 <= n) :
    2 <= n - 2 :=
  Nat.le_sub_of_add_le hn

theorem three_d_line_split_dim (n : Nat) (hn : 3 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 2) hn

theorem skew_matrix_diagonal_zero (g12 : Int) :
    g12 + (-g12) = 0 :=
  Int.add_right_neg g12

theorem skew_trace_zero : (0 : Int) + 0 = 0 := rfl

theorem quadratic_eigen_k_positive (k x : Int) (hk : 0 < k) (hx : 0 < x * x) :
    0 < k * (x * x) :=
  Int.mul_pos hk hx

theorem characteristic_poly_degree_even (n : Nat) :
    n + n = 2 * n := by
  rw [Nat.two_mul]

theorem compression_trace_monotone (tw t : Int) (h : tw < t) :
    0 <= t - tw :=
  Int.le_of_lt (Int.sub_pos_of_lt h)

theorem hurwitz_real_part_neg (re : Int) (h : re < 0) :
    0 < -re :=
  Int.neg_pos_of_neg h

theorem coercive_inertia_sum_pos (k p : Int) (hk : 0 < k) (hp : 0 <= p) :
    0 < k + p :=
  Int.lt_of_lt_of_le hk (Int.le_add_of_nonneg_right hp)

theorem identity_trace_dimension (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem schur_complement_rank_drop (n : Nat) (h : 1 <= n) :
    (n - 1) + 1 = n :=
  Nat.sub_add_cancel h

theorem bilinear_convex_comb_pos (u v : Int) (hu : 0 < u) (hv : 0 < v) :
    0 < u + v :=
  Int.add_pos hu hv

theorem zero_damping_neutral_trace : (0 : Int) * 1 = 0 := rfl

theorem gyro_coupling_anti_comm (a b : Int) :
    a * (-b) + b * a = 0 := by
  rw [Int.mul_neg, Int.mul_comm a b, Int.add_left_neg]

theorem rayleigh_denominator_pos_norm (x1 x2 : Int) :
    0 <= x1 * x1 + x2 * x2 :=
  Int.add_nonneg (sq_nonneg x1) (sq_nonneg x2)

end GyroscopicTwoTrace
