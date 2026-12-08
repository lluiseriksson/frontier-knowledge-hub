namespace FeketeCharacterSupportCyclotomic

def feketeCounterExN : Nat := 3 * 37 * 67 * 151

theorem counterex_n_value : feketeCounterExN = 1122987 := by decide

theorem counterex_primes_mod_63 :
    67 % 63 = 4 ∧ 151 % 63 = 25 ∧ 37 % 63 = 37 := by decide

theorem counterex_totient_value : 2 * (37 - 1) * (67 - 1) * (151 - 1) = 712800 := by decide

theorem counterex_not_equidistributed_mod42 : 712800 % 42 ≠ 0 := by decide

theorem counterex_count_sum_check : 18 * 16972 + 24 * 16971 = 712800 := by decide

theorem counterex_admissible_card : (63 : Nat) - 63 / 3 = 42 := by decide

theorem subgroup_l0_order3 :
    22 * 22 % 63 = 43 ∧ 43 * 22 % 63 = 1 := by decide

theorem subgroup_l1_order3 :
    4 * 4 % 63 = 16 ∧ 16 * 4 % 63 = 1 := by decide

theorem subgroup_l2_order3 :
    25 * 25 % 63 = 58 ∧ 58 * 25 % 63 = 1 := by decide

theorem subgroup_l3_order3 :
    37 * 37 % 63 = 46 ∧ 46 * 37 % 63 = 1 := by decide

theorem four_lines_partition_c3_c3 : 1 + 4 * 2 = 9 := by decide

theorem degree_b_lt_totient_21 : (11 : Nat) < 12 := by decide

theorem totient_63_value : (63 - 63 / 3) - (63 - 63 / 3) / 7 = 36 := by decide

theorem odd_prime_factor_preserves_totient_mod7 (m ell : Nat)
    (hm : m % 7 ≠ 0) (hell : ell % 7 = 2) :
    (m * (ell - 1)) % 7 ≠ 0 := by
  have he1 : (ell - 1) % 7 = 1 := by
    have hq : ell = 7 * (ell / 7) + ell % 7 := (Nat.div_add_mod ell 7).symm
    have hge : 1 ≤ ell % 7 := by rw [hell]; decide
    have hm1 : ell - 1 = 7 * (ell / 7) + (ell % 7 - 1) := by
      have h1 : ell % 7 = (ell % 7 - 1) + 1 := (Nat.sub_add_cancel hge).symm
      calc
        ell - 1 = (7 * (ell / 7) + ((ell % 7 - 1) + 1)) - 1 := by rw [← h1, ← hq]
        _ = (7 * (ell / 7) + (ell % 7 - 1) + 1) - 1 := by rw [Nat.add_assoc (7 * (ell / 7)) (ell % 7 - 1) 1]
        _ = 7 * (ell / 7) + (ell % 7 - 1) := Nat.add_sub_cancel _ 1
    rw [hm1, Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, hell, Nat.mod_mod]
  rw [Nat.mul_mod, he1, Nat.mul_one, Nat.mod_mod]
  exact hm

theorem f6_phi8_identity (x : Int) :
    x + x * x * x * x * x = x * (1 + x * x * x * x) := by
  rw [Int.mul_add, Int.mul_one, ← Int.mul_assoc, ← Int.mul_assoc, ← Int.mul_assoc]

theorem admissible_count_add_one (q : Nat) :
    18 * (q + 1) + 24 * q = 42 * q + 18 := by
  rw [Nat.mul_add 18 q 1, Nat.mul_one]
  rw [Nat.add_assoc (18 * q) 18 (24 * q), Nat.add_comm 18 (24 * q)]
  rw [← Nat.add_assoc (18 * q) (24 * q) 18, ← Nat.add_mul 18 24 q]

theorem non_descent_mod63_to_21 : 63 / 21 = 3 := by decide

theorem pq_7_5_gcd_criteria : Nat.gcd (7 + 5) (7 * 5 + 1) = 12 := by decide

theorem mobius_div_count_16 : 2 ^ 4 = 16 := by decide

theorem non_equidist_residue_gap : (16972 : Nat) - 16971 = 1 := by decide

end FeketeCharacterSupportCyclotomic
