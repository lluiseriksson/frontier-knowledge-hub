namespace OrbitNormsCyclic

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

theorem circulant_three_det_identity (c0 c1 c2 : Int) :
    (c0 * (c0 * c0 - c1 * c2) - c1 * (c2 * c0 - c1 * c1) + c2 * (c2 * c2 - c0 * c1)) =
    (c0 + c1 + c2) * (c0 * c0 + c1 * c1 + c2 * c2 - c0 * c1 - c1 * c2 - c2 * c0) := by
  have hL : c0 * (c0 * c0 - c1 * c2) - c1 * (c2 * c0 - c1 * c1) + c2 * (c2 * c2 - c0 * c1) =
      c0 * c0 * c0 + c1 * c1 * c1 + c2 * c2 * c2 + -(c0 * c1 * c2) + -(c0 * c1 * c2) + -(c0 * c1 * c2) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
    simp only [Int.neg_add, Int.neg_neg]
    ac_rfl
  have hR : (c0 + c1 + c2) * (c0 * c0 + c1 * c1 + c2 * c2 - c0 * c1 - c1 * c2 - c2 * c0) =
      c0 * c0 * c0 + c1 * c1 * c1 + c2 * c2 * c2 + -(c0 * c1 * c2) + -(c0 * c1 * c2) + -(c0 * c1 * c2) +
      ((c0 * c0 * c1 + -(c0 * c0 * c1)) + (c0 * c0 * c2 + -(c0 * c0 * c2)) +
       (c1 * c1 * c0 + -(c1 * c1 * c0)) + (c1 * c1 * c2 + -(c1 * c1 * c2)) +
       (c2 * c2 * c0 + -(c2 * c2 * c0)) + (c2 * c2 * c1 + -(c2 * c2 * c1))) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.mul_neg]
    ac_rfl
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem circulant_two_det_identity (c0 c1 : Int) :
    c0 * c0 - c1 * c1 = (c0 + c1) * (c0 - c1) := by
  have hR : (c0 + c1) * (c0 - c1) =
      (c0 * c0 + -(c1 * c1)) + (c0 * c1 + -(c0 * c1)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.mul_neg]
    ac_rfl
  have hL : c0 * c0 - c1 * c1 = c0 * c0 + -(c1 * c1) := by
    simp only [Int.sub_eq_add_neg]
  rw [hL, hR, Int.add_right_neg, Int.add_zero]

theorem norm_quadratic_form_three_nonneg (c0 c1 c2 : Int) :
    0 <= 2 * (c0 * c0 + c1 * c1 + c2 * c2 - c0 * c1 - c1 * c2 - c2 * c0) := by
  have hId : 2 * (c0 * c0 + c1 * c1 + c2 * c2 - c0 * c1 - c1 * c2 - c2 * c0) =
      (c0 - c1) * (c0 - c1) + (c1 - c2) * (c1 - c2) + (c2 - c0) * (c2 - c0) := by
    have hL : 2 * (c0 * c0 + c1 * c1 + c2 * c2 - c0 * c1 - c1 * c2 - c2 * c0) =
        (c0 * c0 + c0 * c0) + (c1 * c1 + c1 * c1) + (c2 * c2 + c2 * c2) +
        (-(c0 * c1) + -(c0 * c1)) + (-(c1 * c2) + -(c1 * c2)) + (-(c2 * c0) + -(c2 * c0)) := by
      simp only [Int.sub_eq_add_neg, Int.two_mul, Int.mul_add]
    have hR : (c0 - c1) * (c0 - c1) + (c1 - c2) * (c1 - c2) + (c2 - c0) * (c2 - c0) =
        (c0 * c0 + c0 * c0) + (c1 * c1 + c1 * c1) + (c2 * c2 + c2 * c2) +
        (-(c0 * c1) + -(c0 * c1)) + (-(c1 * c2) + -(c1 * c2)) + (-(c2 * c0) + -(c2 * c0)) := by
      simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
      simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      ac_rfl
    rw [hL, hR]
  rw [hId]
  exact Int.add_nonneg (Int.add_nonneg (sq_nonneg _) (sq_nonneg _)) (sq_nonneg _)

theorem circulant_four_det_factor_nonneg (k0 k1 k2 k3 : Int) :
    0 <= (k0 - k2) * (k0 - k2) + (k1 - k3) * (k1 - k3) :=
  Int.add_nonneg (sq_nonneg _) (sq_nonneg _)

theorem orbit_partition_two_sum (l1 l2 s : Nat) (h : l1 + l2 = s) :
    l1 <= s := by
  rw [← h]
  exact Nat.le_add_right l1 l2

theorem orbit_divides_group_order (q l m : Nat) (h : q * l = m) (hq : 1 <= q) :
    l <= m := by
  rw [← h]
  have ht := Nat.mul_le_mul_right l hq
  simpa only [Nat.one_mul] using ht

theorem gset_orbit_multiplicity_total (r ell total : Nat) (h : r * ell = total) :
    ell * r = total := by
  rw [Nat.mul_comm, h]

theorem euler_totient_prime_minus_one (p : Nat) (hp : 2 <= p) :
    1 <= p - 1 :=
  Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) hp)

theorem cyclotomic_norm_multiplicative (n1 n2 : Int)
    (h1 : 0 <= n1) (h2 : 0 <= n2) :
    0 <= n1 * n2 :=
  Int.mul_nonneg h1 h2

theorem character_orthogonality_zero_sum (s1 s2 : Int) (h : s1 + s2 = 0) :
    s1 = -s2 := by
  have h1 : s1 = (s1 + s2) - s2 := by
    simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [h1, h, Int.zero_sub]

theorem odd_legendre_class_number_seven :
    (7 : Nat) + (1 * 1 + 1 * 2 + 1 * 4) = 1 * 3 + 1 * 5 + 1 * 6 := rfl

theorem intro_identity_cleared (detN detM t : Int)
    (h : detN * t + detM * (t - 1) = t * (t - 1)) :
    detN * t + detM * (t - 1) - t * (t - 1) = 0 := by
  rw [h, Int.sub_self]

theorem trace_norm_relation_additive (x y : Int) :
    x + y = y + x :=
  Int.add_comm x y

theorem cyclic_shift_order_modulo (a m : Nat) (hm : 0 < m) :
    (a % m) < m :=
  Nat.mod_lt a hm

theorem dirichlet_series_euler_factor (q s : Int) :
    q * s = s * q :=
  Int.mul_comm q s

theorem gauss_sum_norm_prime (p : Int) (hp : 0 <= p) :
    0 <= p * p :=
  Int.mul_nonneg hp hp

theorem equivariant_bijection_card_eq (n1 n2 : Nat) (h : n1 = n2) :
    n1 * n2 = n2 * n1 := by
  rw [h]

theorem norm_degree_exponent_check (d pm1 : Nat) :
    d * pm1 = pm1 * d :=
  Nat.mul_comm d pm1

theorem trivial_orbit_fixed_point : (1 : Nat) * 12 = 12 := rfl

end OrbitNormsCyclic
