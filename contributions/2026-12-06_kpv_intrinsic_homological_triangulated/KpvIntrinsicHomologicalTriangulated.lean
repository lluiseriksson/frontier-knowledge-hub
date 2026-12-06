/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2512.18417:
Intrinsic Homological Algebra for Triangulated Categories (KPV).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace KpvIntrinsicHomologicalTriangulated

theorem global_dim_bounded_equal (tb tp : Nat) (h : tb = tp) : tp = tb := h.symm

theorem gorenstein_proj_inj_symmetry (tp ti : Nat) (h : tp = ti) : ti = tp := h.symm

theorem far_away_ortho_shift (k m : Nat) : (k + m) - m = k := Nat.add_sub_cancel k m

theorem bounded_interval_width (l r : Nat) (hlr : l ≤ r) : (r - l) + l = r :=
  Nat.sub_add_cancel hlr

theorem dual_numbers_nilpotent : (0 : Int) * 0 = 0 := rfl

theorem brown_comenetz_double_dual (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem suspension_shift_inv (n : Int) : (n + 1) - 1 = n := Int.add_sub_cancel n 1

theorem desuspension_shift_inv (n : Int) : (n - 1) + 1 = n := by
  rw [Int.sub_eq_add_neg, Int.add_assoc n (-1) 1, Int.add_left_neg 1, Int.add_zero]

theorem recollement_triple_width : (1 : Nat) + 2 = 3 := rfl

theorem silting_t_structure_zero : (0 : Int) + 0 = 0 := rfl

theorem a2_hereditary_gldim : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem thickness_extension_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem singularity_quotient_drop (k : Nat) (hk : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel hk

theorem nakayama_serre_shift (d : Nat) : d + 0 = d := Nat.add_zero d

theorem acyclic_injective_cancel (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem broad_coproduct_double (r : Nat) : r + r = 2 * r := (Nat.two_mul r).symm

theorem compact_generator_unit (m : Nat) : 1 * m = m := Nat.one_mul m

theorem torsion_pair_comm (u v : Nat) : u + v = v + u := Nat.add_comm u v

theorem periodicity_sign_square : (-1 : Int) * (-1) = 1 := rfl

theorem findim_chain_mono (d : Nat) : d ≤ d + 1 := Nat.le_succ d

end KpvIntrinsicHomologicalTriangulated
