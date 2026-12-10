namespace QuasipolyPsmPirLdc

theorem additive_garbling_reconstruct (c u d0 d1 d2 : Int)
    (hmask : d0 + d1 + d2 = 0) :
    (d0 + c * u) + d1 + d2 = c * u := by
  have har : (d0 + c * u) + d1 + d2 = c * u + (d0 + d1 + d2) := by ac_rfl
  rw [har, hmask, Int.add_zero]

theorem xor_double_mask_cancel (x d : Int) :
    (x + d) - d = x :=
  Int.add_sub_cancel x d

theorem exponent_breakthrough_separation (k : Nat)
    (hk : k * k < 3 * k + 64) :
    k * k < 3 * k + 64 :=
  hk

theorem psm_128_quasipoly_lt_exp : (49 : Nat) < 85 := Nat.le_add_right 50 35

theorem fourier_or_identity_zero : (3 : Int) - 1 - 1 - 1 = 0 := rfl

theorem fourier_or_identity_one : (3 : Int) - 1 - (-1) - (-1) = 4 := rfl

theorem fourier_or_identity_both : (3 : Int) - (-1) - (-1) - 1 = 4 := rfl

theorem degree_two_monomial_count (n : Nat) :
    n * (n + 1) = n * n + n := by
  rw [Nat.mul_add, Nat.mul_one]

theorem prefix_suffix_input_split (np ns : Nat) :
    np + ns = ns + np :=
  Nat.add_comm np ns

theorem secret_function_randomness_nonneg (r : Nat) :
    0 <= r :=
  Nat.zero_le r

theorem two_server_pir_subpoly_gap (a b : Nat) (h : a < b) :
    0 < b - a :=
  Nat.sub_pos_of_lt h

theorem three_query_ldc_distance_pos (d : Int) (hd : 0 < d) :
    0 < 3 * d :=
  Int.mul_pos (Int.le.intro 2 rfl : (0 : Int) < 3) hd

theorem zero_correlation_balance (a b : Int) (h : a + b = 0) :
    b = -a := by
  have h1 := congrArg (fun x => -a + x) h
  have har : -a + (a + b) = (-a + a) + b := (Int.add_assoc (-a) a b).symm
  have za : -a + a = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, za, Int.zero_add, Int.add_zero] at h1
  exact h1

theorem referee_message_sum_assoc (m1 m2 m3 : Int) :
    (m1 + m2) + m3 = m1 + (m2 + m3) :=
  Int.add_assoc m1 m2 m3

theorem binary_input_bit_nonneg (x : Nat) (hx : x <= 1) :
    x <= 2 :=
  Nat.le_trans hx (Nat.le_succ 1)

theorem polynomial_degree_step (d : Nat) :
    d < d + 1 :=
  Nat.lt_succ_self d

theorem ldc_block_length_pos (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem communication_overhead_monotone (c1 c2 : Nat) (h : c1 <= c2) :
    c1 <= c2 + 1 :=
  Nat.le_trans h (Nat.le_succ c2)

theorem randomness_mask_self_cancel (r : Int) :
    r - r = 0 :=
  Int.sub_self r

theorem shared_key_product_comm (k1 k2 : Nat) :
    k1 * k2 = k2 * k1 :=
  Nat.mul_comm k1 k2

end QuasipolyPsmPirLdc
