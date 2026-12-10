namespace WhittakerWaldvogel

theorem waldvogel_extremal_equality (w w0 : Int)
    (h1 : w <= w0) (h2 : w0 <= w) :
    w = w0 :=
  Int.le_antisymm h1 h2

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := by
      have ht := Int.add_le_add_right h (-x)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem lyapunov_two_step_coercive (p cpc : Int) (h : cpc <= p) :
    0 <= p - cpc :=
  Int.sub_nonneg_of_le h

theorem pythagorean_basis_rescaling : (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem two_step_operator_assoc (a2 a1 x : Int) :
    (a2 * a1) * x = a2 * (a1 * x) :=
  Int.mul_assoc a2 a1 x

theorem trig_exponent_quad (k : Nat) :
    k * (k + 1) = k * k + k := by
  rw [Nat.mul_add, Nat.mul_one]

theorem antipodal_unit_root_sq : (-1 : Int) * (-1) = 1 := rfl

theorem shift_row_alternating_bound (r sInvSq : Int)
    (_hr : 0 <= r) (hs : 0 <= sInvSq) :
    0 <= (r * r) * sInvSq :=
  Int.mul_nonneg (sq_nonneg r) hs

theorem subdiagonal_weight_bound (r s j1 : Int)
    (hr : 0 <= r) (hs : 0 <= s) (hj : 0 <= j1) :
    0 <= r * s * j1 :=
  Int.mul_nonneg (Int.mul_nonneg hr hs) hj

theorem envelope_sum_sq_bound (b1 b2 : Int) (h1 : 0 <= b1) (h2 : 0 <= b2) :
    0 <= b1 * b1 + 2 * (b1 * b2) + b2 * b2 := by
  have hS : 0 <= b1 + b2 := Int.add_nonneg h1 h2
  have hsq : (b1 + b2) * (b1 + b2) = b1 * b1 + 2 * (b1 * b2) + b2 * b2 := by
    simp only [Int.add_mul, Int.mul_add, Int.two_mul]
    ac_rfl
  rw [← hsq]
  exact Int.mul_nonneg hS hS

theorem lower_bound_criterion (w r : Int) (h : r <= w) :
    0 <= w - r :=
  Int.sub_nonneg_of_le h

theorem upper_bound_goncharov (w w0 : Int) (h : w <= w0) :
    0 <= w0 - w :=
  Int.sub_nonneg_of_le h

theorem interval_bracket_sign_change (fLo fHi : Int)
    (h1 : fLo < 0) (h2 : 0 < fHi) :
    fLo < fHi :=
  Int.lt_trans h1 h2

theorem stationary_box_radius_pos (rad : Int) (h : 0 < rad) :
    0 < rad + rad :=
  Int.add_pos h h

theorem coercive_weight_chain_step (p0 p1 : Int) (h0 : 0 < p0) (h1 : p0 <= p1) :
    0 < p1 :=
  Int.lt_of_lt_of_le h0 h1

theorem polynomial_truncation_remainder (fN tail fTot : Int)
    (h : fTot = fN + tail) :
    fTot - fN = tail := by
  rw [h]
  have h1 : (fN + tail) - fN = tail + (fN + -fN) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [h1, Int.add_right_neg, Int.add_zero]

theorem symmetric_operator_quadratic (x1 x2 p11 p12 p22 : Int) :
    x1 * (p11 * x1 + p12 * x2) + x2 * (p12 * x1 + p22 * x2) =
    p11 * (x1 * x1) + 2 * p12 * (x1 * x2) + p22 * (x2 * x2) := by
  simp only [Int.mul_add, Int.two_mul, Int.add_mul]
  ac_rfl

theorem whittaker_constant_positive : (0 : Int) < 733 :=
  Int.le.intro 732 rfl

theorem factorial_recurrence_positive (n fn : Nat) (hf : 1 <= fn) (hn : 1 <= n) :
    1 <= n * fn := by
  have h1 := Nat.mul_le_mul hn hf
  simpa only [Nat.mul_one] using h1

theorem l2_basis_sum_nonneg (x0 x1 x2 : Int) :
    0 <= x0 * x0 + x1 * x1 + x2 * x2 :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg x0) (sq_nonneg x1)) (sq_nonneg x2)

end WhittakerWaldvogel
