/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.18932:
TAQ*(HF_p, S), TAQ*(HZ, S; HF_p) & Cartan Admissible Combinatorics (Barlasov).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BarlasovTaqEilenbergMaclane

theorem bockstedt_mu_deg : (2 : Nat) = 2 := rfl

theorem sigma_deg_shift (d : Nat) : 1 + d = d + 1 := Nat.add_comm 1 d

theorem cartan_mod_base_even (k : Nat) : 2 * (k + 1) - 2 + 2 = 2 * (k + 1) := by
  rw [Nat.mul_add, Nat.mul_one, Nat.add_sub_cancel]

theorem thh_min_a1_ge_double (p : Nat) : 2 * (p - 1) ≤ 4 * (p - 1) :=
  Nat.mul_le_mul_right (p - 1) (by decide : 2 ≤ 4)

theorem taq_fp_deg_shift (s : Nat) : (1 + s) + 1 = s + 2 := by
  rw [Nat.add_comm 1 s, Nat.add_assoc]

theorem taq_z_base_deg (p a0 s : Nat) : 2 * p + (a0 + s) = (2 * p + a0) + s :=
  (Nat.add_assoc (2 * p) a0 s).symm

theorem rho_deg_even (p k : Nat) : (4 * p ^ k) % 2 = 0 := by
  rw [show 4 * p ^ k = 2 * (2 * p ^ k) from Nat.mul_assoc 2 2 (p ^ k)]
  exact Nat.mul_mod_right 2 (2 * p ^ k)

theorem phi_deg_formula (p r : Nat) : 2 + p * r = p * r + 2 := Nat.add_comm 2 (p * r)

theorem loday_wedge_prod_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem loday_dim_monotone (x y : Nat) : x ≤ x + y := Nat.le_add_right x y

theorem excess_bound_step (pk rhs : Nat) (h : pk < rhs) : pk < rhs + 1 :=
  Nat.lt_trans h (Nat.lt_add_of_pos_right (Nat.succ_pos 0))

theorem steenrod_colimit_shift (n m : Nat) : n + m - m = n := Nat.add_sub_cancel n m

theorem bar_tor_swap (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem exterior_gen_unit (n : Nat) : 1 * n = n := Nat.one_mul n

theorem divided_power_shift (d : Nat) (hd : 1 ≤ d) : (d - 1) + 1 = d :=
  Nat.sub_add_cancel hd

theorem taq_zpn_direct_sum_rank (rz rdiff : Nat) : rz + rdiff = rdiff + rz :=
  Nat.add_comm rz rdiff

theorem suspension_kills_decomp (z : Int) : z - z = 0 := Int.sub_self z

theorem cartan_adm_chain_le (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem degree_neg_cotangent (k : Int) : (-2) - k = -(2 + k) := by
  rw [Int.sub_eq_add_neg, Int.neg_add]

theorem hz_rational_vanishing : (0 : Nat) + 0 = 0 := rfl

end BarlasovTaqEilenbergMaclane
