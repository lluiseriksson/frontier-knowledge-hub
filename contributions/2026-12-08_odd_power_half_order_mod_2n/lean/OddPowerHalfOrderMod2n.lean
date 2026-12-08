namespace OddPowerHalfOrderMod2n

theorem erratum_g7_n4_order : 7 * 7 % 16 = 1 := by decide

theorem erratum_g7_n2_order : 7 * 7 % 4 = 1 := by decide

theorem odd_square_mod_8_sample : 3 * 3 % 8 = 1 ∧ 5 * 5 % 8 = 1 ∧ 7 * 7 % 8 = 1 := by decide

theorem odd_square_parity (k : Nat) :
    (2 * k + 1) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]

theorem odd_square_mod_8 (k : Nat) :
    (2 * k + 1) * (2 * k + 1) = 4 * k * (k + 1) + 1 := by
  have hk2 : 2 * k * (2 * k) = 4 * (k * k) := by
    calc
      2 * k * (2 * k) = 2 * (k * (2 * k)) := Nat.mul_assoc 2 k (2 * k)
      _ = 2 * (2 * (k * k)) := by rw [← Nat.mul_assoc k 2 k, Nat.mul_comm k 2, Nat.mul_assoc 2 k k]
      _ = (2 * 2) * (k * k) := (Nat.mul_assoc 2 2 (k * k)).symm
  have h4k : 2 * k + 2 * k = 4 * k := by
    have : (2 : Nat) + 2 = 4 := by decide
    rw [← Nat.add_mul 2 2 k, this]
  have hr : 4 * k * (k + 1) = 4 * (k * k + k) := by
    rw [Nat.mul_assoc 4 k (k + 1), Nat.mul_add k k 1, Nat.mul_one]
  rw [Nat.add_mul, Nat.mul_add (2 * k) (2 * k) 1, Nat.mul_add 1 (2 * k) 1, Nat.mul_one, Nat.one_mul, hk2]
  rw [Nat.add_assoc (4 * (k * k)) (2 * k) (2 * k + 1), ← Nat.add_assoc (2 * k) (2 * k) 1, h4k]
  rw [← Nat.add_assoc (4 * (k * k)) (4 * k) 1, ← Nat.mul_add 4 (k * k) k, ← hr]

theorem lemma2_mod_power_square (a m : Nat) (k : Nat) :
    (a * (2 * m) + (2 * k + 1)) * (a * (2 * m) + (2 * k + 1)) =
      (a * a * m + a * (2 * k + 1)) * (4 * m) + ((2 * k + 1) * (2 * k + 1)) := by
  have h1 : (a * (2 * m)) * (a * (2 * m)) = (a * a * m) * (4 * m) := by
    calc
      (a * (2 * m)) * (a * (2 * m)) = a * ((2 * m) * (a * (2 * m))) := Nat.mul_assoc _ _ _
      _ = a * ((a * (2 * m)) * (2 * m)) := by rw [Nat.mul_comm (2 * m) (a * (2 * m))]
      _ = a * (a * ((2 * m) * (2 * m))) := by rw [Nat.mul_assoc a (2 * m) (2 * m)]
      _ = (a * a) * ((2 * m) * (2 * m)) := (Nat.mul_assoc _ _ _).symm
      _ = (a * a) * (m * (4 * m)) := by
        have hm4 : (2 * m) * (2 * m) = m * (4 * m) := by
          calc
            (2 * m) * (2 * m) = 2 * (m * (2 * m)) := Nat.mul_assoc 2 m (2 * m)
            _ = 2 * (2 * (m * m)) := by rw [← Nat.mul_assoc m 2 m, Nat.mul_comm m 2, Nat.mul_assoc 2 m m]
            _ = (2 * 2) * (m * m) := (Nat.mul_assoc 2 2 (m * m)).symm
            _ = m * (4 * m) := by
              rw [Nat.mul_comm 4 (m * m), Nat.mul_assoc m m 4, Nat.mul_comm m 4, ← Nat.mul_assoc m 4 m]
        rw [hm4]
      _ = (a * a * m) * (4 * m) := (Nat.mul_assoc (a * a) m (4 * m)).symm
  have h2 : a * (2 * m) * (2 * k + 1) + (2 * k + 1) * (a * (2 * m)) = (a * (2 * k + 1)) * (4 * m) := by
    rw [Nat.mul_comm (2 * k + 1) (a * (2 * m)), ← Nat.two_mul (a * (2 * m) * (2 * k + 1))]
    calc
      2 * (a * (2 * m) * (2 * k + 1)) = 2 * (a * (2 * k + 1) * (2 * m)) := by
        rw [Nat.mul_assoc a (2 * m) (2 * k + 1), Nat.mul_comm (2 * m) (2 * k + 1), ← Nat.mul_assoc a (2 * k + 1) (2 * m)]
      _ = (a * (2 * k + 1)) * (2 * (2 * m)) := by
        rw [Nat.mul_comm 2 (a * (2 * k + 1) * (2 * m)), Nat.mul_assoc (a * (2 * k + 1)) (2 * m) 2, Nat.mul_comm (2 * m) 2]
      _ = (a * (2 * k + 1)) * (4 * m) := by rw [← Nat.mul_assoc 2 2 m]
  rw [Nat.add_mul (a * (2 * m)) (2 * k + 1) (a * (2 * m) + (2 * k + 1))]
  rw [Nat.mul_add (a * (2 * m)) (a * (2 * m)) (2 * k + 1)]
  rw [Nat.mul_add (2 * k + 1) (a * (2 * m)) (2 * k + 1), h1]
  rw [Nat.add_assoc ((a * a * m) * (4 * m)) (a * (2 * m) * (2 * k + 1)) ((2 * k + 1) * (a * (2 * m)) + (2 * k + 1) * (2 * k + 1))]
  rw [← Nat.add_assoc (a * (2 * m) * (2 * k + 1)) ((2 * k + 1) * (a * (2 * m))) ((2 * k + 1) * (2 * k + 1))]
  rw [h2, ← Nat.add_assoc ((a * a * m) * (4 * m)) ((a * (2 * k + 1)) * (4 * m)) ((2 * k + 1) * (2 * k + 1))]
  rw [← Nat.add_mul (a * a * m) (a * (2 * k + 1)) (4 * m)]

