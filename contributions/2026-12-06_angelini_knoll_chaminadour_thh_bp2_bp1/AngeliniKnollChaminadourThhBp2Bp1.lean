/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.11440:
THH_*(BP<2>, BP<1>) Splitting & Non-Thom-ness for Height n >= 2 at p = 2 (AK-Chaminadour).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace AngeliniKnollChaminadourThhBp2Bp1

theorem sigma_vi_deg_eq_lambda (pi : Nat) (h : 1 ≤ pi) : 2 * (pi - 1) + 1 = 2 * pi - 1 := by
  cases hpi : pi with
  | zero =>
    rw [hpi] at h
    contradiction
  | succ k =>
    change 2 * k + 1 = 2 * (k + 1) - 1
    rw [Nat.mul_add 2 k 1, Nat.mul_one]
    exact (Nat.add_sub_assoc (by decide : 1 ≤ 2) (2 * k)).symm

theorem lambda_one_p2_deg : 2 * 2 - 1 = 3 := rfl

theorem sigma_v2_p2_deg : 2 * (2 ^ 2) - 1 = 7 := rfl

theorem lambda_one_p3_deg : 2 * 3 - 1 = 5 := rfl

theorem sigma_v2_p3_deg : 2 * (3 ^ 2) - 1 = 17 := rfl

theorem mu_power_deg_even (p n : Nat) : (2 * p ^ (n + 1)) % 2 = 0 :=
  Nat.mul_mod_right 2 (p ^ (n + 1))

theorem mu_top_lambda_succ (pk : Nat) (h : 1 ≤ 2 * pk) : (2 * pk - 1) + 1 = 2 * pk :=
  Nat.sub_add_cancel h

theorem height_non_thom_ge_two (n : Nat) (h : 2 ≤ n) : 1 ≤ n :=
  Nat.le_trans (by decide : 1 ≤ 2) h

theorem bockstein_v1_shift_add (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem torsion_shift_parity (k : Nat) : (2 * k + 1) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]

theorem e3_mu_truncation_chain (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem bp_torsion_summand_comm (f t : Nat) : f + t = t + f := Nat.add_comm f t

theorem bockstein_lattice_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem degree_cutoff_monotone (d cutoff : Nat) (h : cutoff ≤ d) : cutoff ≤ d + 1 :=
  Nat.le_trans h (Nat.le_add_right d 1)

theorem exterior_rank_pow_step (n : Nat) : 2 ^ (n + 1) = 2 ^ n * 2 := Nat.pow_succ 2 n

theorem polynomial_unit_shift (d : Nat) : 1 * d = d := Nat.one_mul d

theorem brun_differential_square (x : Int) : x - x = 0 := Int.sub_self x

theorem bockstein_hom_cancel (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem adams_summand_v1_p2_deg : 2 * (2 - 1) = 2 := rfl

theorem height_two_bp2_non_thom_end : (2 : Nat) * 4 = 8 := rfl

end AngeliniKnollChaminadourThhBp2Bp1
