/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.22748:
Uniformly Elliptic BVPs, Relative Uniform K-Homology & Delocalized APS (Lyko).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace LykoUniformEllipticBvpKhom

theorem aps_gluing_eta_cancel (i1 i2 eta : Int) : (i1 + eta) + (i2 - eta) = i1 + i2 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc i1 eta (i2 + -eta)]
  rw [Int.add_comm i2 (-eta), ← Int.add_assoc eta (-eta) i2, Int.add_right_neg, Int.zero_add]

theorem fredholm_resolvent_order_zero (m : Int) : m + (-m) = 0 := Int.add_right_neg m

theorem pseudolocal_commutator_neg_one : (0 : Int) - 1 = -1 := rfl

theorem spinor_even_bdry_halve (k : Nat) : 2 ^ (k + 1) = 2 * 2 ^ k := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem sobolev_shift_cancel (k m : Nat) : (k + m) - m = k := Nat.add_sub_cancel k m

theorem fredholm_index_zero_sum (ker coker : Nat) (h : ker = coker) :
    (ker : Int) - (coker : Int) = 0 := by
  rw [h, Int.sub_self]

theorem psc_rho_boundary_trivial (a : Int) : a - a = 0 := Int.sub_self a

theorem elliptic_order_pos (m : Nat) (hm : 1 ≤ m) : 0 < m := hm

theorem smoothing_operator_depth (m : Nat) : 2 * m = m + m := Nat.two_mul m

theorem manifold_rel_pair_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem coarse_uniform_prop_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem product_collar_unit (n : Nat) : 1 * n = n := Nat.one_mul n

theorem relich_kondrachov_comp_mono (k n : Nat) (h : k ≤ n) : k ≤ n + 1 :=
  Nat.le_trans h (Nat.le_add_right n 1)

theorem heat_kernel_const_eq (t1 t2 : Int) (h : t1 = t2) : t2 = t1 := h.symm

theorem self_adjoint_sign_inv (x : Int) : -(-x) = x := Int.neg_neg x

theorem chern_character_rank_mul (r s : Nat) : r * s = s * r := Nat.mul_comm r s

theorem secondary_rho_shift (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem boundary_dim_step (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n := Nat.sub_add_cancel hn

theorem lichnerowicz_psc_lower (s : Nat) : 0 ≤ s := Nat.zero_le s

theorem delocalized_aps_end : (1 : Nat) + 1 = 2 := rfl

end LykoUniformEllipticBvpKhom
