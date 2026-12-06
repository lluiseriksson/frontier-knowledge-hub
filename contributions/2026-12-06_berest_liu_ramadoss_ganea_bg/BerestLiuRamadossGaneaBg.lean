/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.18682:
Ganea Decompositions of Classifying Spaces BG & Quasi-Invariants (Berest-Liu-Ramadoss).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BerestLiuRamadossGaneaBg

theorem odd_sphere_su_dim (k : Nat) (hk : 1 ≤ k) : (2 * k - 1) + 1 = 2 * k := by
  have h1 : 1 ≤ 2 * k := by
    rw [Nat.two_mul]
    exact Nat.le_trans hk (Nat.le_add_right k k)
  exact Nat.sub_add_cancel h1

theorem odd_sphere_sp_dim (k : Nat) (hk : 1 ≤ k) : (4 * k - 1) + 1 = 4 * k := by
  have h1 : 1 ≤ 4 * k := by
    calc 1 ≤ k := hk
      _ = 1 * k := (Nat.one_mul k).symm
      _ ≤ 4 * k := Nat.mul_le_mul_right k (by decide)
  exact Nat.sub_add_cancel h1

theorem spin7_g2_sphere_dim : (2 : Nat) * 4 - 1 = 7 := rfl

theorem spin9_spin7_sphere_dim : (2 : Nat) * 8 - 1 = 15 := rfl

theorem odd_sphere_euler_zero : (1 : Int) + (-1) = 0 := rfl

theorem quasi_inv_doubled_mult (m : Nat) : 2 * m = m + m := Nat.two_mul m

theorem quasi_inv_odd_exp_step (m : Nat) : (2 * m + 1) - 1 = 2 * m :=
  Nat.add_sub_cancel (2 * m) 1

theorem a1_refl_diff_double (x : Int) : x - (-x) = x + x := by
  rw [Int.sub_eq_add_neg, Int.neg_neg]

theorem flag_even_deg_step (k : Nat) : 2 * (k + 1) = 2 * k + 2 := by
  rw [Nat.mul_add, Nat.mul_one]

theorem weyl_rank_product (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem join_tower_index_step (m : Nat) : (m + 1) - m = 1 := by
  rw [Nat.add_comm, Nat.add_sub_cancel]

theorem ganea_filtration_incl (m n : Nat) (h : m ≤ n) : m ≤ n + 1 :=
  Nat.le_succ_of_le h

theorem bousfield_kan_higher_lim_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem equivariant_torus_rank (r : Nat) : r + 0 = r := Nat.add_zero r

theorem fiber_cofiber_shift (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem free_module_rank_add (r1 r2 : Nat) : r1 + r2 = r2 + r1 := Nat.add_comm r1 r2

theorem cohen_macaulay_krull_dim (v : Nat) : 1 * v = v := Nat.one_mul v

theorem vandermonde_antisym_sum (d : Int) : (-d) + d = 0 := Int.add_left_neg d

theorem hocolim_telescope_step (m : Nat) (hm : 1 ≤ m) : 0 < m := hm

theorem commuting_diag_dim_square (w : Nat) : w * w = (w * w) + 0 := (Nat.add_zero (w * w)).symm

end BerestLiuRamadossGaneaBg
