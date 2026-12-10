namespace FiniteFreeRectConv

theorem falling_two_nonneg (x : Int) (hx : 1 <= x) :
    0 <= x * (x - 1) :=
  Int.mul_nonneg (Int.le_trans (Int.le.intro 1 rfl : (0 : Int) <= 1) hx) (Int.sub_nonneg_of_le hx)

theorem falling_three_step (x : Int) (hx : 2 <= x) :
    0 <= x * (x - 1) * (x - 2) := by
  have hx1 : 1 <= x := Int.le_trans (Int.le.intro 1 rfl : (1 : Int) <= 2) hx
  have hp2 : 0 <= x * (x - 1) := falling_two_nonneg x hx1
  exact Int.mul_nonneg hp2 (Int.sub_nonneg_of_le hx)

theorem vieta_sum_nonneg (r1 r2 : Int) (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r1 + r2 :=
  Int.add_nonneg h1 h2

theorem vieta_prod_nonneg (r1 r2 : Int) (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r1 * r2 :=
  Int.mul_nonneg h1 h2

theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem quadratic_discriminant_nonneg (r1 r2 : Int) :
    0 <= (r1 - r2) * (r1 - r2) :=
  int_sq_nonneg (r1 - r2)

theorem am_gm_two_roots (r1 r2 : Int) :
    4 * (r1 * r2) <= (r1 + r2) * (r1 + r2) := by
  have hd : 0 <= (r1 - r2) * (r1 - r2) := int_sq_nonneg (r1 - r2)
  have h4 : (r1 + r2) * (r1 + r2) = (r1 - r2) * (r1 - r2) + 4 * (r1 * r2) := by
    have h4eq : 4 * (r1 * r2) = (r1 * r2 + r1 * r2) + (r1 * r2 + r1 * r2) := by
      have h2m : 2 * (r1 * r2) = r1 * r2 + r1 * r2 := Int.two_mul (r1 * r2)
      have h4m : (4 : Int) = 2 * 2 := rfl
      rw [h4m, Int.mul_assoc, Int.two_mul, h2m]
    have hinv : -(r1 * r2) + r1 * r2 = 0 := by
      rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul, Int.neg_neg, h4eq, Int.mul_comm r2 r1]
    have hlhs :
        (r1 * r1 + -(r1 * r2) + (-(r1 * r2) + r2 * r2)) + ((r1 * r2 + r1 * r2) + (r1 * r2 + r1 * r2)) =
        (r1 * r1 + r2 * r2) + (((-(r1 * r2) + r1 * r2) + (-(r1 * r2) + r1 * r2)) + (r1 * r2 + r1 * r2)) := by
      ac_rfl
    have hrhs :
        r1 * r1 + r1 * r2 + (r1 * r2 + r2 * r2) =
        (r1 * r1 + r2 * r2) + (r1 * r2 + r1 * r2) := by
      ac_rfl
    rw [hlhs, hrhs, hinv, Int.zero_add, Int.zero_add]
  rw [h4]
  exact Int.le_add_of_nonneg_left hd

theorem matching_threshold_beta (v beta : Int) (h : v < beta + 1) :
    0 < beta + 1 - v :=
  Int.sub_pos_of_lt h

theorem disjoint_support_partition (a b v : Nat) (h : a + b = v) :
    a <= v := by
  have hle : a <= a + b := Nat.le_add_right a b
  rw [h] at hle
  exact hle

theorem alpha_shift_beta (n : Nat) :
    n + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le n)

theorem rectangular_degree_sum (i j k : Nat) (h : i + j = k) :
    j + i = k := by
  rw [Nat.add_comm]
  exact h

theorem positive_kernel_weight (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem cross_support_zero (a : Int) :
    a * 0 = 0 :=
  Int.mul_zero a

theorem degree_nonneg_roots_product (r1 r2 r3 : Int)
    (h1 : 0 <= r1) (h2 : 0 <= r2) (h3 : 0 <= r3) :
    0 <= r1 * r2 * r3 :=
  Int.mul_nonneg (Int.mul_nonneg h1 h2) h3

theorem matching_size_upper (m v : Nat) (h : 2 * m <= v) :
    m <= v :=
  Nat.le_trans (Nat.le_add_left m m |> fun x => by rw [Nat.two_mul]; exact x) h

theorem finite_free_conv_lead_one : (1 : Int) * 1 = 1 := rfl

theorem poly_coeff_parity (k : Nat) :
    k + 0 = k :=
  Nat.add_zero k

theorem stability_root_shift (r c : Int) (hr : 0 <= r) (hc : 0 <= c) :
    0 <= r + c :=
  Int.add_nonneg hr hc

theorem hypergeometric_step_count (r : Nat) :
    r <= r + 1 :=
  Nat.le_succ r

theorem chu_vandermonde_denom_pos (b : Int) (h : 0 < b) :
    0 < b + 1 :=
  Int.lt_trans h (Int.lt_succ b)

end FiniteFreeRectConv
