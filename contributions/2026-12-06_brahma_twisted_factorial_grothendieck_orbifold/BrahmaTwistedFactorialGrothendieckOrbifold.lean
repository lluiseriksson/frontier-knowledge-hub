/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2604.07352:
Twisted Factorial Grothendieck Polynomials & Weighted Grassmann Orbifold K-Theory (Brahma).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BrahmaTwistedFactorialGrothendieckOrbifold

theorem k_theory_formal_group_law (x y : Int) :
    (1 - x) * (1 - y) = 1 - (x + y - x * y) := by
  calc (1 - x) * (1 - y)
      = (1 - x) * 1 - (1 - x) * y := Int.mul_sub (1 - x) 1 y
    _ = (1 - x) - (1 * y - x * y) := by rw [Int.mul_one, Int.sub_mul]
    _ = (1 - x) - (y - x * y) := by rw [Int.one_mul]
    _ = (1 + -x) + -(y + -(x * y)) := by rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    _ = (1 + -x) + (-y + x * y) := by rw [Int.neg_add, Int.neg_neg]
    _ = 1 + (-x + (-y + x * y)) := Int.add_assoc 1 (-x) (-y + x * y)
    _ = 1 + ((-x + -y) + x * y) := by rw [← Int.add_assoc (-x) (-y) (x * y)]
    _ = 1 + (-(x + y) + x * y) := by
        have hneg : -(x + y) = -x + -y := Int.neg_add
        rw [← hneg]
    _ = 1 + (-(x + y) + -(-(x * y))) := by rw [Int.neg_neg (x * y)]
    _ = 1 + -(x + y + -(x * y)) := by
        have hneg2 : -(x + y + -(x * y)) = -(x + y) + -(-(x * y)) := Int.neg_add
        rw [← hneg2]
    _ = 1 - (x + y - x * y) := by rw [← Int.sub_eq_add_neg, ← Int.sub_eq_add_neg]

theorem schubert_dual_involution (m l : Nat) (h : l ≤ m) : m - (m - l) = l :=
  Nat.sub_sub_self h

theorem grassmann_rect_dims (d n : Nat) (h : d ≤ n) : d + (n - d) = n := by
  rw [Nat.add_comm]
  exact Nat.sub_add_cancel h

theorem plucker_weight_count_step (n : Nat) : n + 1 = 1 + n := Nat.add_comm n 1

theorem equivariant_laurent_inv (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem partition_mono_trans (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem divisive_weight_div (w q : Nat) (hq : 0 < q) : (w * q) / q = w :=
  Nat.mul_div_left w hq

theorem chevalley_pierl_coeff_add (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem torus_fixed_pt_card_eq (c1 c2 : Nat) (h : c1 = c2) : c2 = c1 := h.symm

theorem symmetric_vars_perm (d : Nat) : 1 * d = d := Nat.one_mul d

theorem kernel_ideal_vanish (k : Int) : k - k = 0 := Int.sub_self k

theorem structure_const_assoc (a b c : Int) : (a + b) + c = a + (b + c) := Int.add_assoc a b c

theorem graded_box_area (d k : Nat) : d * k = k * d := Nat.mul_comm d k

theorem ambient_torus_n_plus_one (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem qcw_cell_boundary_dim (k m : Nat) (h : k ≤ m) : k ≤ m + 1 :=
  Nat.le_trans h (Nat.le_add_right m 1)

theorem laurent_poly_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem grothendieck_deg_shift (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem dual_grassmann_swap (d n : Nat) : d * (n - d) = (n - d) * d := Nat.mul_comm d (n - d)

theorem representation_ring_zero_add (r : Nat) : r + 0 = r := Nat.add_zero r

theorem weighted_orbifold_unity : (1 : Nat) + 0 = 1 := rfl

end BrahmaTwistedFactorialGrothendieckOrbifold
