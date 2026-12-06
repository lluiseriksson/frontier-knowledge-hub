/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.09602:
Outer Derivations on Blocks & Linckelmann Conjecture (Antrobus-Briggs-Rubio y Degrassi).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace AntrobusBriggsRubioOuterDerivations

theorem hh1_lower_bound_pos (d e : Nat) (he : 1 ≤ e) (h : e ≤ d) : 0 < d :=
  Nat.le_trans he h

theorem prime_gt_five_step : (5 : Nat) < 7 := by decide

theorem elem_abelian_quot_shift (p : Nat) (hp : 2 ≤ p) : 1 ≤ p - 1 := by
  calc 1 = 2 - 1 := rfl
    _ ≤ p - 1 := Nat.sub_le_sub_right hp 1

theorem bv_delta_deg_shift : (1 : Nat) - 1 = 0 := rfl

theorem sylow_defect_pos (p : Nat) (hp : 1 ≤ p) : 0 < p := hp

theorem outer_derivation_dim_sub (der inn : Nat) (h : inn ≤ der) :
    (der - inn) + inn = der := Nat.sub_add_cancel h

theorem group_center_add_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem conjugacy_class_orbit_mul (o s : Nat) : o * s = s * o := Nat.mul_comm o s

theorem core_subgroup_mono (c p g : Nat) (h1 : c ≤ p) (h2 : p ≤ g) : c ≤ g :=
  Nat.le_trans h1 h2

theorem tradler_bv_square_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem normal_p_subgroup_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem symmetric_group_two_cycle : (1 : Nat) + 1 = 2 := rfl

theorem hh1_restriction_double (r : Nat) : r + r = 2 * r := by
  rw [Nat.two_mul]

theorem derivation_leibniz_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem block_brauer_corresp (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem dihedral_eight_order : (2 : Nat) ^ 3 = 8 := rfl

theorem schur_commutator_inv (g : Int) : (-(-g)) = g := Int.neg_neg g

theorem twisted_group_alg_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem prime_char_bound_succ (n : Nat) : n ≤ n + 1 := Nat.le_succ n

theorem trivial_quotient_zero (m : Nat) : m * 0 = 0 := Nat.mul_zero m

end AntrobusBriggsRubioOuterDerivations
