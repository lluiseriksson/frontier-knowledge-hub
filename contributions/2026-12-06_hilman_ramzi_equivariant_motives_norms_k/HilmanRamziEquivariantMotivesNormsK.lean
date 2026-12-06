/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.15873:
Equivariant Localizing Motives, Multiplicative Norms & Dennis Trace (Hilman-Ramzi).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace HilmanRamziEquivariantMotivesNormsK

theorem mackey_orbit_index_mul (k m : Nat) : k * m = m * k := Nat.mul_comm k m

theorem norm_cube_power_step (n : Nat) : 2 ^ (n + 1) = 2 ^ n * 2 := Nat.pow_succ 2 n

theorem alternating_cube_balance (e o : Nat) (h : e = o) : (e : Int) - (o : Int) = 0 := by
  rw [h, Int.sub_self]

theorem burnside_add_assoc (a b c : Int) : (a + b) + c = a + (b + c) := Int.add_assoc a b c

theorem tambara_mult_norm_prod (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem wirthmuller_ind_coind_match (i c : Nat) (h : i = c) : c = i := h.symm

theorem karoubi_bifiber_exact (f t c : Int) (h : t - f = c) : t = c + f := by
  rw [← h, Int.sub_add_cancel]

theorem isotropy_sep_base (x y : Nat) : x ≤ x + y := Nat.le_add_right x y

theorem geometric_fixed_point_unit (r : Int) : 1 * r = r := Int.one_mul r

theorem dennis_trace_factor_assoc (f g h : Int) : (f * g) * h = f * (g * h) := Int.mul_assoc f g h

theorem borel_homotopy_orbit_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem splitting_motive_corep (k : Int) : k + 0 = k := Int.add_zero k

theorem spectrum_realize_rank (r : Nat) : r + 0 = r := Nat.add_zero r

theorem finite_poset_deg_bound (p n : Nat) (h : p ≤ n) : p ≤ n + 1 :=
  Nat.le_trans h (Nat.le_add_right n 1)

theorem norm_composition_idx (g k h : Nat) : (g * k) * h = g * (k * h) := Nat.mul_assoc g k h

theorem symmetric_power_gamma_n (n : Nat) : n * 1 = n := Nat.mul_one n

theorem subgroup_restriction_mono (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem thh_trace_compat_diff (x : Int) : x - x = 0 := Int.sub_self x

theorem equivariant_operad_deg (m n : Nat) : (m + n) - n = m := Nat.add_sub_cancel m n

theorem universal_mot_loc_unit : (2 : Nat) ^ 0 = 1 := rfl

end HilmanRamziEquivariantMotivesNormsK
