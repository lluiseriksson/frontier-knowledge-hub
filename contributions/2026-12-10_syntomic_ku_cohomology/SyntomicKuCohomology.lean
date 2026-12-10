namespace SyntomicKuCohomology

theorem exterior_pair_euler_zero (p : Int) :
    (1 : Int) + (-1) + (-1) + 1 + 0 * p = 0 := by
  rw [Int.zero_mul, Int.add_zero]
  rfl

theorem u_pow_du_stem (p : Int) :
    (p - 1) * 2 + 3 = 2 * p + 1 := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_comm p 2, Int.sub_eq_add_neg, Int.add_assoc]
  rfl

theorem bockstein_lambda_to_mu (p : Int) :
    (2 * p - 1) + 1 = 2 * p :=
  Int.sub_add_cancel (2 * p) 1

theorem v1_periodicity_degree (p : Int) (hp : 3 <= p) :
    4 <= 2 * (p - 1) := by
  have h1 : 2 <= p - 1 := by
    have ht := Int.sub_le_sub_right hp 1
    exact ht
  have hm := Int.mul_le_mul_of_nonneg_left h1 (Int.le.intro 2 rfl : (0 : Int) <= 2)
  exact hm

theorem t_p2_minus_p_b1_stem (p : Int) :
    (p * p - p) * (-2) + (p - 2) * (2 * p) = -2 * p := by
  simp only [Int.sub_eq_add_neg, Int.add_mul]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have c1 : p * p * 2 = 2 * (p * p) := Int.mul_comm (p * p) 2
  have c2 : p * (2 * p) = 2 * (p * p) := by ac_rfl
  have c3 : -(2 * (p * p)) + 2 * (p * p) = 0 := Int.add_left_neg (2 * (p * p))
  have c4 : p * 2 = 2 * p := Int.mul_comm p 2
  have c5 : -(2 * (2 * p)) + 2 * p = -(2 * p) := by
    rw [Int.two_mul (2 * p), Int.neg_add, Int.add_assoc, Int.add_left_neg, Int.add_zero]
  rw [c1, c2, c4]
  have e : -(2 * (p * p)) + 2 * p + (2 * (p * p) + -(2 * (2 * p))) =
      (-(2 * (p * p)) + 2 * (p * p)) + (-(2 * (2 * p)) + 2 * p) := by ac_rfl
  rw [e, c3, c5, Int.zero_add]

theorem poincare_four_generators_block (k : Nat) :
    4 * (k + 1) = 4 * k + 4 :=
  Nat.mul_succ 4 k

theorem odd_prime_ge_three (p : Int) (hp : 3 <= p) :
    0 < p :=
  Int.lt_of_lt_of_le (Int.le.intro 2 rfl) hp

theorem bott_element_even_parity : (2 : Nat) % 2 = 0 := rfl

theorem du_generator_odd_parity : (3 : Nat) % 2 = 1 := rfl

theorem mu1_degree_even (p : Nat) :
    (2 * p) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left p 2

theorem lambda1_degree_odd (p : Nat) (hp : 1 <= p) :
    2 * p - 1 + 1 = 2 * p :=
  Nat.sub_add_cancel (Nat.le_trans (Nat.le_succ 1) (by
    calc
      2 = 2 * 1 := rfl
      _ <= 2 * p := Nat.mul_le_mul_left 2 hp))

theorem spectral_page_collapse_rank (r0 rinf : Int) (h : r0 = rinf) :
    r0 - rinf = 0 := by
  rw [h, Int.sub_self]

theorem witt_difference_zero_diag (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem adams_v1_shift_positive (p : Int) (hp : 3 <= p) :
    2 <= p - 1 :=
  Int.sub_le_sub_right hp 1

theorem t_negative_weight_even : (-2 : Int) + 2 = 0 := rfl

theorem torsion_bound_nonneg (k : Int) (hk : 0 <= k) :
    0 <= 2 * k :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hk

theorem filtration_degree_monotone (w1 w2 : Int) (h : w1 <= w2) :
    w1 + 1 <= w2 + 1 :=
  Int.add_le_add_right h 1

theorem syntomic_square_commutes (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem f3_lambda_degree : 2 * (3 : Nat) - 1 = 5 := rfl

theorem zero_homotopy_group_trivial : (0 : Nat) * 4 = 0 := rfl

end SyntomicKuCohomology
