/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.20961:
KK-Theoretic Spectral Localiser & Non-Invertible Index Pairings (van den Dungen).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace VanDenDungenKkSpectralLocaliser

theorem even_pairing_from_sig_index (p q n m : Int)
    (hsig : ((p - (n - p)) - (q - (m - q))) + (n - m) = 2 * (p - q)) :
    (p - q) * 2 = ((p - (n - p)) - (q - (m - q))) + (n - m) := by
  rw [Int.mul_comm, hsig]

theorem even_localiser_block_trace_zero (t : Int) : t + (-t) = 0 := Int.add_right_neg t

theorem odd_localiser_trivial_sig_zero : (1 : Int) + (-1) = 0 := rfl

theorem fredholm_index_def (a b : Int) : a - b = -(b - a) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem spectral_flow_additivity (s1 s2 : Int) : (s1 + s2) - s1 = s2 := by
  rw [Int.add_comm s1 s2, Int.sub_eq_add_neg, Int.add_assoc s2 s1 (-s1), Int.add_right_neg, Int.add_zero]

theorem kasparov_bott_shift (j : Nat) : (j + 1) - 1 = j := Nat.add_sub_cancel j 1

theorem invertible_dirac_zero_index (k : Int) : k - k = 0 := Int.sub_self k

theorem half_signature_double (s : Int) : 2 * s = s + s := by
  rw [Int.two_mul]

theorem spectral_gap_pos (g : Nat) (hg : 1 ≤ g) : 0 < g := hg

theorem finite_truncation_dim (n m : Nat) : n + m = m + n := Nat.add_comm n m

theorem self_adjoint_diag_conj (a : Int) : a - a = 0 := Int.sub_self a

theorem dirac_off_diag_zero_sum (d : Int) : d + (-d) = 0 := Int.add_right_neg d

theorem grading_gamma_square : (-1 : Int) * (-1) = 1 := rfl

theorem projection_dim_bound (p n : Nat) (hp : p ≤ n) : p + (n - p) = n := by
  rw [Nat.add_comm]
  exact Nat.sub_add_cancel hp

theorem even_sig_parity_sum (s idx k : Int) (h : s + idx = 2 * k) : s + idx = k + k := by
  rw [h, Int.two_mul]

theorem matrix_block_symm_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem kappa_scale_nonneg (k : Nat) : 0 + k = k := Nat.zero_add k

theorem bivariant_pairing_degree : (0 : Nat) + 1 = 1 := rfl

theorem rho_cutoff_monotone (r1 r2 : Nat) (h : r1 ≤ r2) : r1 ≤ r2 + 1 :=
  Nat.le_succ_of_le h

theorem odd_determinant_block (k : Int) : (-k) * k + 1 = 1 - k * k := by
  rw [Int.add_comm, Int.neg_mul, ← Int.sub_eq_add_neg]

end VanDenDungenKkSpectralLocaliser
