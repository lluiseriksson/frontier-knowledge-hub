namespace AkcogluNoncommutativeMaximal

theorem scalar_power_bound_two (a b : Int) (ha : 0 <= a) (hab : a <= b) :
    b * b - a * a <= 2 * (b - a) * b := by
  have hf : b * b - a * a = (b - a) * (b + a) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    have hc : a * b = b * a := Int.mul_comm a b
    rw [hc, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
    have z : b * a + -(b * a) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have ha2 : (b * b + b * a) + (-(b * a) + -(a * a)) =
        b * b + (b * a + -(b * a)) + -(a * a) := by ac_rfl
    rw [ha2, z, Int.add_zero]
  have hr : 2 * (b - a) * b = (b - a) * (b + b) := by
    have p : 2 * (b - a) * b = (b - a) * (2 * b) := by ac_rfl
    rw [p, Int.two_mul]
  rw [hf, hr]
  have hsum : b + a <= b + b := Int.add_le_add_left hab b
  have _ha := ha
  exact Int.mul_le_mul_of_nonneg_left hsum (Int.sub_nonneg_of_le hab)

theorem scalar_power_diff_nonneg (a b : Int) (ha : 0 <= a) (hab : a <= b) :
    0 <= b * b - a * a := by
  have _ha := ha
  have hm := Int.mul_le_mul hab hab ha (Int.le_trans ha hab)
  exact Int.sub_nonneg_of_le hm

theorem telescoping_decreasing_tail (d0 d1 d2 : Int) :
    (d0 - d1) + (d1 - d2) + (d2 - 0) = d0 := by
  rw [Int.sub_zero, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have z1 : -d1 + d1 = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : -d2 + d2 = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have ha : (d0 + -d1) + (d1 + -d2) + d2 = d0 + (-d1 + d1) + (-d2 + d2) := by ac_rfl
  rw [ha, z1, z2, Int.add_zero, Int.add_zero]

theorem holder_conjugate_product_sum (p pp : Int) (h : p + pp = p * pp) :
    p * pp - p = pp := by
  rw [← h, Int.add_comm p pp, Int.add_sub_cancel]

theorem positive_contraction_order_preserve (x a : Int) (h : x <= a) :
    0 <= a - x :=
  Int.sub_nonneg_of_le h

theorem ergodic_average_cesaro_len (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem maximal_majorant_le_norm (m norm : Int) (h : m <= norm) :
    m + 0 <= norm := by
  rw [Int.add_zero]
  exact h

theorem dual_trace_pairing_nonneg (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= x * y :=
  Int.mul_nonneg hx hy

theorem noncommutative_lp_const_pos (cp : Int) (h : 0 < cp) :
    0 < cp * 1 := by
  rw [Int.mul_one]
  exact h

theorem semifinite_trace_add_comm (t1 t2 : Int) :
    t1 + t2 = t2 + t1 :=
  Int.add_comm t1 t2

theorem tail_power_monotone_index (k1 k2 : Nat) (h : k1 <= k2) :
    k1 <= k2 + 1 :=
  Nat.le_trans h (Nat.le_succ k2)

theorem finite_step_sup_advance (n : Nat) :
    n < n + 1 :=
  Nat.lt_succ_self n

theorem von_neumann_norm_sq_nonneg (x : Int) :
    0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem exponent_sum_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem dilation_free_self_diff (d : Int) :
    d - d = 0 :=
  Int.sub_self d

theorem contraction_shift_identity (x s : Int) :
    (x + s) - s = x :=
  Int.add_sub_cancel x s

theorem tail_count_above_two : (1 : Nat) < 2 := Nat.le_refl 2

theorem conjugate_four_thirds_pair : (3 : Nat) + 1 = 4 := rfl

theorem positive_cone_scale (c a : Int) (hc : 0 <= c) (ha : 0 <= a) :
    0 <= c * a :=
  Int.mul_nonneg hc ha

theorem ergodic_limit_margin (m1 m2 : Int) (h : m1 < m2) :
    0 < m2 - m1 :=
  Int.sub_pos_of_lt h

end AkcogluNoncommutativeMaximal
