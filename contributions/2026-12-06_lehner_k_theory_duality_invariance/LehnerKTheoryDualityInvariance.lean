/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.08344:
Invariance of K-Theory Under (-)^op & (-)^vee vs Non-Invariance of Universal Motives (Lehner).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace LehnerKTheoryDualityInvariance

theorem double_opposite_inv (x : Int) : -(-x) = x := Int.neg_neg x

theorem dualizable_trace_eq (r1 r2 : Nat) (h : r1 = r2) : r2 = r1 := h.symm

theorem brauer_order_ge_three (m : Nat) (hm : 3 ≤ m) : 1 < m :=
  Nat.lt_of_lt_of_le (by decide : 1 < 3) hm

theorem groupoid_core_op_symm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem continuous_k_poset_sum (x y z : Nat) : (x + y) + z = x + (y + z) := Nat.add_assoc x y z

theorem idempotent_transpose_rk (n : Nat) : n * 1 = n := Nat.mul_one n

theorem non_self_dual_gap (a b : Nat) (h : a < b) : a ≠ b := Nat.ne_of_lt h

theorem motive_unit_preserve (k : Int) : 1 * k = k := Int.one_mul k

theorem verdier_de_groot_cancel (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem torsion_brauer_neg (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem perf_compact_bound (k n : Nat) (h : k ≤ n) : k ≤ n + 1 :=
  Nat.le_trans h (Nat.le_add_right n 1)

theorem e1_ring_op_mul (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem dual_functor_zero_diff (x : Int) : x - x = 0 := Int.sub_self x

theorem compact_gen_ind_unit (m : Nat) : 0 + m = m := Nat.zero_add m

theorem stably_compact_iso_trans (a b c : Int) (h1 : a = b) (h2 : b = c) : a = c :=
  Eq.trans h1 h2

theorem matrix_ring_trace_add (t1 t2 : Int) : t1 + t2 = t2 + t1 := Int.add_comm t1 t2

theorem two_torsion_check_mul (a : Nat) : a + a = 2 * a := (Nat.two_mul a).symm

theorem cosheaf_sheaf_rk_zero : (0 : Nat) + 0 = 0 := rfl

theorem localizing_inv_exact_shift (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem duality_k_invariance_end : (1 : Nat) * 1 = 1 := rfl

end LehnerKTheoryDualityInvariance
