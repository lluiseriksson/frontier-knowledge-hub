namespace FlowMomentumCorrelations

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem delta_p_marginal_zero (p1 p2 p3 q : Int)
    (h : p1 + p2 + p3 = q) :
    (p1 - q) + p2 + p3 = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : p1 + -q + p2 + p3 = (p1 + p2 + p3) + -q := by ac_rfl
  rw [g, h, Int.add_right_neg]

theorem uncorr_residual_self_zero (px py : Int) :
    px * py - px * py = 0 :=
  Int.sub_self (px * py)

theorem covariance_bilinearity (exy ex ey : Int)
    (h : exy = ex * ey) :
    exy - ex * ey = 0 := by
  rw [h, Int.sub_self]

theorem first_moment_shift_sum_zero (m1 m2 m3 : Int)
    (h : m1 + m2 = -m3) :
    m1 + m2 + m3 = 0 := by
  rw [h, Int.add_left_neg]

theorem cauchy_schwarz_two_term_nonneg (a b c d : Int) :
    0 <= (a * d - b * c) * (a * d - b * c) :=
  sq_nonneg (a * d - b * c)

theorem variance_weighted_term_nonneg (p x ex : Int) (hp : 0 <= p) :
    0 <= p * ((x - ex) * (x - ex)) :=
  Int.mul_nonneg hp (sq_nonneg (x - ex))

theorem centered_momentum_deviation_sum (p1 p2 s : Int)
    (h : p1 + p2 = s) :
    p1 + p2 - s = 0 := by
  rw [h, Int.sub_self]

theorem harmonic_mode_count_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem subevent_disjoint_multiplicity (na nc ntot : Nat) (h : na + nc = ntot) :
    ntot - na = nc := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem probability_total_mass_bound (p tot : Int) (h : p <= tot) :
    0 <= tot - p :=
  Int.sub_nonneg_of_le h

theorem moment_kernel_order_monotone (k1 k2 : Nat) (h : k1 <= k2) :
    k1 <= k2 + 1 :=
  Nat.le_trans h (Nat.le_succ k2)

theorem bin_count_partition_comm (nx ny : Nat) :
    nx + ny = ny + nx :=
  Nat.add_comm nx ny

theorem correlation_sign_symmetry (d : Int) :
    -(-d) = d :=
  Int.neg_neg d

theorem zero_mean_observable_shift (x m : Int) (h : x = m) :
    x - m = 0 := by
  rw [h, Int.sub_self]

theorem track_weight_nonneg (w : Int) (hw : 0 <= w) :
    0 <= 2 * w :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hw

theorem joint_prob_nonneg (px py : Int) (hx : 0 <= px) (hy : 0 <= py) :
    0 <= px * py :=
  Int.mul_nonneg hx hy

theorem collision_multiplicity_pos (n : Nat) (hn : 1 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

theorem transverse_momentum_sum_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem azimuthal_conjugate_norm_nonneg (re im : Int) :
    0 <= re * re + im * im :=
  Int.add_nonneg (sq_nonneg re) (sq_nonneg im)

theorem linear_cov_zero_if_indep (cov : Int) (h : cov = 0) :
    cov + 0 = 0 := by
  rw [h, Int.add_zero]

end FlowMomentumCorrelations