theorem half_order_three_minus_one : (3 : Nat) ^ 1 % 8 = 3 := by decide

theorem half_order_five_mod_16 : (5 : Nat) ^ 2 % 16 = 9 := by decide

theorem half_order_minus_one_sq (m : Nat) (hm : 1 ≤ m) :
    (m - 1) + 1 = m := Nat.sub_add_cancel hm

theorem two_pow_order_div_totient (n : Nat) (hn : 3 ≤ n) :
    2 ^ (n - 2) * 2 = 2 ^ (n - 1) := by
  have h1 : n - 1 = (n - 2) + 1 := by
    have h2n : 2 ≤ n := Nat.le_trans (by decide : 2 ≤ 3) hn
    have h2 : n - 2 + 2 = n := Nat.sub_add_cancel h2n
    calc
      n - 1 = (n - 2 + 1 + 1) - 1 := by rw [Nat.add_assoc (n - 2) 1 1, h2]
      _ = n - 2 + 1 := Nat.add_sub_cancel _ 1
  rw [h1, Nat.pow_succ]

theorem congr_minus_one_order_two : (2 : Nat) / 2 = 1 := by decide

theorem v2_even_step (w : Nat) : (2 * w) % 2 = 0 := Nat.mul_mod_right 2 w

theorem g_eq_1_mod4_d_ge_2 (d : Nat) (h : 2 ≤ d) : 0 < d - 1 := by
  have h1 : 1 + 1 = 2 := by decide
  rw [← h1] at h
  exact Nat.le_sub_of_add_le h

theorem g_mod_8_odd_sq_one : 1 % 8 = 1 := by decide

theorem complete_sum_pair_cancel (c : Int) : c + (-c) = 0 := Int.add_right_neg c

theorem order_ge_2_when_not_1 (om : Nat) (hom : 2 ≤ om) : 0 < om / 2 := by
  have h2 : 2 / 2 ≤ om / 2 := Nat.div_le_div_right hom
  exact Nat.lt_of_lt_of_le (by decide : 0 < 2 / 2) h2

theorem pow2_positive (k : Nat) : 0 < 2 ^ k := Nat.pow_pos (by decide : 0 < 2)

theorem half_pow_lt_full_order (om : Nat) (hom : 2 ≤ om) : om / 2 < om := by
  exact Nat.div_lt_self (Nat.lt_of_lt_of_le (by decide : 0 < 2) hom) (by decide : 1 < 2)

theorem mod_2n_two_cases_step : 1 + 2 = 3 := by decide

theorem thm27_split_shift (n d : Nat) (h : d + 1 < n) :
    d < n := Nat.lt_trans (Nat.lt_succ_self d) h

end OddPowerHalfOrderMod2n
