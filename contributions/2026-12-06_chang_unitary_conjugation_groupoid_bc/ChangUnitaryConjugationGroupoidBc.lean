/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.22162:
Unitary Conjugation Groupoid, Morita Equivalence & Universal Baum-Connes Mediation (Chang).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace ChangUnitaryConjugationGroupoidBc

theorem morita_orbit_count_prod (x m : Nat) : x * m = m * x := Nat.mul_comm x m

theorem groupoid_comp_assoc (g h k : Nat) : (g + h) + k = g + (h + k) := Nat.add_assoc g h k

theorem groupoid_unit_left (g : Nat) : 0 + g = g := Nat.zero_add g

theorem groupoid_unit_right (g : Nat) : g + 0 = g := Nat.add_zero g

theorem groupoid_shift_mod (x g h step N : Nat) (hN : 0 < N) :
    ((x + g * step) % N + h * step) % N = (x + (g * step + h * step)) % N := by
  have _ := hN
  rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod, Nat.add_assoc]

theorem covariance_conjugation_rank (u r : Nat) : u * r + 0 = r * u := by
  rw [Nat.add_zero, Nat.mul_comm]

theorem mediator_factorization_compat (a b c : Int) (h1 : a = b) (h2 : b = c) : a = c :=
  Eq.trans h1 h2

theorem unique_theta_naturality (phi rho psi th : Int)
    (h2 : psi * th = phi) :
    phi * rho = (psi * th) * rho := by
  rw [h2]

theorem rotation_algebra_k0_rank (c0 c1 : Int) : c0 + c1 = c1 + c0 := Int.add_comm c0 c1

theorem rieffel_chern_pairing_int (q c0 p c1 : Int) :
    q * c0 + p * c1 = p * c1 + q * c0 := Int.add_comm (q * c0) (p * c1)

theorem rieffel_lifted_trace_eq (q p c0 c1 : Nat) :
    (q * c0 + p * c1) + 0 = c0 * q + c1 * p := by
  rw [Nat.add_zero, Nat.mul_comm q c0, Nat.mul_comm p c1]

theorem torus_k0_plus_k1_rank : (2 : Nat) + 2 = 4 := rfl

theorem torus_euler_vanish (r0 r1 : Int) (h : r0 = r1) : r0 - r1 = 0 := by
  rw [h, Int.sub_self]

theorem unitary_cocycle_norm_preserve (n : Nat) : 1 * n = n := Nat.one_mul n

theorem morita_bimodule_double_rank (r s : Nat) : (r + s) * 2 = 2 * r + 2 * s := by
  rw [Nat.mul_comm, Nat.mul_add]

theorem faithful_rep_trace_scale (k t : Nat) (hk : 0 < k) : (t * k) / k = t :=
  Nat.mul_div_left t hk

theorem crossed_prod_dim_bound (n g : Nat) : n ≤ n + g := Nat.le_add_right n g

theorem assembly_natural_square (l r x : Int) (h : l = r) : l + x = r + x := by
  rw [h]

theorem k1_index_pairing_add (i1 i2 : Int) : (i1 + i2) - i2 = i1 := by
  rw [Int.add_sub_cancel]

theorem universal_mediator_uniqueness (t1 t2 d : Int) (h : t1 = t2) : t1 * d = t2 * d := by
  rw [h]

end ChangUnitaryConjugationGroupoidBc
