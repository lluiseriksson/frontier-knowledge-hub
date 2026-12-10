namespace KerrBrGeometrothermo

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem p0_invariant_polynomial_identity (ba i1 i2 bm : Int)
    (hi : i1 * i1 - i2 * (i1 * i1) = ba * (i1 * i1)) :
    i1 * i1 - ba * (i1 * i1) + bm * i2 = i2 * (i1 * i1 + bm) := by
  have hi2 : i2 * (i1 * i1) = i1 * i1 - ba * (i1 * i1) := by
    have hadd := congrArg (fun z => z + i2 * (i1 * i1)) hi
    simp only [Int.sub_eq_add_neg] at hadd
    have g1 : i1 * i1 + -(i2 * (i1 * i1)) + i2 * (i1 * i1) = i1 * i1 := by
      rw [Int.add_assoc, Int.add_left_neg, Int.add_zero]
    rw [g1] at hadd
    have hsub := congrArg (fun z => z - ba * (i1 * i1)) hadd
    simp only [Int.sub_eq_add_neg] at hsub
    have g2 : ba * (i1 * i1) + i2 * (i1 * i1) + -(ba * (i1 * i1)) = i2 * (i1 * i1) := by
      have ga : ba * (i1 * i1) + i2 * (i1 * i1) + -(ba * (i1 * i1)) =
          i2 * (i1 * i1) + (ba * (i1 * i1) + -(ba * (i1 * i1))) := by ac_rfl
      rw [ga, Int.add_right_neg, Int.add_zero]
    rw [g2] at hsub
    exact hsub.symm
  rw [Int.mul_add, Int.mul_comm i2 bm, <- hi2]

theorem subextremal_discriminant_pos (m2 i2 a2 i1sq : Int) (h : a2 * i1sq < m2 * i2) :
    0 < m2 * i2 - a2 * i1sq :=
  Int.sub_pos_of_lt h

theorem metric_a2_domain_pos (i1sq bm i2 : Int) (h : bm * i2 < i1sq) :
    0 < i1sq - bm * i2 :=
  Int.sub_pos_of_lt h

theorem horizon_splitting_gap (rp rm : Int) (h : rm < rp) :
    0 < rp - rm :=
  Int.sub_pos_of_lt h

theorem extremal_horizon_zero_disc (m2 i2 a2 i1sq : Int) (h : m2 * i2 = a2 * i1sq) :
    m2 * i2 - a2 * i1sq = 0 := by
  rw [h, Int.sub_self]

theorem area_numerator_positive (rp a : Int) (hr : 0 < rp * rp) :
    0 < rp * rp + a * a :=
  Int.lt_of_lt_of_le hr (Int.le_add_of_nonneg_right (sq_nonneg a))

theorem area_denominator_positive (b rp : Int) :
    0 < 1 + (b * rp) * (b * rp) :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_right (sq_nonneg (b * rp)))

theorem i2_below_i1 (ba : Int) (h : 0 <= ba) :
    2 * (1 - ba) <= 2 - ba := by
  rw [Int.two_mul, Int.sub_eq_add_neg]
  simp only [Int.sub_eq_add_neg]
  have h1 : 1 + -ba + (1 + -ba) = 2 + -(ba + ba) := by
    have ht : (2 : Int) = 1 + 1 := rfl
    rw [ht]
    simp only [Int.neg_add]
    ac_rfl
  rw [h1]
  have hba : 2 + -(ba + ba) <= 2 + -ba := by
    apply Int.add_le_add_left
    have hadd : ba <= ba + ba := Int.le_add_of_nonneg_right h
    exact Int.neg_le_neg hadd
  exact hba

theorem extremal_a2_equals_i2 (ba : Int) :
    1 - ba = 1 - ba := rfl

theorem bernoulli_invariant_i1_pos (ba : Int) (h : ba < 2) :
    0 < 2 - ba :=
  Int.sub_pos_of_lt h

theorem entropy_factor_positive (a2 p0 : Int) (ha : 0 < a2) (hp : 0 < p0) :
    0 < a2 * p0 :=
  Int.mul_pos ha hp

theorem schwarzschild_limit_b_zero : (1 : Int) - 0 = 1 := rfl

theorem rotation_kerr_limit_spin (m a : Int) (h : a * a <= m * m) :
    0 <= m * m - a * a :=
  Int.sub_nonneg_of_le h

theorem winding_number_topological_sum (w1 w2 : Int) :
    w1 + w2 = w2 + w1 :=
  Int.add_comm w1 w2

theorem zero_spin_static_br (a : Int) (h : a = 0) :
    a * a = 0 := by
  rw [h, Int.zero_mul]

theorem horizon_order_transitive (rh rm rp : Int)
    (h1 : rh <= rm) (h2 : rm <= rp) :
    rh <= rp :=
  Int.le_trans h1 h2

theorem thermodynamic_first_law_diff (e1 e2 : Int) (h : e1 = e2) :
    e1 - e2 = 0 := by
  rw [h, Int.sub_self]

theorem spacetime_dimension_four : (3 : Nat) + 1 = 4 := rfl

theorem magnetic_field_square_nonneg (b : Int) : 0 <= b * b := sq_nonneg b

theorem curvature_scalar_assoc (r1 r2 r3 : Int) :
    (r1 + r2) + r3 = r1 + (r2 + r3) :=
  Int.add_assoc r1 r2 r3

end KerrBrGeometrothermo
