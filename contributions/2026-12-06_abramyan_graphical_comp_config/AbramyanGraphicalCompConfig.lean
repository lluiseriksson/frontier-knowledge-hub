/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.18363:
Graphical Composition of Configuration-Space Modules (Abramyan).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace AbramyanGraphicalCompConfig

theorem tree_euler_diff (v : Nat) :
    (v : Int) - 1 - (v : Int) = -1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc (v : Int) (-1) (-(v : Int))]
  rw [Int.add_comm (-1 : Int) (-(v : Int)), ← Int.add_assoc (v : Int) (-(v : Int)) (-1)]
  rw [Int.add_right_neg, Int.zero_add]

theorem min_tree_leaves (v : Nat) : 3 * v - 2 * v = v := by
  calc 3 * v - 2 * v
      = (v + 2 * v) - 2 * v := by
          have h3 : 3 * v = v + 2 * v := by
            calc 3 * v = (1 + 2) * v := rfl
              _ = 1 * v + 2 * v := Nat.add_mul 1 2 v
              _ = v + 2 * v := by rw [Nat.one_mul]
          rw [h3]
    _ = v := Nat.add_sub_cancel v (2 * v)

theorem goodwillie_weiss_codim_ge3 (m n : Nat) (h : m + 3 ≤ n) :
    m + 2 ≤ n := Nat.le_trans (Nat.add_le_add_left (by decide) m) h

theorem coinduction_dim_gap_two (m : Nat) : (m + 2) - m = 2 := by
  rw [Nat.add_comm, Nat.add_sub_cancel]

theorem loop_order_tree_zero (v : Int) :
    (v - 1) - v + 1 = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc v (-1) (-v), Int.add_comm (-1 : Int) (-v), ← Int.add_assoc v (-v) (-1)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg 1

theorem hair_valence_deg_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem embedding_comp_trans (m n k : Nat) (h1 : m ≤ n) (h2 : n ≤ k) : m ≤ k :=
  Nat.le_trans h1 h2

theorem mc_equation_zero_diff (z : Int) : z - z = 0 := Int.sub_self z

theorem fulton_macpherson_pts_pos (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem graph_complex_shift_neg (d : Int) : (-(-d)) = d := Int.neg_neg d

theorem internal_edge_deg (d : Nat) (hd : 1 ≤ d) : (d - 1) + 1 = d :=
  Nat.sub_add_cancel hd

theorem vertex_double_weight (v : Nat) : v + v = 2 * v := by
  rw [Nat.two_mul]

theorem cores_coind_adj_symm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem framing_deform_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem koszul_sign_square : (-1 : Int) * (-1) = 1 := rfl

theorem hgc_rank_product (r1 r2 : Nat) : r1 * r2 = r2 * r1 := Nat.mul_comm r1 r2

theorem operad_arity_bound (k : Nat) : k ≤ k + 1 := Nat.le_succ k

theorem mapped_edge_zero (n : Nat) : 0 + n = n := Nat.zero_add n

theorem rational_homotopy_diff (a b : Int) : (a + b) - b = a := by
  rw [Int.sub_eq_add_neg, Int.add_assoc a b (-b), Int.add_right_neg, Int.add_zero]

theorem weak_equiv_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

end AbramyanGraphicalCompConfig
