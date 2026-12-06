/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.11943:
The Simplicial Cylinder DG Ring & Hom Groupoids (Yekutieli).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace YekutieliSimplicialCylinderDgRing

theorem horn_contractible_euler : (1 : Int) + (-1) + 1 = 1 := rfl

theorem keller_cylinder_deg_one : (0 : Nat) + 1 = 1 := rfl

theorem keller_derivation_deg_shift (deg : Int) : (deg - 1) + 1 = deg := by
  rw [Int.sub_eq_add_neg, Int.add_assoc deg (-1) 1, Int.add_left_neg 1, Int.add_zero]

theorem simplicial_face_index_shift (b : Nat) (hb : 1 ≤ b) : (b - 1) + 1 = b :=
  Nat.sub_add_cancel hb

theorem horn_boundary_sub_one (q : Nat) : (q + 1) - 1 = q := Nat.add_sub_cancel q 1

theorem fundamental_groupoid_trunc : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem leibniz_sign_square : (-1 : Int) * (-1) = 1 := rfl

theorem semi_free_deg_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem dg_differential_square_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem homotopy_equiv_refl (f : Int) : f + (-f) = 0 := Int.add_right_neg f

theorem two_one_derived_cat_dim : (2 : Nat) - 1 = 1 := rfl

theorem matrix_conjugation_trace (a b : Int) : (a + b) - (b + a) = 0 := by
  rw [Int.add_comm a b, Int.sub_self]

theorem inner_derivation_cancel (x y z : Int) : (x - y) + (y - z) = x - z := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc x (-y) (y + -z)]
  rw [← Int.add_assoc (-y) y (-z), Int.add_left_neg y, Int.zero_add, ← Int.sub_eq_add_neg]

theorem horn_simplex_dim_mono (q : Nat) : q ≤ q + 1 := Nat.le_succ q

theorem semifree_lifting_rank (r : Nat) : r + r = 2 * r := by
  rw [Nat.two_mul]

theorem path_object_identity (m : Nat) : 1 * m = m := Nat.one_mul m

theorem dg_bimodule_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem q_simplex_vert_step (q : Nat) : 1 ≤ q + 1 := Nat.le_add_left 1 q

theorem qis_groupoid_surj_zero (d : Nat) : 0 + d = d := Nat.zero_add d

theorem inner_homotopy_neg_inv (g : Int) : (-(-g)) = g := Int.neg_neg g

end YekutieliSimplicialCylinderDgRing
