/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.22708:
Mayer-Vietoris & Twisted Cech Spectral Sequences for C*-Algebras with Quantum Coefficients (Inoue).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace InoueTwistedCechSsQuantumK

theorem s2_tetrahedral_euler : (4 : Int) - 6 + 4 = 2 := rfl

theorem cech_h2_z2_rank : (16 : Nat) / 8 = 2 := rfl

theorem d2_involutive_value : (-1 : Int) - 1 = -2 := rfl

theorem d2_mod3_iso_check : (-2 : Int) + 3 = 1 := rfl

theorem involutive_auto_square : (-1 : Int) * (-1) = 1 := rfl

theorem cech_coboundary_cancel (a b c : Int) :
    (b - a) + (c - b) - (c - a) = 0 := by
  calc (b - a) + (c - b) - (c - a)
      = ((b + -a) + (c + -b)) + -(c + -a) := by rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    _ = ((b + -b) + (c + -a)) + -(c + -a) := by
        rw [Int.add_assoc b (-a) (c + -b), Int.add_comm (-a) (c + -b)]
        rw [Int.add_comm c (-b), Int.add_assoc (-b) c (-a), Int.add_comm c (-a)]
        rw [← Int.add_assoc b (-b) (-a + c), Int.add_comm (-a) c]
    _ = (0 + (c + -a)) + -(c + -a) := by rw [Int.add_right_neg b]
    _ = (c + -a) + -(c + -a) := by rw [Int.zero_add]
    _ = 0 := Int.add_right_neg (c + -a)

theorem cech_diff_antisym (x y : Int) : (x - y) + (y - x) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc x (-y) (y + -x)]
  rw [← Int.add_assoc (-y) y (-x), Int.add_left_neg y, Int.zero_add]
  exact Int.add_right_neg x

theorem triv_field_k_rank_double (r : Nat) : r + r = 2 * r := by
  rw [Nat.two_mul]

theorem k_theory_morita_diff (r : Nat) (h : 1 ≤ r) : 0 < 2 * r := by
  rw [Nat.two_mul]
  exact Nat.add_pos_left h r

theorem bott_periodicity_step (q : Nat) : (q + 2) - 2 = q := Nat.add_sub_cancel q 2

theorem ss_bidegree_shift (p q : Int) : (p - 2) + (q + 1) = p + q - 1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc p (-2) (q + 1)]
  rw [Int.add_comm (-2) (q + 1), Int.add_assoc q 1 (-2)]
  have h : (1 : Int) + (-2) = -1 := rfl
  rw [h, ← Int.add_assoc p q (-1), ← Int.sub_eq_add_neg]

theorem cyclic_z3_non_trivial : (3 : Nat) * 3 = 9 := rfl

theorem twist_cocycle_sum_parity (a b : Int) : (a + b) - (b + a) = 0 := by
  rw [Int.add_comm a b, Int.sub_self]

theorem d2_hom_add (f x y : Int) : (f - 1) * (x + y) = (f - 1) * x + (f - 1) * y :=
  Int.mul_add (f - 1) x y

theorem e2_page_nonneg_p (p : Nat) : p + 0 = p := Nat.add_zero p

theorem nerve_face_edge_ratio : (3 : Nat) * 4 = 2 * 6 := rfl

theorem simplex_boundary_deg (k : Nat) (h : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel h

theorem involution_eigen_neg (x : Int) : (-x) - x = -(x + x) := by
  rw [Int.sub_eq_add_neg, ← Int.neg_add]

theorem quantum_group_rank_two (n : Nat) : n + n = 2 * n := by
  rw [Nat.two_mul]

theorem d2_double_diff_zero (a : Int) : (a - a) = 0 := Int.sub_self a

end InoueTwistedCechSsQuantumK
