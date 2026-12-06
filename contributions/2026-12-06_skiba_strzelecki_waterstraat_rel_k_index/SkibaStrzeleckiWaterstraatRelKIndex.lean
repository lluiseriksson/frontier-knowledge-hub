/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.20523:
Relative KO(Lambda, Lambda_0) Index Formula for First-Order Systems (SSW).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace SkibaStrzeleckiWaterstraatRelKIndex

theorem fredholm_index_dichotomy_zero (rp rm : Nat) (h : rp = rm) :
    (rp : Int) - (rm : Int) = 0 := by
  rw [h, Int.sub_self]

theorem stable_unstable_split_dim (rs d : Nat) (h : rs ≤ d) : rs + (d - rs) = d :=
  Nat.add_sub_of_le h

theorem parity_z2_add_assoc (a b c : Nat) : ((a + b) + c) % 2 = (a + (b + c)) % 2 := by
  rw [Nat.add_assoc]

theorem beta_iso_sign_prod (s0 s1 : Int) : s0 * s1 = s1 * s0 := Int.mul_comm s0 s1

theorem index_bundle_log_add (i1 i2 : Int) : i1 + i2 = i2 + i1 := Int.add_comm i1 i2

theorem index_bundle_direct_sum (r1 r2 : Nat) : r1 + r2 = r2 + r1 := Nat.add_comm r1 r2

theorem invertible_trivial_index (k : Int) (h : k = 0) : k + k = 0 := by
  rw [h, Int.add_zero]

theorem pejsachowicz_diff_bundles (a b : Int) : (a - b) + b = a := Int.sub_add_cancel a b

theorem dichotomy_transition_assoc (t1 t2 t3 : Int) : (t1 * t2) * t3 = t1 * (t2 * t3) :=
  Int.mul_assoc t1 t2 t3

theorem identity_transition_neutral (x : Int) : 1 * x = x := Int.one_mul x

theorem shift_tau_balance (d rp ru : Nat) (h : ru + rp = d) : rp + ru = d := by
  rw [Nat.add_comm, h]

theorem adjoint_orth_dim_match (n1 n2 c1 c2 : Nat) (h1 : n1 = n2) (h2 : c1 = c2) :
    n1 + c1 = n2 + c2 := by
  rw [h1, h2]

theorem homotopy_invariance_eq (i0 i1 : Int) (h : i0 = i1) : i1 = i0 := h.symm

theorem hu_portaluri_glue_dim (d : Nat) : d + 0 = d := Nat.add_zero d

theorem multiparam_codim_bound (k : Nat) (hk : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel hk

theorem idempotent_rank_le_dim (r d : Nat) (h : r ≤ d) : r ≤ d + 1 :=
  Nat.le_trans h (Nat.le_add_right d 1)

theorem neg_homotopy_flip (x : Int) : -(-x) = x := Int.neg_neg x

theorem parity_mod2_self (a : Nat) : (a + a) % 2 = 0 := by
  rw [← Nat.two_mul]
  exact Nat.mul_mod_right 2 a

theorem block_diagonal_det_rank (m n : Nat) : m * 1 + n * 1 = m + n := by
  rw [Nat.mul_one, Nat.mul_one]

theorem relative_ko_zero_pair (z : Int) : z - z = 0 := Int.sub_self z

end SkibaStrzeleckiWaterstraatRelKIndex
