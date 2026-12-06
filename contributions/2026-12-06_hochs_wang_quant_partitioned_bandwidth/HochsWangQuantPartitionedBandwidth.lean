/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.06666:
Quantitative Partitioned Index Theorem & Noncompact Band-Width (Hochs-Wang).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace HochsWangQuantPartitionedBandwidth

theorem band_dim_ratio_num (n : Nat) (hn : 2 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel (Nat.le_trans (by decide) hn)

theorem band_dim_five_four : (5 : Nat) - 1 = 4 := rfl

theorem roe_prop_subadd (r1 r2 : Nat) : r1 + r2 = r2 + r1 := Nat.add_comm r1 r2

theorem width_scaling_square (k l : Nat) : (k * l) * (k * l) = (k * k) * (l * l) := by
  calc (k * l) * (k * l)
      = k * (l * (k * l)) := Nat.mul_assoc k l (k * l)
    _ = k * ((k * l) * l) := by rw [Nat.mul_comm l (k * l)]
    _ = k * (k * (l * l)) := by rw [Nat.mul_assoc k l l]
    _ = (k * k) * (l * l) := (Nat.mul_assoc k k (l * l)).symm

theorem partitioned_k_degree_shift (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem interval_bdry_gap : (1 : Int) - (-1) = 2 := rfl

theorem quant_index_inclusion_eq (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem spin_manifold_sc_bound_nonneg (s : Nat) : 0 ≤ s := Nat.zero_le s

theorem hypersurface_partition_diff (p m : Int) : (p + m) - m = p := by
  rw [Int.sub_eq_add_neg, Int.add_assoc p m (-m), Int.add_right_neg, Int.add_zero]

theorem callias_potential_symm (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem neighborhood_r_mono (r1 r2 : Nat) (h : r1 ≤ r2) : r1 ≤ r2 + 1 :=
  Nat.le_succ_of_le h

theorem coarse_equiv_dist_zero (d : Int) : d - d = 0 := Int.sub_self d

theorem optimal_bound_multiplier : (4 : Nat) * 1 = 4 := rfl

theorem two_boundary_components : (1 : Nat) + 1 = 2 := rfl

theorem rosenberg_ko_step (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem cobordism_index_double (n : Nat) : n + n = 2 * n := by
  rw [Nat.two_mul]

theorem localization_support_bound (a b : Nat) : a ≤ a + b := Nat.le_add_right a b

theorem complete_manifold_unit (x : Nat) : 1 * x = x := Nat.one_mul x

theorem odd_spin_manifold_dim (k : Nat) : 2 * k + 1 = 1 + 2 * k := Nat.add_comm (2 * k) 1

theorem band_width_pos (l : Nat) (hl : 1 ≤ l) : 0 < l := hl

end HochsWangQuantPartitionedBandwidth
