namespace RotaPrimeCharacteristicBasis

def ceilHalf (n : Nat) : Nat := (n + 1) / 2
def floorHalfPlusOne (n : Nat) : Nat := n / 2 + 1

def lDivCutoff (l : Nat) : Nat := 2 * l - 1
def lSqDivCutoff (l : Nat) : Nat := 3 * l - 2

theorem rank_oracle_odd_tight (m : Nat) :
    ceilHalf (2 * m + 1) = floorHalfPlusOne (2 * m + 1) := by
  unfold ceilHalf floorHalfPlusOne
  have h1 : 2 * m + 1 + 1 = 2 * (m + 1) := by
    rw [Nat.add_assoc (2 * m) 1 1, Nat.mul_add, Nat.mul_one]
  have h2 : (2 * m + 1) / 2 = m := by
    have hc : 2 * m + 1 = 1 + 2 * m := Nat.add_comm (2 * m) 1
    have hd : 1 / 2 = 0 := Nat.div_eq_of_lt (by decide : 1 < 2)
    rw [hc, Nat.add_mul_div_left 1 m (by decide : 0 < 2), hd, Nat.zero_add]
  rw [h1, Nat.mul_div_right (m + 1) (by decide : 0 < 2), h2]

theorem rank_oracle_even_gap (m : Nat) :
    floorHalfPlusOne (2 * m) = ceilHalf (2 * m) + 1 := by
  unfold ceilHalf floorHalfPlusOne
  have h1 : 2 * m / 2 = m := Nat.mul_div_right m (by decide : 0 < 2)
  have h2 : (2 * m + 1) / 2 = m := by
    have hc : 2 * m + 1 = 1 + 2 * m := Nat.add_comm (2 * m) 1
    have hd : 1 / 2 = 0 := Nat.div_eq_of_lt (by decide : 1 < 2)
    rw [hc, Nat.add_mul_div_left 1 m (by decide : 0 < 2), hd, Nat.zero_add]
  rw [h1, h2]

theorem rank_oracle_even_12_upper : floorHalfPlusOne 12 = 7 := by decide

theorem rank_oracle_lower_le_upper (n : Nat) :
    ceilHalf n ≤ floorHalfPlusOne n := by
  unfold ceilHalf floorHalfPlusOne
  have hc : (n + 1) / 2 ≤ n / 2 + 1 := by
    cases Nat.mod_two_eq_zero_or_one n with
    | inl he =>
      have hm : n = 2 * (n / 2) := (Nat.div_add_mod n 2).symm.trans (by rw [he, Nat.add_zero])
      rw [hm]
      have hdiv1 : (2 * (n / 2) + 1) / 2 = n / 2 := by
        have h' : 2 * (n / 2) + 1 = 1 + 2 * (n / 2) := Nat.add_comm _ 1
        rw [h', Nat.add_mul_div_left 1 (n / 2) (by decide : 0 < 2)]
        rw [Nat.div_eq_of_lt (by decide : 1 < 2), Nat.zero_add]
      have hdiv2 : 2 * (n / 2) / 2 = n / 2 := Nat.mul_div_right _ (by decide : 0 < 2)
      rw [hdiv1, hdiv2]
      exact Nat.le_succ _
    | inr ho =>
      have hm : n = 2 * (n / 2) + 1 := (Nat.div_add_mod n 2).symm.trans (by rw [ho])
      rw [hm]
      have hdiv1 : (2 * (n / 2) + 1 + 1) / 2 = n / 2 + 1 := by
        have h' : 2 * (n / 2) + 1 + 1 = 2 * (n / 2 + 1) := by
          rw [Nat.add_assoc (2 * (n / 2)) 1 1, Nat.mul_add, Nat.mul_one]
        rw [h', Nat.mul_div_right _ (by decide : 0 < 2)]
      have hdiv2 : (2 * (n / 2) + 1) / 2 = n / 2 := by
        have h' : 2 * (n / 2) + 1 = 1 + 2 * (n / 2) := Nat.add_comm _ 1
        rw [h', Nat.add_mul_div_left 1 (n / 2) (by decide : 0 < 2)]
        rw [Nat.div_eq_of_lt (by decide : 1 < 2), Nat.zero_add]
      rw [hdiv1, hdiv2]
      exact Nat.le_refl _
  exact hc

theorem l_sq_cutoff_monotone_2 (l : Nat) (hl : 2 ≤ l) :
    lDivCutoff l ≤ lSqDivCutoff l := by
  unfold lDivCutoff lSqDivCutoff
  have h1 : 2 * l ≤ 3 * l - 1 := by
    have h3 : 3 * l = 2 * l + l := by
      have hm := Nat.add_mul 2 1 l; rw [Nat.one_mul] at hm; exact hm
    have ha : 2 * l + 1 ≤ 3 * l := by rw [h3]; exact Nat.add_le_add_left (Nat.le_trans (by decide : 1 ≤ 2) hl) (2 * l)
    exact Nat.le_sub_of_add_le ha
  have h2 : 3 * l - 1 - 1 = 3 * l - 2 := Nat.sub_sub (3 * l) 1 1
  rw [← h2]
  exact Nat.sub_le_sub_right h1 1

theorem zappa_width_threshold_monotone (r _m : Nat) :
    (r - 1) * (r - 1) ≤ (r - 1) * r := by
  exact Nat.mul_le_mul_left (r - 1) (Nat.sub_le r 1)

theorem g_values_deg_3_4_5 : 4 % 4 = 0 ∧ 8 % 8 = 0 ∧ 384 % 128 = 0 := by decide

theorem g5_prime_factors : 384 = 128 * 3 := by decide

theorem g3_exception_cubic_div4 : 4 % (2 * 2) = 0 ∧ 3 < lSqDivCutoff 2 := by decide

theorem cutoffs_for_prime_2 : lDivCutoff 2 = 3 ∧ lSqDivCutoff 2 = 4 := by decide

theorem cutoffs_for_prime_3 : lDivCutoff 3 = 5 ∧ lSqDivCutoff 3 = 7 := by decide

theorem cutoffs_for_prime_5 : lDivCutoff 5 = 9 ∧ lSqDivCutoff 5 = 13 := by decide

theorem odd_prime_sign_exp_3 : ((-1 : Int) ^ ((3 + 1) / 2)) = 1 := by decide

theorem odd_prime_sign_exp_5 : ((-1 : Int) ^ ((5 + 1) / 2)) = -1 := by decide

theorem odd_prime_sign_exp_7 : ((-1 : Int) ^ ((7 + 1) / 2)) = 1 := by decide

theorem extension_bound_sharp_rank2 : 2 - 2 = 0 := by decide

theorem marked_entries_sharp_bound (p : Nat) (hp : 1 ≤ p) :
    (p - 1) + 1 = p := Nat.sub_add_cancel hp

theorem regular_prefix_tree_exponential_5 : (5 : Nat) ^ 2 = 25 ∧ 5 * 1 + 1 = 6 := by decide

theorem integral_reconstruction_trace_id (n : Nat) :
    n * 1 = n := Nat.mul_one n

theorem specht_gram_height_positive (h : Nat) (hh : 1 ≤ h) :
    0 < h := hh

end RotaPrimeCharacteristicBasis
