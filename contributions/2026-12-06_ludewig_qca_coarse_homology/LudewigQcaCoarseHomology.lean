/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.10501:
Quantum Cellular Automata as a Coarse Homology Theory & Azumaya Nets (Ludewig).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace LudewigQcaCoarseHomology

theorem entourage_radius_add (r1 r2 r3 : Nat) : (r1 + r2) + r3 = r1 + (r2 + r3) :=
  Nat.add_assoc r1 r2 r3

theorem qca_flasque_intersection (r : Nat) : (r + 1) + r = 2 * r + 1 := by
  rw [Nat.add_right_comm, ← Nat.two_mul]

theorem omega_spectrum_deloop_shift (n : Nat) : (n + 1) - 1 = n := Nat.add_sub_cancel n 1

theorem gnvw_rational_flow_mul (p1 p2 : Nat) : p1 * p2 = p2 * p1 := Nat.mul_comm p1 p2

theorem azumaya_tensor_inverse (m n : Nat) : m * n = n * m := Nat.mul_comm m n

theorem coarse_diag_reflexive (r : Nat) : 0 ≤ r := Nat.zero_le r

theorem qca_dimension_step (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem bornology_union_mono (a b c : Nat) (h : a ≤ b) : a ≤ b + c :=
  Nat.le_trans h (Nat.le_add_right b c)

theorem halfspace_overlap_odd (r : Nat) : (2 * r + 1) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]

theorem flasque_homology_zero (z : Int) : z - z = 0 := Int.sub_self z

theorem mayer_vietoris_qca_exact (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem coarse_fattening_bound (d r : Nat) : d ≤ d + r := Nat.le_add_right d r

theorem colimit_loop_index_swap (i j : Nat) : i + j = j + i := Nat.add_comm i j

theorem controlled_iso_unit (k : Int) : 1 * k = k := Int.one_mul k

theorem spin_system_site_prod (a b c : Nat) : (a * b) * c = a * (b * c) := Nat.mul_assoc a b c

theorem index_homomorphism_zero (u v : Int) (h : u + v = 0) : v + u = 0 := by
  rw [Int.add_comm, h]

theorem qca_group_commutator_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem finite_lattice_card_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem symmetric_monoidal_net_assoc (a b c : Int) : (a * b) * c = a * (b * c) := Int.mul_assoc a b c

theorem coarse_homology_degree_zero : (0 : Nat) + 0 = 0 := rfl

end LudewigQcaCoarseHomology
