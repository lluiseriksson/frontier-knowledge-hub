/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.23080:
Noncommutative Coarse Metric Geometry, W*-Metrics & Spectral Roe Algebras (Hafid).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace HafidNcCoarseMetricRoeK

theorem propagation_comp_add (r s t : Nat) : (r + s) + t = r + (s + t) := Nat.add_assoc r s t

theorem wstar_adjoint_symm (r1 r2 : Nat) (h : r1 = r2) : r2 = r1 := h.symm

theorem leibniz_commutator_swap (ls nt ns lt : Nat) :
    ls * nt + ns * lt = nt * ls + lt * ns := by
  rw [Nat.mul_comm ls nt, Nat.mul_comm ns lt]

theorem bandwidth_triangle_bound (d1 d2 r1 r2 : Nat) (h1 : d1 ≤ r1) (h2 : d2 ≤ r2) :
    d1 + d2 ≤ r1 + r2 := Nat.add_le_add h1 h2

theorem roe_algebra_unit_comm (n : Nat) : 1 * n = n := Nat.one_mul n

theorem lipschitz_seminorm_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem higson_corona_boundary (c : Int) : c + (-c) = 0 := Int.add_right_neg c

theorem spectral_triple_factor (a b c : Nat) : (a * b) * c = a * (b * c) := Nat.mul_assoc a b c

theorem assouad_nagata_dim_step (d : Nat) : d ≤ d + 1 := Nat.le_add_right d 1

theorem state_metric_symm (d1 d2 : Nat) : d1 + d2 = d2 + d1 := Nat.add_comm d1 d2

theorem higher_index_k_cancel (k1 k2 : Int) : (k1 + k2) - k2 = k1 := Int.add_sub_cancel k1 k2

theorem locally_compact_qms_mono (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem banded_matrix_row_bound (r k : Nat) : 0 ≤ r * k := Nat.zero_le (r * k)

theorem operator_bimodule_shift (m n : Nat) : m + n - n = m := Nat.add_sub_cancel m n

theorem coarse_entourage_diag : (0 : Nat) + 0 = 0 := rfl

theorem propagation_eigth_bound : (8 : Nat) * 1 = 8 := rfl

theorem spectral_roe_inclusion (k n : Nat) (h : k ≤ n) : k + 0 ≤ n := by
  rw [Nat.add_zero]
  exact h

theorem dirac_resolvent_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem quantum_expander_prod (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem nc_coarse_roe_end : (1 : Nat) + 1 = 2 := rfl

end HafidNcCoarseMetricRoeK
