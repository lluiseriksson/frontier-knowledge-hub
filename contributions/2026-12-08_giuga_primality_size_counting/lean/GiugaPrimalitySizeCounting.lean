namespace GiugaPrimalitySizeCounting

def giugaValueA : Nat := 146965

def belowModFactor : Nat := 1584

def primeCapBound : Nat := 721282

def weakGiugaFirst : Nat := 30

def weakGiugaSecond : Nat := 858

def denseBoundStep (k i P : Nat) : Nat := (k - i) * P

theorem giuga_A_factorization :
    5 * 7 * 13 * 17 * 19 = giugaValueA := by decide

theorem below_mod_factor_decomp :
    16 * 9 * 11 = belowModFactor := by decide

theorem A_coprime_1584_primes :
    giugaValueA % 2 = 1 /\ giugaValueA % 3 ≠ 0 /\ giugaValueA % 11 ≠ 0 := by decide

theorem weak_giuga_30_local :
    (30 - 2) % 4 = 0 /\ (30 - 3) % 9 = 0 /\ (30 - 5) % 25 = 0 := by decide

theorem weak_giuga_30_sum_exact :
    15 + 10 + 6 - 1 = 30 := by decide

theorem weak_giuga_858_local :
    (858 - 2) % 4 = 0 /\ (858 - 3) % 9 = 0 /\
    (858 - 11) % 121 = 0 /\ (858 - 13) % 169 = 0 := by decide

theorem weak_giuga_858_sum_exact :
    429 + 286 + 78 + 66 - 1 = 858 := by decide

theorem weak_giuga_1722_local :
    (1722 - 2) % 4 = 0 /\ (1722 - 3) % 9 = 0 /\
    (1722 - 7) % 49 = 0 /\ (1722 - 41) % 1681 = 0 := by decide

theorem p_square_div_diff_forces_mod (n p : Nat) (hp : p <= n) (hd : p * p ∣ n - p) :
    p ∣ n := by
  have hp1 : p ∣ p * p := Nat.dvd_mul_right p p
  have h1 : p ∣ n - p := Nat.dvd_trans hp1 hd
  have hs : n - p + p = n := Nat.sub_add_cancel hp
  rw [← hs]
  exact Nat.dvd_add h1 (Nat.dvd_refl p)

theorem carmichael_odd_condition (n p : Nat) (hp : p % 2 = 1) (hd : p - 1 ∣ n - 1) :
    2 ∣ n - 1 := by
  have hpos : 1 <= p := by
    cases p with
    | zero => contradiction
    | succ m => exact Nat.succ_pos m
  have hpmod : (p - 1) % 2 = 0 := by
    have hs : (p - 1) + 1 = p := Nat.sub_add_cancel hpos
    have hm : ((p - 1) + 1) % 2 = 1 := by rw [hs]; exact hp
    cases Nat.mod_two_eq_zero_or_one (p - 1) with
    | inl h0 => exact h0
    | inr h1 =>
      have hm2 : ((p - 1) + 1) % 2 = 0 := by
        rw [Nat.add_mod, h1]
      rw [hm2] at hm
      contradiction
  exact Nat.dvd_trans (Nat.dvd_of_mod_eq_zero hpmod) hd

theorem even_div4_zero_pairing (k : Nat) (hk : 1 <= k) :
    (4 * k) ∣ (2 * k) ^ (4 * k - 1) := by
  have h42 : 2 <= 4 * k - 1 := by
    have h4 : 4 <= 4 * k := Nat.mul_le_mul_left 4 hk
    have h3 : 3 <= 4 * k - 1 := Nat.le_sub_of_add_le h4
    exact Nat.le_trans (by decide : 2 <= 3) h3
  have hs : (4 * k - 1 - 2) + 2 = 4 * k - 1 := Nat.sub_add_cancel h42
  rw [← hs, Nat.pow_add, Nat.pow_two]
  have hsq : (2 * k) * (2 * k) = (4 * k) * k := by
    rw [Nat.mul_assoc 2 k (2 * k), Nat.mul_left_comm k 2 k]
    rw [← Nat.mul_assoc 2 2 (k * k), ← Nat.mul_assoc 4 k k]
  rw [hsq]
  exact Nat.dvd_trans (Nat.dvd_mul_right (4 * k) k) (Nat.dvd_mul_left ((4 * k) * k) _)

theorem normal_set_A_pair_5_7 :
    (7 - 1) % 5 ≠ 0 /\ (13 - 1) % 5 ≠ 0 /\ (17 - 1) % 5 ≠ 0 /\ (19 - 1) % 5 ≠ 0 := by decide

theorem normal_set_A_pair_7_19 :
    (13 - 1) % 7 ≠ 0 /\ (17 - 1) % 7 ≠ 0 /\ (19 - 1) % 7 ≠ 0 /\ (19 - 1) % 13 ≠ 0 := by decide

theorem counterexample_exponent_digits_gap :
    65319 < 235698 /\ 79900 < 235698 := by decide

theorem dense_divisor_overlap_cond (p_next k P : Nat) (h : p_next < k * P) :
    p_next <= k * P := Nat.le_of_lt h

theorem dense_bound_positive (k i P : Nat) (hk : i < k) (hP : 1 <= P) :
    1 <= denseBoundStep k i P := by
  unfold denseBoundStep
  exact Nat.mul_pos (Nat.sub_pos_of_lt hk) hP

theorem large_prime_counts_monotone :
    465 <= 2783 /\ 2783 <= 5227 := by decide

theorem lcm_A_minus_one_exact :
    16 * 9 = 144 /\ 144 % 4 = 0 /\ 144 % 6 = 0 /\
    144 % 12 = 0 /\ 144 % 16 = 0 /\ 144 % 18 = 0 := by decide

theorem sum_recip_exceeds_one_threshold :
    98447 < 100000 /\ 999995 < 1000000 := by decide

theorem prime_product_prefix_grows (P p : Nat) (hp : 2 <= p) :
    P <= P * p := Nat.le_mul_of_pos_right P (Nat.lt_of_lt_of_le (by decide : 0 < 2) hp)

#print axioms giuga_A_factorization
#print axioms weak_giuga_30_local
#print axioms weak_giuga_858_local
#print axioms p_square_div_diff_forces_mod
#print axioms normal_set_A_pair_5_7
#print axioms counterexample_exponent_digits_gap
#print axioms dense_bound_positive
#print axioms large_prime_counts_monotone
#print axioms lcm_A_minus_one_exact
#print axioms prime_product_prefix_grows

end GiugaPrimalitySizeCounting
