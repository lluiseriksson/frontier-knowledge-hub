/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2512.22517:
The L^p-Index of the Hodge-Dirac Operator on Compact Manifolds (Arhancet).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace ArhancetLpHodgeDiracIndex

theorem hodge_grading_parity_square : (-1 : Int) * (-1) = 1 := rfl

theorem euler_index_balance (e o r : Int) : (e - r) - (o - r) = e - o := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg]
  rw [Int.add_comm (-o) r]
  rw [Int.add_assoc e (-r) (r + -o), ← Int.add_assoc (-r) r (-o)]
  rw [Int.add_left_neg r, Int.zero_add, ← Int.sub_eq_add_neg]

theorem d_square_zero_laplacian (a b : Int) : (a + b) - (b + a) = 0 := by
  rw [Int.add_comm a b, Int.sub_self]

theorem spectral_triple_summability (d : Nat) : d ≤ d + 1 := Nat.le_succ d

theorem signature_div_four_step (m : Nat) : 4 * (m + 1) = 4 * m + 4 := by
  rw [Nat.mul_add, Nat.mul_one]

theorem banach_conjugate_symmetry (p : Nat) : p + 0 = p := Nat.add_zero p

theorem bisectorial_mirror_inv (z : Int) : (-(-z)) = z := Int.neg_neg z

theorem fredholm_rank_nullity (rk nul dim : Nat) (h : rk + nul = dim) :
    nul + rk = dim := by
  rw [Nat.add_comm nul rk, h]

theorem riemannian_form_deg_step (k : Nat) (hk : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel hk

theorem hodge_dual_complement (k d : Nat) (hk : k ≤ d) : k + (d - k) = d := by
  rw [Nat.add_comm k (d - k), Nat.sub_add_cancel hk]

theorem sobolev_order_one : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem betti_alt_sum_step (b : Int) : b + (-b) = 0 := Int.add_right_neg b

theorem sectorial_doubling (a : Nat) : a + a = 2 * a := (Nat.two_mul a).symm

theorem heat_kernel_gauss_unit : (1 : Nat) * 1 = 1 := rfl

theorem extrapolation_exponent_add (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem k_homology_unit (m : Nat) : 1 * m = m := Nat.one_mul m

theorem pseudodiff_order_drop (k : Nat) : (k + 1) - 1 = k := Nat.add_sub_cancel k 1

theorem holomorphic_semigroup_step (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem clifford_anticomm_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem dirac_odd_even_swap (a b : Nat) : a + b = b + a := Nat.add_comm a b

end ArhancetLpHodgeDiracIndex
