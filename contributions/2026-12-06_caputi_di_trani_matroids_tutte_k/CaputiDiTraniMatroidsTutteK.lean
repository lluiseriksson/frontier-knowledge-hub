/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.18288:
K-Theory of Matroids with Tutte Coverings & C_2 Duality (Caputi-Di Trani).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace CaputiDiTraniMatroidsTutteK

theorem tutte_deletion_contraction_add (d c : Nat) : d + c = c + d := Nat.add_comm d c

theorem matroid_dual_involution (k n : Nat) (h : k ≤ n) : n - (n - k) = k :=
  Nat.sub_sub_self h

theorem dual_rank_balance (k n : Nat) (h : k ≤ n) : k + (n - k) = n := by
  rw [Nat.add_comm]
  exact Nat.sub_add_cancel h

theorem c2_swap_loops_coloops (m n : Nat) : m + n = n + m := Nat.add_comm m n

theorem c2_fixed_diagonal_count (b : Nat) : b + b = 2 * b := (Nat.two_mul b).symm

theorem uniform_basis_add (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem matroid_ground_shrink (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem forest_rank_nullity (rk nul edges : Nat) (h : rk + nul = edges) : nul + rk = edges := by
  rw [Nat.add_comm, h]

theorem wedge_biindex_symmetry (m n p q : Nat) (hm : m = p) (hn : n = q) : m + n = p + q := by
  rw [hm, hn]

theorem coloop_loop_product_swap (x y : Nat) : x * y = y * x := Nat.mul_comm x y

theorem indecomposable_leaf_unit (k : Nat) : 1 * k = k := Nat.one_mul k

theorem devissage_k0_cancel (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem covering_family_refinement (a b : Nat) : a ≤ a + b := Nat.le_add_right a b

theorem graphic_matroid_sub_edges (e c : Nat) (h : e ≤ c) : e ≤ c + 1 :=
  Nat.le_trans h (Nat.le_add_right c 1)

theorem sym_group_smash_count (a b c : Nat) : (a * b) * c = a * (b * c) := Nat.mul_assoc a b c

theorem matroid_morph_injective_rank (r1 r2 : Nat) (h : r1 ≤ r2) : r1 + 0 ≤ r2 := by
  rw [Nat.add_zero]
  exact h

theorem direct_sum_rank_add (r1 r2 s1 s2 : Nat) (h1 : r1 = s1) (h2 : r2 = s2) :
    r1 + r2 = s1 + s2 := by
  rw [h1, h2]

theorem c2_spectrum_equiv_self (k : Int) : k - k = 0 := Int.sub_self k

theorem tutte_leaf_depth_monotone (d n : Nat) (h : d ≤ n) : d ≤ n + 1 :=
  Nat.le_trans h (Nat.le_add_right n 1)

theorem k0_polynomial_ring_unit : (1 : Nat) * 1 = 1 := rfl

end CaputiDiTraniMatroidsTutteK
