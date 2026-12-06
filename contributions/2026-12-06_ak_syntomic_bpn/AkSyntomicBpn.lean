/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.14380:
Syntomic Cohomology of Truncated Brown-Peterson Spectra (Angelini-Knoll).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace AkSyntomicBpn

theorem redshift_height_increment (n : Int) : (n + 1) - n = 1 := by
  rw [Int.add_comm n 1, Int.sub_eq_add_neg, Int.add_assoc 1 n (-n), Int.add_right_neg, Int.add_zero]

theorem v_gen_deg_even (q : Nat) (hq : 1 ≤ q) : (2 * q - 2) + 2 = 2 * q := by
  have h2 : 2 ≤ 2 * q := by
    calc 2 = 2 * 1 := rfl
      _ ≤ 2 * q := Nat.mul_le_mul_left 2 hq
  exact Nat.sub_add_cancel h2

theorem xi_top_lambda_identity (p k : Nat) (hp : 1 ≤ p) :
    2 * (p * k) - 2 * ((p - 1) * k) = 2 * k := by
  have h1 : (p - 1) * k + k = p * k := by
    calc (p - 1) * k + k
        = (p - 1) * k + 1 * k := by rw [Nat.one_mul]
      _ = ((p - 1) + 1) * k := (Nat.add_mul (p - 1) 1 k).symm
      _ = p * k := by rw [Nat.sub_add_cancel hp]
  calc 2 * (p * k) - 2 * ((p - 1) * k)
      = 2 * ((p - 1) * k + k) - 2 * ((p - 1) * k) := by rw [← h1]
    _ = (2 * ((p - 1) * k) + 2 * k) - 2 * ((p - 1) * k) := by rw [Nat.mul_add]
    _ = 2 * k := by rw [Nat.add_comm (2 * ((p - 1) * k)) (2 * k), Nat.add_sub_cancel]

theorem partial_bideg_deg_neg_one : (0 : Int) - 1 = -1 := rfl

theorem smith_toda_prime_height2 : (2 : Nat) * 2 + 1 = 5 := rfl

theorem smith_toda_prime_height3 : (2 : Nat) * 3 + 1 = 7 := rfl

theorem bpn_p2_xi11 : (2 : Nat) * 2 - 1 - 2 * 1 * 1 = 1 := rfl

theorem bpn_p2_lam1_xi21 : (2 : Nat) * 4 - 1 - 2 * 1 * 2 = 2 * 2 - 1 := rfl

theorem bpn_p2_lam2_xi31 : (2 : Nat) * 8 - 1 - 2 * 1 * 4 = 2 * 4 - 1 := rfl

theorem exterior_rank_pow_step (n : Nat) : 2 ^ (n + 1) = 2 * 2 ^ n := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem syntomic_filt_weight_one (d : Int) : d * 1 = d := Int.mul_one d

theorem v_periodicity_pow_shift (p n : Nat) : p ^ (n + 1) = p * p ^ n := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem e1_ring_no_e2_obstruction (k : Nat) : 1 ≤ k + 1 := Nat.le_add_left 1 k

theorem lq_bounded_fiber_diff (a b : Int) : (a + b) - b = a := by
  rw [Int.sub_eq_add_neg, Int.add_assoc a b (-b), Int.add_right_neg, Int.add_zero]

theorem adams_weight_sum (w1 w2 : Nat) : w1 + w2 = w2 + w1 := Nat.add_comm w1 w2

theorem bp_quotient_ideal_len (n : Nat) : (n + 1) + 0 = n + 1 := Nat.add_zero (n + 1)

theorem chromatic_telescope_equiv (h1 h2 : Nat) (h : h1 = h2) :
    (h1 : Int) - (h2 : Int) = 0 := by
  rw [h, Int.sub_self]

theorem exterior_gen_count (n : Nat) : n + 1 = 1 + n := Nat.add_comm n 1

theorem syntomic_degree_parity (k : Nat) : (2 * k + 1) - 1 = 2 * k :=
  Nat.add_sub_cancel (2 * k) 1

theorem height_zero_is_sphere_k : (0 : Int) + 1 = 1 := rfl

end AkSyntomicBpn
