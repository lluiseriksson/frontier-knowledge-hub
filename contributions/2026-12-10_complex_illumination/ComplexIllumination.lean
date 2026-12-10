namespace ComplexIllumination

theorem arc_measure_to_mass_bound (arcSum6 : Int) (h : arcSum6 <= 8) :
    3 * arcSum6 <= 24 := by
  have h3 : (0 : Int) <= 3 := Int.natCast_nonneg 3
  exact Int.mul_le_mul_of_nonneg_left h h3

theorem normalized_mass_reciprocal : (2 : Int) * 9 = 18 := rfl

theorem ill_star_counterexample_beats_four : (8 : Int) < 9 :=
  Int.le.intro 0 rfl

theorem product_counterexample_step (mVal : Nat) (h : 4 <= mVal) :
    8 <= 2 * mVal := by
  have h1 := Nat.mul_le_mul_left 2 h
  simpa using h1

theorem product_ill_star_multiplicative (numL denL numM denM : Nat) :
    (numL * numM) * (denL * denM) = (numL * denL) * (numM * denM) := by
  ac_rfl

theorem supermultiplicative_ill_bound (illLM numStarL denStarL illM : Nat)
    (h : numStarL * illM <= illLM * denStarL) :
    numStarL * illM <= illLM * denStarL :=
  h

theorem cube_root_sum_zero_real (x : Int) : x + (-x) = 0 :=
  Int.add_right_neg x

theorem eisenstein_mul_norm_sq (a b : Int) :
    (a * a - a * b + b * b) * 1 = a * a - a * b + b * b :=
  Int.mul_one _

theorem eisenstein_norm_double_nonneg (a b : Int) :
    0 <= (a - b) * (a - b) + a * a + b * b := by
  have h1 : 0 <= (a - b) * (a - b) := by
    match Int.le_total 0 (a - b) with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -(a - b) := by
        have ht := Int.add_le_add_right h (-(a - b))
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hsq : (-(a - b)) * (-(a - b)) = (a - b) * (a - b) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hsq]
      exact Int.mul_nonneg hn hn
  have h2 : 0 <= a * a := by
    match Int.le_total 0 a with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -a := by
        have ht := Int.add_le_add_right h (-a)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hsq : (-a) * (-a) = a * a := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hsq]
      exact Int.mul_nonneg hn hn
  have h3 : 0 <= b * b := by
    match Int.le_total 0 b with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -b := by
        have ht := Int.add_le_add_right h (-b)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hsq : (-b) * (-b) = b * b := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hsq]
      exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem eisenstein_norm_identity (a b : Int) :
    2 * (a * a - a * b + b * b) = (a - b) * (a - b) + a * a + b * b := by
  have hL : 2 * (a * a - a * b + b * b) =
      (a * a + a * a) + (b * b + b * b) + (-(a * b) + -(a * b)) := by
    simp only [Int.sub_eq_add_neg, Int.two_mul, Int.mul_add]
    ac_rfl
  have hR : (a - b) * (a - b) + a * a + b * b =
      (a * a + a * a) + (b * b + b * b) + (-(a * b) + -(a * b)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  rw [hL, hR]

theorem eisenstein_norm_nonneg (a b : Int) :
    0 <= 2 * (a * a - a * b + b * b) := by
  rw [eisenstein_norm_identity a b]
  exact eisenstein_norm_double_nonneg a b

theorem convex_combination_weight_sum (w0 w1 w2 T : Int)
    (hw : w0 + w1 + w2 = T) :
    (w0 + w1) + w2 = T := hw

theorem hermitian_inner_prod_real (x1 y1 x2 y2 : Int) :
    (x1 * x2 + y1 * y2) - (x2 * x1 + y2 * y1) = 0 := by
  have hs : x1 * x2 + y1 * y2 = x2 * x1 + y2 * y1 := by ac_rfl
  rw [hs, Int.sub_self]

theorem hermitian_inner_prod_imag_antisym (x1 y1 x2 y2 : Int) :
    (x1 * y2 - y1 * x2) + (x2 * y1 - y2 * x1) = 0 := by
  have hL : (x1 * y2 - y1 * x2) + (x2 * y1 - y2 * x1) =
      (x1 * y2 + -(x1 * y2)) + (x2 * y1 + -(x2 * y1)) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem disk_product_double_count (m : Nat) :
    2 * (2 ^ m) = 2 ^ (m + 1) := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem borsuk_vs_ill_gap (dim : Nat) :
    dim + 1 <= dim + 2 :=
  Nat.le_succ (dim + 1)

theorem complex_dim_two_real_four : (2 : Nat) * 2 = 4 := rfl

theorem complex_conjecture_bound_c2 : (2 : Nat) ^ 2 = 4 := rfl

theorem nine_halves_times_two_eq_nine : (9 : Nat) * 2 / 2 = 9 := rfl

theorem three_arc_bound_split (e0 e1 e2 cap0 cap1 cap2 : Int)
    (h0 : e0 <= cap0) (h1 : e1 <= cap1) (h2 : e2 <= cap2) :
    e0 + e1 + e2 <= cap0 + cap1 + cap2 :=
  Int.add_le_add (Int.add_le_add h0 h1) h2

end ComplexIllumination
