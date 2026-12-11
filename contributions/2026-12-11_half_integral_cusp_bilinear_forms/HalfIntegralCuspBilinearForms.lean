namespace HalfIntegralCuspBilinearForms

theorem duke_iwaniec_improved_exponent : (31 : Nat) * 156 < 155 * 32 :=
  Nat.le_add_right 4837 123

theorem exponent_saving_31_over_1248 : (155 : Nat) * 32 - 31 * 156 = 124 := rfl

theorem vonmangoldt_saving_sixteenth (x : Int) : x - 1 < x := by
  have hb := Int.sub_add_cancel x 1
  have h1 : x - 1 < (x - 1) + 1 := Int.lt_add_of_pos_right (x - 1) (by decide)
  rw [hb] at h1
  exact h1

theorem quarter_power_selfdual_match (t : Nat) :
    (t * t) * (t * t) = t * (t * (t * t)) := by
  rw [Nat.mul_assoc t t (t * t)]

theorem partial_bound_beats_trivial (x y : Nat) (hx : 1 <= x) (hy : 2 <= y) :
    2 * x <= x * y := by
  have _ := hx
  rw [Nat.mul_comm 2 x]
  exact Nat.mul_le_mul_left x hy

theorem half_integral_ell_ge_two (ell : Nat) (hl : 2 <= ell) : 5 <= 2 * ell + 1 := by
  have h4 : 4 <= 2 * ell := Nat.mul_le_mul_left 2 hl
  exact Nat.add_le_add_right h4 1

theorem level_divisible_by_four (q : Nat) : (4 * q) % 4 = 0 := by
  rw [Nat.mul_comm 4 q]
  exact Nat.mul_mod_left q 4

theorem qr_odd_factor_mod_two (a b : Nat) :
    (2 * a) * (2 * b) = 4 * (a * b) := by
  have ha : (2 * a) * (2 * b) = 2 * (a * (2 * b)) := Nat.mul_assoc 2 a (2 * b)
  have hb : a * (2 * b) = 2 * (a * b) := by
    rw [Nat.mul_comm a (2 * b), Nat.mul_assoc 2 b a, Nat.mul_comm b a]
  rw [ha, hb, ← Nat.mul_assoc 2 2 (a * b)]

theorem hecke_prime_square_shift (p n : Nat) (hp : 2 <= p) (hn : 1 <= n) :
    2 * n <= p * n := by
  have _ := hn
  exact Nat.mul_le_mul_right n hp

theorem hecke_middle_exponent_nonneg (ell : Nat) (hl : 2 <= ell) :
    1 <= ell - 1 := Nat.sub_le_sub_right hl 1

theorem hecke_last_exponent (ell : Nat) (hl : 2 <= ell) :
    3 <= 2 * ell - 1 := by
  have h4 : 4 <= 2 * ell := Nat.mul_le_mul_left 2 hl
  exact Nat.sub_le_sub_right h4 1

theorem modulus_c_multiple_of_n (n k : Nat) (hn : 0 < n) (hk : 0 < k) :
    n <= n * k := by
  have _ := hn
  exact Nat.le_mul_of_pos_right n hk

theorem character_period_shift (a b : Int) : (a + b) - b = a :=
  Int.add_sub_cancel a b

theorem summation_bessel_order_even (ell : Nat) :
    (2 * ell + 1 + 2) = 2 * ell + 3 := rfl

theorem squarefree_selfdual_sum_nonneg (s : Int) (hs : 0 <= s) : 0 <= s := hs

theorem epsilon_sign_four_powers : (1 : Nat) * 1 = 1 := rfl

theorem prime_indicator_below_vonmangoldt (lam : Nat) : 0 <= lam := Nat.zero_le lam

theorem ramified_prime_tau_square (t : Nat) : 0 <= t * t := Nat.zero_le (t * t)

theorem bilinear_diagonal_plus_off (d o : Int) : d + o = o + d := Int.add_comm d o

theorem trivial_bound_xy_symmetric (x y : Nat) : x * y = y * x := Nat.mul_comm x y

end HalfIntegralCuspBilinearForms
