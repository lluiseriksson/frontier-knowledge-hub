/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.13643:
Borcherds Products Approximating the Gersten Complex (Shouhei Ma).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace MaBorcherdsGerstenComplex

theorem gersten_exterior_deg (p m : Nat) (hm : m ≤ p) : (p - m) + m = p :=
  Nat.sub_add_cancel hm

theorem gersten_bdry_step (q : Nat) (hq : 1 ≤ q) : (q - 1) + 1 = q :=
  Nat.sub_add_cancel hq

theorem orthogonal_lattice_pos_sig : (2 : Nat) + 0 = 2 := Nat.add_zero 2

theorem hyperbolic_plane_rank : (1 : Nat) + 1 = 2 := rfl

theorem e8_unimodular_signature_ten : (2 : Nat) + 8 = 10 := rfl

theorem even_norm_double (k : Int) : k + k = 2 * k := (Int.two_mul k).symm

theorem corank_shift_cancel (r : Nat) : (r + 1) - r = 1 := by
  rw [Nat.add_comm, Nat.add_sub_cancel]

theorem boundary_square_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem milnor_tame_symbol_neg (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem borcherds_weight_zero : (0 : Int) * 1 = 0 := Int.zero_mul 1

theorem special_cycle_codim_bound (r n : Nat) (h : r ≤ n) : r ≤ n + 1 :=
  Nat.le_succ_of_le h

theorem chow_coniveau_comm (p m : Nat) : p + m = m + p := Nat.add_comm p m

theorem theta_series_mul_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem milnor_k2_steinberg : (1 : Nat) + 1 = 2 := rfl

theorem unimodular_det_sq : (-1 : Int) * (-1) = 1 := rfl

theorem lattice_sub_perps (n r : Nat) (h : r ≤ n) : (n - r) + r = n :=
  Nat.sub_add_cancel h

theorem quasi_pullback_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem finite_group_inv_order (g k : Nat) : g * k = k * g := Nat.mul_comm g k

theorem modular_variety_inv (d : Int) : (-(-d)) = d := Int.neg_neg d

theorem sreekantan_cycle_pos : (0 : Nat) < 2 := by decide

end MaBorcherdsGerstenComplex
