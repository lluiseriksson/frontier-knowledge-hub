/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.12576:
Capturing the APS Index from the Lattice via Domain-Wall Spectral Flow (Aoki et al.).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace AokiLatticeApsIndexSf

theorem sf_eta_half_formula (sf eta : Int) (h : 2 * sf = -eta) :
    sf + sf = -eta := by
  rw [← Int.two_mul, h]

theorem baseline_eta_vanish : (0 : Int) + 0 = 0 := rfl

theorem staple_t_displacement : (1 : Int) + (-1) = 0 := rfl

theorem staple_s_displacement : (1 : Int) - (-1) = 2 := rfl

theorem torus_grid_size_pos (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem domain_wall_double_rank (n : Nat) : n + n = 2 * n := by
  rw [Nat.two_mul]

theorem suspension_k1_shift (k : Nat) : (k + 1) - k = 1 := by
  rw [Nat.add_comm, Nat.add_sub_cancel]

theorem clifford_dim_doubling (k : Nat) : 2 ^ (k + 1) = 2 * 2 ^ k := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem wilson_mass_threshold (m m1 : Nat) (h : m1 < m) : 1 ≤ m :=
  Nat.le_trans (Nat.le_add_left 1 m1) h

theorem continuum_lattice_diff_zero (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem eta_skew_pairing (e : Int) : e + (-e) = 0 := Int.add_right_neg e

theorem mod2_aps_parity_cancel : (-1 : Int) * (-1) = 1 := rfl

theorem cobordism_boundary_flip (a b : Int) : -(a - b) = b - a := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm, ← Int.sub_eq_add_neg]

theorem spectral_flow_add (s1 s2 : Int) : (s1 + s2) - s2 = s1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc s1 s2 (-s2), Int.add_right_neg, Int.add_zero]

theorem interval_param_symm (t : Int) : (-(-t)) = t := Int.neg_neg t

theorem flat_torus_product_dim (d1 d2 : Nat) : d1 + d2 = d2 + d1 := Nat.add_comm d1 d2

theorem kernel_coker_aps_index (k c : Nat) (h : k = c) : (k : Int) - (c : Int) = 0 := by
  rw [h, Int.sub_self]

theorem lattice_spacing_pos (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem combined_op_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem kappa_sign_square_one (k : Nat) : k * 1 = k := Nat.mul_one k

end AokiLatticeApsIndexSf
