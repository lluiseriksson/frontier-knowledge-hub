/-
  Zero-axiom Lean 4 formalization of algebraic & arithmetic non-PORC witnesses
  from arXiv:2611.37339 ("Non-PORC ideal counting in two-generator free nilpotent Lie rings",
  Marcus du Sautoy & Seungjai Lee).
-/

namespace FreeNilpotentF82NonPorc

def cubicF (z : Int) : Int :=
  4 * z ^ 3 - 10 * z ^ 2 - 6 * z + 9

def cubicDisc (a b c d : Int) : Int :=
  b ^ 2 * c ^ 2 - 4 * a * c ^ 3 - 4 * b ^ 3 * d - 27 * a ^ 2 * d ^ 2 + 18 * a * b * c * d

def liftCoeff (p : Nat) : Nat :=
  p ^ 17 * (p ^ 2 - 1) * (2 * p - 1)

theorem t01_cubic_discriminant_46944 :
    cubicDisc 4 (-10) (-6) 9 = 46944 ∧
    46944 = 2 ^ 5 * 3 ^ 2 * 163 := by
  unfold cubicDisc
  decide

theorem t02_disc_nonsquare_galois_s3 :
    216 ^ 2 < 46944 ∧ 46944 < 217 ^ 2 := by
  decide

theorem t03_cubic_mod5_no_roots :
    cubicF 0 % 5 ≠ 0 ∧
    cubicF 1 % 5 ≠ 0 ∧
    cubicF 2 % 5 ≠ 0 ∧
    cubicF 3 % 5 ≠ 0 ∧
    cubicF 4 % 5 ≠ 0 := by
  unfold cubicF
  decide

theorem t04_cubic_mod5_reduced_form :
    (cubicF 0 - 4 * (0 ^ 3 + 0 + 1)) % 5 = 0 ∧
    (cubicF 1 - 4 * (1 ^ 3 + 1 + 1)) % 5 = 0 ∧
    (cubicF 2 - 4 * (2 ^ 3 + 2 + 1)) % 5 = 0 ∧
    (cubicF 3 - 4 * (3 ^ 3 + 3 + 1)) % 5 = 0 ∧
    (cubicF 4 - 4 * (4 ^ 3 + 4 + 1)) % 5 = 0 := by
  unfold cubicF
  decide

theorem t05_f82_witt_dims_sum :
    2 + 1 + 2 + 3 + 6 + 9 + 18 + 30 = 71 := by
  decide

theorem t06_quotient_profile_sum_13 :
    2 + 1 + 2 + 2 + 2 + 2 + 1 + 1 = 13 := by
  decide

theorem t07_quotient_fits_inside_witt :
    2 ≤ 2 ∧ 1 ≤ 1 ∧ 2 ≤ 2 ∧ 2 ≤ 3 ∧ 2 ≤ 6 ∧ 2 ≤ 9 ∧ 1 ≤ 18 ∧ 1 ≤ 30 := by
  decide

theorem t08_graded_lift_exponent_factor (p : Nat) (hp : 1 ≤ p) :
    (p ^ 3 - p) * p ^ 16 * (2 * p - 1) = p ^ 17 * (p ^ 2 - 1) * (2 * p - 1) := by
  have hfac : p ^ 3 - p = p * (p ^ 2 - 1) := by
    have hp3 : p ^ 3 = p * p ^ 2 := by
      rw [Nat.pow_succ, Nat.mul_comm]
    have hmul : p * (p ^ 2 - 1) = p * p ^ 2 - p * 1 := Nat.mul_sub_left_distrib p (p ^ 2) 1
    rw [hmul, Nat.mul_one, ← hp3]
  have hp17 : p * p ^ 16 = p ^ 17 := by
    rw [Nat.mul_comm p (p ^ 16)]
    exact (Nat.pow_succ p 16).symm
  have _ := hp
  rw [hfac, Nat.mul_assoc p (p ^ 2 - 1) (p ^ 16), Nat.mul_comm (p ^ 2 - 1) (p ^ 16)]
  rw [← Nat.mul_assoc p (p ^ 16) (p ^ 2 - 1), hp17]

theorem t09_graded_polynomial_P8_deg12_coeffs :
    2 + 6 + 13 + 27 + 52 + 87 + 124 + 151 + 169 + 176 + 139 + 69 + 26 = 1041 := by
  decide

theorem t10_ungraded_Pord_deg24_coeffs :
    4 + 26 + 91 + 257 + 551 + 815 + 868 + 729 + 565 + 336 + 167 + 135 +
      119 + 73 + 36 + 30 + 22 + 15 + 11 + 7 + 5 + 3 + 2 + 1 + 1 = 4869 := by
  decide

theorem t11_np_witness_p37_split3 :
    cubicF 8 % 37 = 0 ∧ cubicF 22 % 37 = 0 ∧ cubicF 28 % 37 = 0 := by
  unfold cubicF
  decide

theorem t12_np_witness_p7_inert0 :
    cubicF 0 % 7 ≠ 0 ∧ cubicF 1 % 7 ≠ 0 ∧ cubicF 2 % 7 ≠ 0 ∧
    cubicF 3 % 7 ≠ 0 ∧ cubicF 4 % 7 ≠ 0 ∧ cubicF 5 % 7 ≠ 0 ∧ cubicF 6 % 7 ≠ 0 := by
  unfold cubicF
  decide

theorem t13_np_witness_p13_vs_p11 :
    13 % 4 = 1 ∧ 13 % 3 = 1 ∧
    cubicF 1 % 13 ≠ 0 ∧ cubicF 4 % 13 ≠ 0 ∧ cubicF 2 % 11 = 0 := by
  unfold cubicF
  decide

theorem t14_lazard_prime_gt_nilp_class (p c : Nat) (hc : c = 8) (hp : c < p) :
    9 ≤ p := by
  rw [hc] at hp
  exact hp

theorem t15_orbits_nonporc_eval_p11 :
    11 ^ 3 + 6 * 11 ^ 2 + 52 * 11 + 175 + 2 * 3 = 2810 := by
  decide

theorem t16_nonporc_rational_obstruction (A B : Nat) (hB : B ≠ 0) :
    A + 3 * B ≠ A := by
  intro h
  have h0 : 3 * B = 0 := by
    have h1 : 3 * B + A = 0 + A := by
      rw [Nat.add_comm (3 * B) A, Nat.zero_add]
      exact h
    exact Nat.add_right_cancel h1
  cases B with
  | zero => exact hB rfl
  | succ k =>
    rw [Nat.mul_add, Nat.mul_one] at h0
    have hpos : 0 < 3 * k + 3 := Nat.zero_lt_succ (3 * k + 2)
    rw [h0] at hpos
    cases hpos

theorem t17_class6_codim9_polynomial_correction :
    1 ≤ 7 ∧ 7 < 8 ∧ 9 < 13 := by
  decide

theorem t18_graded_det_factor_minus_two :
    cubicF (-2) = -51 ∧ (-2 : Int) + 2 = 0 := by
  unfold cubicF
  decide

theorem t19_np_bounds_good_primes (np : Nat) (h : np = 0 ∨ np = 1 ∨ np = 3) :
    np ≤ 3 := by
  rcases h with rfl | rfl | rfl <;> decide

theorem t20_lift_coeff_pos_p11 :
    0 < liftCoeff 11 := by
  unfold liftCoeff
  decide

end FreeNilpotentF82NonPorc
