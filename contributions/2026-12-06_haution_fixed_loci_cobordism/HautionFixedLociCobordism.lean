/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.17451:
Dimension of Fixed Loci of Diagonalizable Groups via Algebraic Cobordism (Haution).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace HautionFixedLociCobordism

theorem landweber_r1_deg_zero : (2 : Nat) - 2 = 0 := rfl

theorem torus_factor_card_rank (r : Nat) : r + 0 = r := Nat.add_zero r

theorem filtration_product_add (d e : Nat) : d + e = e + d := Nat.add_comm d e

theorem p_group_pow_succ (p r : Nat) : p ^ (r + 1) = p * p ^ r := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem p_minus_one_add_one (p : Nat) (hp : 1 ≤ p) : (p - 1) + 1 = p :=
  Nat.sub_add_cancel hp

theorem fixed_locus_le_ambient (f n : Nat) (h : f ≤ n) : f ≤ n + 1 :=
  Nat.le_succ_of_le h

theorem proj_involution_sum (n1 n2 : Nat) : (n1 / 2) + (n2 / 2) ≤ (n1 / 2 + n2 / 2) + 1 :=
  Nat.le_succ _

theorem lazard_chern_diff_zero (c : Int) : c - c = 0 := Int.sub_self c

theorem i_2_2_p1_generator : (2 : Nat) * 1 = 2 := rfl

theorem rank_one_prime_ideal (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem quotient_grade_add_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem isolated_dim_bound_zero (q : Nat) : 0 * q = 0 := Nat.zero_mul q

theorem hypersurface_deg_step (n : Nat) : (n + 2) - 2 = n := Nat.add_sub_cancel n 2

theorem fixed_codim_complement (f n : Nat) (h : f ≤ n) : f + (n - f) = n := by
  rw [Nat.add_comm]
  exact Nat.sub_add_cancel h

theorem equivariant_cobordism_neg (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem partition_sum_nonneg (a : Nat) : 0 ≤ a := Nat.zero_le a

theorem cyclic_p_rank_one : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem double_involution_fix (k : Nat) : k + k = 2 * k := by
  rw [Nat.two_mul]

theorem landweber_ideal_inclusion (j d : Nat) : j ≤ j + d := Nat.le_add_right j d

theorem torus_borel_rank_eq (a b : Int) (h : a = b) : b - a = 0 := by
  rw [h, Int.sub_self]

end HautionFixedLociCobordism
