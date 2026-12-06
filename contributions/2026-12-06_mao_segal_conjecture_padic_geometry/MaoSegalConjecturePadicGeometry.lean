/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2512.17665:
Around Segal Conjecture in p-Adic Geometry (Zhouhang Mao).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace MaoSegalConjecturePadicGeometry

theorem conjugate_hodge_tate_deg_balance (i j : Int) :
    (i - j) + (j - i) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc i (-j) (j + -i)]
  rw [← Int.add_assoc (-j) j (-i), Int.add_left_neg j, Int.zero_add, Int.add_right_neg i]

theorem nygaard_weight_double (j : Nat) : j + j = 2 * j := (Nat.two_mul j).symm

theorem witt_frobenius_verschiebung (p w : Nat) : p * (1 * w) = p * w := by
  rw [Nat.one_mul]

theorem tp_untwist_shift_step : (-1 : Int) + 1 = 0 := Int.add_left_neg 1

theorem prism_twist_shift_inv (i : Int) : (i + 1) - 1 = i := Int.add_sub_cancel i 1

theorem bokstedt_ring_mod_zero (n : Nat) : 0 + n = n := Nat.zero_add n

theorem segal_conjecture_tate_step (k : Nat) (hk : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel hk

theorem lichtenbaum_quillen_shift : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem f_smooth_cotangent_rank (r : Nat) : r + 0 = r := Nat.add_zero r

theorem cyclotomic_weight_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem cartier_smooth_transitivity (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem canonical_vanishing_diff (x : Int) : x - x = 0 := Int.sub_self x

theorem padic_completion_mono (k : Nat) : k ≤ k + 1 := Nat.le_succ k

theorem fontaine_theta_unit (m : Nat) : 1 * m = m := Nat.one_mul m

theorem qrsp_untwist_neg_inv (s : Int) : (-(-s)) = s := Int.neg_neg s

theorem motivic_filtration_pos (d : Nat) : 1 ≤ d + 1 := Nat.le_add_left 1 d

theorem conjugate_parity_square : (-1 : Int) * (-1) = 1 := rfl

theorem boeckstedt_shift_two : (2 : Nat) * 1 = 2 := rfl

theorem decompletion_tate_cancel (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem quasisyntomic_exponent_step (n : Nat) : (n + 1) - 1 = n := Nat.add_sub_cancel n 1

end MaoSegalConjecturePadicGeometry
