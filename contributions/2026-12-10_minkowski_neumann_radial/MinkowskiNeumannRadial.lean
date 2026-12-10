namespace MinkowskiNeumannRadial

theorem minkowski_gradient_sub_unit (v den : Int) (h : v * v < den * den) :
    0 < den * den - v * v :=
  Int.sub_pos_of_lt h

theorem radial_slope_bound_nonneg (r f n vp : Int)
    (hn : 0 < n) (h : vp * n <= r * f) :
    0 <= r * f - vp * n := by
  have _hn := hn
  exact Int.sub_nonneg_of_le h

theorem neumann_endpoint_zero (p0 pR : Int) (h0 : p0 = 0) (hR : pR = 0) :
    pR - p0 = 0 := by
  rw [h0, hR, Int.sub_self]

theorem indefinite_balance_cancellation (pos neg : Int) (h : pos = neg) :
    pos - neg = 0 := by
  rw [h, Int.sub_self]

theorem growth_threshold_positive (bn m : Int) (hb : 0 < bn) (hm : 0 < m) :
    0 < bn * m :=
  Int.mul_pos hb hm

theorem local_positivity_measure (d l : Int) (hd : 0 < d) (hl : d <= l) :
    0 < l :=
  Int.lt_of_lt_of_le hd hl

theorem exponential_nonlinearity_zero_at_zero : (1 : Int) - 1 = 0 := rfl

theorem positive_radial_solution_pos (u umin : Int)
    (h0 : 0 < umin) (hu : umin <= u) :
    0 < u :=
  Int.lt_of_lt_of_le h0 hu

theorem boundary_zero_flux_normal (du : Int) :
    0 * du = 0 :=
  Int.zero_mul du

theorem asymptotic_rate_monotone (l1 l2 : Int) (h : l1 <= l2) :
    0 <= l2 - l1 :=
  Int.sub_nonneg_of_le h

theorem ball_dimension_at_least_one (n : Nat) (hn : 1 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

theorem weight_positive_negative_split (bp bn b : Int) (h : b = bp - bn) :
    b + bn = bp := by
  rw [h, Int.sub_add_cancel]

theorem lambda_parameter_pos (lam a g : Int)
    (hl : 0 < lam) (ha : 0 <= a) (hg : 0 <= g) :
    0 <= lam * (a * g) :=
  Int.mul_nonneg (Int.le_of_lt hl) (Int.mul_nonneg ha hg)

theorem minkowski_denominator_le_one (v2 : Int) (hv : 0 <= v2) :
    1 - v2 <= 1 := by
  rw [Int.sub_eq_add_neg]
  have hadd := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hv) 1
  rw [Int.add_zero] at hadd
  exact hadd

theorem superlinear_exponent_gt_one (p : Nat) (hp : 2 <= p) :
    1 < p :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) hp

theorem radial_integration_telescoping (p0 p1 p2 : Int) :
    (p1 - p0) + (p2 - p1) = p2 - p0 := by
  simp only [Int.sub_eq_add_neg]
  have g : p1 + -p0 + (p2 + -p1) = p2 + -p0 + (p1 + -p1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem minimum_interval_count_pos (m : Nat) : 0 < m + 1 := Nat.zero_lt_succ m

theorem symmetric_norm_bound (x r : Int) (hx1 : -r <= x) (hx2 : x <= r) :
    0 <= r + r := by
  have _h1 := hx1
  have _h2 := hx2
  have hle := Int.sub_nonneg_of_le (Int.le_trans hx1 hx2)
  rw [Int.sub_eq_add_neg, Int.neg_neg] at hle
  exact hle

theorem p_function_antisymm (r f : Int) :
    (-r) * f = -(r * f) :=
  Int.neg_mul r f

theorem solution_norm_positive (u : Int) (hu : 0 < u) :
    0 < u + 1 :=
  Int.add_pos hu (Int.le.intro 0 rfl : (0 : Int) < 1)

end MinkowskiNeumannRadial
