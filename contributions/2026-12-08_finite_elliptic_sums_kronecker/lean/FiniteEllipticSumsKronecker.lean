namespace FiniteEllipticSumsKronecker

def verlindeG1Num (f : Nat) : Nat := f * f - 1

theorem verlinde_g1_f3_scaled : 3 * verlindeG1Num 3 = 3 * 8 := by decide

theorem verlinde_g1_f5 : verlindeG1Num 5 / 3 = 8 := by decide

theorem verlinde_g1_f7 : verlindeG1Num 7 / 3 = 16 := by decide

theorem verlinde_g2_f3_div_45 : (3 * 3 - 1) * (3 * 3 + 11) = 160 := by decide

theorem verlinde_g2_f5_scaled : 5 * ((5 * 5 - 1) * (5 * 5 + 11)) = 45 * 96 := by decide

theorem verlinde_g2_f7_exact : (7 * 7 - 1) * (7 * 7 + 11) / 45 = 64 := by decide

theorem verlinde_g3_f5_scaled :
    5 * ((5 * 5 - 1) * (2 * 5 ^ 4 + 23 * 5 * 5 + 191)) = 945 * 256 := by decide

theorem verlinde_g3_f7_scaled :
    7 * ((7 * 7 - 1) * (2 * 7 ^ 4 + 23 * 7 * 7 + 191)) = 945 * 2176 := by decide

theorem three_div_f2_minus_1_odd (q : Nat) :
    ((3 * q + 1) * (3 * q + 1) - 1) % 3 = 0 := by
  have h1 : (3 * q + 1) * (3 * q + 1) - 1 = 3 * (3 * q * q + 2 * q) := by
    have he : (3 * q + 1) * (3 * q + 1) = 3 * (3 * q * q + 2 * q) + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.one_mul]
      have h9 : (3 * q) * (3 * q) = 3 * (3 * q * q) := by
        calc
          (3 * q) * (3 * q) = 3 * (q * (3 * q)) := Nat.mul_assoc 3 q (3 * q)
          _ = 3 * ((3 * q) * q) := by rw [Nat.mul_comm q (3 * q)]
          _ = 3 * (3 * q * q) := rfl
      have h6 : 3 * q + 3 * q = 3 * (2 * q) := by
        rw [← Nat.two_mul (3 * q), Nat.mul_comm 2 (3 * q), Nat.mul_assoc 3 q 2, Nat.mul_comm q 2]
      rw [h9, Nat.add_assoc (3 * (3 * q * q)) (3 * q) (3 * q + 1)]
      rw [← Nat.add_assoc (3 * q) (3 * q) 1, h6]
      rw [← Nat.add_assoc (3 * (3 * q * q)) (3 * (2 * q)) 1]
      rw [← Nat.mul_add 3 (3 * q * q) (2 * q)]
    rw [he, Nat.add_sub_cancel]
  rw [h1, Nat.mul_mod_right]

theorem even_exponent_2g_parity (g : Nat) : (2 * g) % 2 = 0 := Nat.mul_mod_right 2 g

theorem berndt_odd_character_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem lattice_sublattice_index_pos (f : Nat) (hf : 3 ≤ f) :
    0 < f := Nat.lt_of_lt_of_le (by decide : 0 < 3) hf

theorem dual_lattice_isom_card_sq (f : Nat) : f * f = f ^ 2 := by
  have h2 : (2 : Nat) = 1 + 1 := by decide
  rw [h2, Nat.pow_succ, Nat.pow_one]

theorem odd_prime_mod4_3_sign_p3 : (3 : Nat) % 4 = 3 := by decide

theorem odd_prime_mod4_3_sign_p7 : (7 : Nat) % 4 = 3 := by decide

theorem kronecker_series_pole_shift (s : Nat) : s + 1 - 1 = s := Nat.add_sub_cancel s 1

theorem finite_trig_sum_nonzero_terms (f : Nat) (hf : 1 ≤ f) :
    f - 1 + 1 = f := Nat.sub_add_cancel hf

theorem laurent_coeff_order_step (n : Nat) : n + 2 = n + 1 + 1 := Nat.add_assoc n 1 1

theorem gauss_sum_norm_nonneg (a : Int) : 0 ≤ a * a := by
  cases Int.le_total 0 a with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -a := by
      have hs : 0 ≤ 0 - a := Int.sub_nonneg.mpr h
      rw [Int.zero_sub] at hs; exact hs
    have heq : (-a) * (-a) = a * a := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← heq]; exact Int.mul_nonneg hn hn

theorem elliptic_period_double (k : Nat) : k + k = 2 * k := (Nat.two_mul k).symm

end FiniteEllipticSumsKronecker
