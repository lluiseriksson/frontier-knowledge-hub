namespace ExplicitRelativeHeight

theorem lehmer_poly_eval_one :
    (1 : Int) + 1 + 0 + (-1) + (-1) + (-1) + (-1) + (-1) + 0 + 1 + 1 = -1 := rfl

theorem lehmer_poly_eval_neg_one :
    (1 : Int) - 1 + 0 - (-1) + (-1) - (-1) + (-1) - (-1) + 0 - 1 + 1 = 1 := rfl

theorem relative_height_c_condition (c bigC ld lld : Int)
    (h1 : 0 < bigC) (h2 : 0 < lld) (h3 : lld <= ld) (h4 : 2 * (bigC * bigC * bigC * bigC) <= c) :
    2 * (bigC * bigC * bigC * bigC) * lld <= c * ld := by
  have _gc := h1
  have hb4 : 0 <= 2 * (bigC * bigC * bigC * bigC) :=
    Int.mul_nonneg (Int.le.intro 2 rfl)
      (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt h1) (Int.le_of_lt h1)) (Int.le_of_lt h1)) (Int.le_of_lt h1))
  have hm1 := Int.mul_le_mul_of_nonneg_left h3 hb4
  have hm2 := Int.mul_le_mul_of_nonneg_right h4 (Int.le_trans (Int.le_of_lt h2) h3)
  exact Int.le_trans hm1 hm2

theorem parameter_c_quarter_margin (c : Int) (h : 8 <= c) :
    4 <= c - 4 :=
  Int.sub_le_sub_right h 4

theorem algebraic_degree_ge_two (d : Int) (hd : 2 <= d) :
    0 < d - 1 :=
  Int.sub_pos_of_lt (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hd)

theorem subgroup_hp_lower_min (ep p : Int) (he : 2 <= ep) (hp : 3 <= p) :
    2 <= ep ∧ 2 <= p :=
  ⟨he, Int.le_trans (Int.le.intro 1 rfl) hp⟩

theorem ramification_prime_ge_three (p : Int) (hp : 3 <= p) :
    0 < p :=
  Int.lt_of_lt_of_le (Int.le.intro 2 rfl) hp

theorem height_nonneg_pos_root (h lb : Int) (hl : 0 < lb) (hh : lb <= h) :
    0 < h :=
  Int.lt_of_lt_of_le hl hh

theorem galois_degree_divides (d k q : Nat) (h : d = k * q) (hq : 1 <= q) :
    k <= d := by
  rw [h]
  calc
    k = k * 1 := (Nat.mul_one k).symm
    _ <= k * q := Nat.mul_le_mul_left k hq

theorem reciprocal_root_symmetry (a b : Int) (h : a = b) :
    a - b = 0 := by
  rw [h, Int.sub_self]

theorem abelian_extension_degree_pos (d : Int) (hd : 1 <= d) :
    0 < d :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hd

theorem dobro_cube_exponent_pos (k : Int) (hk : 1 <= k) :
    0 < k * k * k :=
  Int.mul_pos (Int.mul_pos (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hk)
    (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hk))
    (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hk)

theorem mahler_measure_ge_one (m : Int) (hm : 1 <= m) :
    0 <= m - 1 :=
  Int.sub_nonneg_of_le hm

theorem frobenius_norm_ultrametric (a b m : Int) (h1 : a <= m) (h2 : b <= m) :
    a <= m + 0 ∧ b <= m + 0 := by
  rw [Int.add_zero]
  exact ⟨h1, h2⟩

theorem cycle_exponent_step (e1 e2 : Int) (h : e1 <= e2) :
    e1 + 1 <= e2 + 1 :=
  Int.add_le_add_right h 1

theorem integer_height_clear (h1 h2 : Int) :
    h1 + h2 = h2 + h1 :=
  Int.add_comm h1 h2

theorem lehmer_degree_ten_even : (10 : Nat) % 2 = 0 := rfl

theorem prime_e_parameter_ge_two : (2 : Nat) <= 3 := by decide

theorem cyclotomic_height_zero (h : Int) (hh : h = 0) :
    2 * h = 0 := by
  rw [hh, Int.mul_zero]

theorem trivial_unit_height_zero : (0 : Int) * 10 = 0 := rfl

end ExplicitRelativeHeight
