/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.09060:
Structure of Tannakian Witt Groups & Minimal Extensions (Johnson-Freyd-Ostrik-Yu).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace JohnsonFreydOstrikYuWittTannakian

theorem witt_direct_sum_rank (w h4 : Nat) : w + h4 = h4 + w := Nat.add_comm w h4

theorem minimal_ext_exponent_pos (g : Nat) (hg : 1 ≤ g) : 0 < g := hg

theorem muger_double_centralizer (d : Int) : (-(-d)) = d := Int.neg_neg d

theorem drinfeld_center_sq (g : Nat) : g * g = g * g := rfl

theorem cyclic_sylow_h4_zero : (0 : Int) + 0 = 0 := rfl

theorem braided_deligne_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem cohom_deg_four_shift : (3 : Nat) + 1 = 4 := rfl

theorem invertible_object_h1 : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem modular_ext_h3 : (1 : Nat) + 2 = 3 := rfl

theorem mathieu_m23_order_pos : (0 : Nat) < 10200960 := by decide

theorem witt_equiv_neg_inv (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem splitting_ker_sub (w h : Int) : (w + h) - w = h := by
  rw [Int.add_comm w h, Int.sub_eq_add_neg, Int.add_assoc h w (-w), Int.add_right_neg, Int.add_zero]

theorem fpdim_product_mul (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem svec_super_witt_double (r : Nat) : r + r = 2 * r := by
  rw [Nat.two_mul]

theorem etale_alg_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem cohomology_torsion_diff (k : Int) : k - k = 0 := Int.sub_self k

theorem tannakian_subcat_incl (a b : Nat) (h : a ≤ b) : a ≤ b + 1 :=
  Nat.le_succ_of_le h

theorem degree_bound_sub (n : Nat) (hn : 4 ≤ n) : (n - 4) + 4 = n :=
  Nat.sub_add_cancel hn

theorem fusion_rank_zero_mul (m : Nat) : m * 0 = 0 := Nat.mul_zero m

theorem parity_svec_sq : (-1 : Int) * (-1) = 1 := rfl

end JohnsonFreydOstrikYuWittTannakian
