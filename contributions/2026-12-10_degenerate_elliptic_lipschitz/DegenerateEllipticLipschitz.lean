namespace DegenerateEllipticLipschitz

theorem partial_trace_two_monotone (a1 an l1 l1' ln ln' : Int)
    (ha1 : 0 <= a1) (han : 0 <= an) (h1 : l1 <= l1') (hn : ln <= ln') :
    a1 * l1 + an * ln <= a1 * l1' + an * ln' :=
  Int.add_le_add
    (Int.mul_le_mul_of_nonneg_left h1 ha1)
    (Int.mul_le_mul_of_nonneg_left hn han)

theorem sharp_criterion_aext_pos (a1 an : Int)
    (h1 : 0 <= a1) (h2 : 0 <= an) (hne : 1 <= a1 + an) :
    0 < a1 + an := by
  have _g1 := h1
  have _g2 := h2
  exact Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hne

theorem ellipticity_ratio_order (k s : Int) (hk : 0 < k) (hks : k <= s) :
    0 < s :=
  Int.lt_of_lt_of_le hk hks

theorem viscosity_sandwich_nonneg (f g : Int) (h1 : -g <= f) (h2 : f <= g) :
    0 <= g + g := by
  have h := Int.le_trans h1 h2
  have ht := Int.add_le_add_right h g
  rw [Int.add_left_neg] at ht
  exact ht

theorem pucci_upper_dominates_trace (a l lm : Int) (ha : 0 <= a) (hl : l <= lm) :
    a * l <= a * lm :=
  Int.mul_le_mul_of_nonneg_left hl ha

theorem hamiltonian_growth_factor_pos (p q : Int) (hp : 0 <= p) (hq : 0 <= q) :
    1 <= 1 + p + q := by
  have hs := Int.add_nonneg hp hq
  have ht := Int.add_le_add_left hs 1
  rw [Int.add_zero, ← Int.add_assoc] at ht
  exact ht

theorem eigenvalue_order_gap_nonneg (l1 ln : Int) (h : l1 <= ln) :
    0 <= ln - l1 :=
  Int.sub_nonneg_of_le h

theorem interior_radius_half_pos (r : Int) (h : 2 <= r) :
    0 < r :=
  Int.lt_of_lt_of_le (Int.le.intro 1 rfl) h

theorem osc_bound_nonneg (u s r2 g : Int)
    (hu : 0 <= u) (hs : 0 <= s) (hr : 0 <= r2) (hg : 0 <= g) :
    0 <= u * (s * u + r2 * g) :=
  Int.mul_nonneg hu (Int.add_nonneg (Int.mul_nonneg hs hu) (Int.mul_nonneg hr hg))

theorem lip_scaling_numerator_cancel (u r2 g : Int) :
    u * (r2 * g) = (u * r2) * g :=
  (Int.mul_assoc u r2 g).symm

theorem degenerate_trace_zero_weight (l : Int) :
    (0 : Int) * l = 0 :=
  Int.zero_mul l

theorem block_lemma_order_trans (x t y : Int) (h1 : x <= t) (h2 : t <= y) :
    x <= y :=
  Int.le_trans h1 h2

theorem negative_eigenvalue_gap (t h : Int) (hh : 0 < h) (ht : t <= -h) :
    t < 0 := by
  have hn : -h < 0 := by
    have t1 := Int.add_lt_add_right hh (-h)
    rw [Int.zero_add, Int.add_right_neg] at t1
    exact t1
  exact Int.lt_of_le_of_lt ht hn

theorem operator_diff_antisym (fx fy : Int) :
    (fy - fx) + (fx - fy) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e : fy + -fx + (fx + -fy) = (fy + -fy) + (fx + -fx) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem lipschitz_constant_scale_pos (c ch : Int) (hc : 0 <= c) (hch : 0 <= ch) :
    0 <= c * ch :=
  Int.mul_nonneg hc hch

theorem oscillation_diameter_add (u1 u2 : Int) (h1 : 0 <= u1) (h2 : 0 <= u2) :
    0 <= u1 + u2 :=
  Int.add_nonneg h1 h2

theorem uniform_elliptic_trace_sum (a1 a2 : Int) (h1 : 1 <= a1) (h2 : 1 <= a2) :
    2 <= a1 + a2 :=
  Int.add_le_add h1 h2

theorem matrix_diagonal_trace_comm (d1 d2 : Int) :
    d1 + d2 = d2 + d1 :=
  Int.add_comm d1 d2

theorem constant_radius_square_2048 : (2048 : Nat) * 2048 = 4194304 := rfl

theorem zero_hessian_residual : (0 : Int) - 0 = 0 := rfl

end DegenerateEllipticLipschitz
