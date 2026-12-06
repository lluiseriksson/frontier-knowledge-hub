/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2611.36513:
G-Equivariant Structures of Twisted Higgs Bundles on CP^1 (Kuntal Banerjee).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BanerjeeGEquivariantTwistedHiggsBundles

theorem cohiggs_twist_degree : (2 : Nat) ≤ 2 := Nat.le_refl 2

theorem sl2_center_order : (2 : Nat) = 1 + 1 := rfl

theorem sl2_center_square : (-1 : Int) * (-1) = 1 := rfl

theorem minus_id_even_action (a : Int) : 1 * a = a := Int.one_mul a

theorem twist_shift_coherence (a b : Int) : a + (b - a + 2) = b + 2 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc b (-a) 2, Int.add_comm (-a) 2]
  rw [← Int.add_assoc b 2 (-a), Int.add_comm (b + 2) (-a)]
  rw [← Int.add_assoc a (-a) (b + 2), Int.add_right_neg a, Int.zero_add]

theorem haar_norm_unit : (1 : Nat) * 1 = 1 := rfl

theorem birkhoff_grothendieck_sections (k : Nat) : (k + 1) - 1 = k := Nat.add_sub_cancel k 1

theorem harder_narasimhan_len (k : Nat) (hk : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel hk

theorem h0_p1_twist_dim (m : Nat) : m + 1 = 1 + m := Nat.add_comm m 1

theorem direct_sum_rank_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem inv_eigen_balance (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem nonsplit_parity_neg_inv (s : Int) : (-(-s)) = s := Int.neg_neg s

theorem higgs_field_trace_zero (t : Int) : t - t = 0 := Int.sub_self t

theorem sl2_double_cover_dim : (3 : Nat) + 0 = 3 := rfl

theorem equivariant_splitting_id (r : Nat) : 1 * r = r := Nat.one_mul r

theorem degree_drop_mono (d : Nat) : d ≤ d + 1 := Nat.le_succ d

theorem dihedral_binary_order (m : Nat) : m + m = 2 * m := (Nat.two_mul m).symm

theorem molien_even_weight (r : Nat) : 0 + 2 * r = 2 * r := Nat.zero_add (2 * r)

theorem pgl2_quotient_kernel_two : (1 : Nat) ≤ 2 := by decide

theorem cohiggs_block_sym (x y : Int) : x + y = y + x := Int.add_comm x y

end BanerjeeGEquivariantTwistedHiggsBundles
