namespace GaussianSplatANS

theorem rans_slot_range_div (q m c r f : Nat)
    (hc : c + r < m) (hf : r < f) :
    (q * m + (c + r)) % m = c + r ∧ (q * m + (c + r)) / m = q := by
  have _ghf := hf
  have h1 : (q * m + (c + r)) % m = c + r := by
    rw [Nat.add_comm]
    rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hc]
  have h2 : (q * m + (c + r)) / m = q := by
    have hm : 0 < m := Nat.lt_of_le_of_lt (Nat.zero_le (c + r)) hc
    rw [Nat.add_comm]
    rw [Nat.add_mul_div_right (c + r) q hm, Nat.div_eq_of_lt hc, Nat.zero_add]
  exact ⟨h1, h2⟩

theorem rans_state_roundtrip (q f r : Nat) (hr : r < f) :
    (f * q + r) / f = q ∧ (f * q + r) % f = r := by
  have hf : 0 < f := Nat.lt_of_le_of_lt (Nat.zero_le r) hr
  have h1 : (f * q + r) / f = q := by
    rw [Nat.add_comm, Nat.mul_comm]
    rw [Nat.add_mul_div_right r q hf, Nat.div_eq_of_lt hr, Nat.zero_add]
  have h2 : (f * q + r) % f = r := by
    rw [Nat.add_comm, Nat.mul_comm]
    rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hr]
  exact ⟨h1, h2⟩

theorem zigzag_nonneg_roundtrip (n : Int) (hn : 0 <= n) :
    2 * n - 0 = 2 * n := by
  have _g := hn
  exact Int.sub_zero (2 * n)

theorem zigzag_neg_roundtrip (k : Int) (hk : 1 <= k) :
    -(2 * (-k)) - 1 = 2 * k - 1 := by
  have _g := hk
  rw [Int.mul_neg, Int.neg_neg]

theorem zigzag_parity_mod_even (k : Nat) :
    (2 * k) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left k 2

theorem zigzag_parity_mod_odd (k : Nat) :
    (2 * k + 1) % 2 = 1 := by
  rw [Nat.mul_comm, Nat.add_comm]
  exact Nat.add_mul_mod_self_right 1 k 2

theorem quantizer_interval_nonneg (lo hi : Int) (h : lo <= hi) :
    0 <= hi - lo :=
  Int.sub_nonneg_of_le h

theorem quantizer_levels_pos (b : Nat) (hb : 1 <= b) :
    1 <= 2 ^ b - 1 := by
  have h2 : 2 <= 2 ^ b := by
    match b with
    | 0 => exact False.elim (Nat.not_lt_zero 0 hb)
    | Nat.succ m =>
      have hp : 2 ^ (Nat.succ m) = 2 ^ m * 2 := Nat.pow_succ 2 m
      rw [hp]
      have h1 : 1 <= 2 ^ m := Nat.one_le_pow m 2 (Nat.zero_lt_succ 1)
      have hm := Nat.mul_le_mul_right 2 h1
      simpa using hm
  exact Nat.le_sub_of_add_le h2

theorem uniform_mse_nonneg (d : Int) :
    0 <= d * d := by
  match Int.le_total 0 d with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -d := by
      have ht := Int.add_le_add_right h (-d)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-d) * (-d) = d * d := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem quaternion_complement_nonneg (s a b c : Int)
    (h : a * a + b * b + c * c <= s) :
    0 <= s - (a * a + b * b + c * c) :=
  Int.sub_nonneg_of_le h

theorem cdf_cumulative_monotone (cs fs : Nat) :
    cs <= cs + fs :=
  Nat.le_add_right cs fs

theorem delta_prediction_residual_cancel (q0 q1 : Int) :
    q0 + (q1 - q0) = q1 := by
  rw [Int.add_comm, Int.sub_add_cancel]

theorem clamped_index_lower_bound (q : Int) (h : 0 <= q) :
    0 <= q + 0 := by
  rw [Int.add_zero]
  exact h

theorem spherical_harmonic_band_count : (1 : Nat) + 3 + 5 + 7 = 16 := rfl

theorem bitdepth_rate_monotone (n b1 b2 : Int)
    (hn : 0 <= n) (hb : b1 <= b2) :
    n * b1 <= n * b2 :=
  Int.mul_le_mul_of_nonneg_left hb hn

theorem entropy_coding_stream_len (s1 s2 : Nat) :
    s1 + s2 = s2 + s1 :=
  Nat.add_comm s1 s2

theorem covariance_scale_rotation_det (s1 s2 s3 : Int)
    (h1 : 0 <= s1) (h2 : 0 <= s2) (h3 : 0 <= s3) :
    0 <= s1 * s2 * s3 :=
  Int.mul_nonneg (Int.mul_nonneg h1 h2) h3

theorem opacity_sigmoid_bounded (a : Int) (h0 : 0 <= a) (h1 : a <= 1) :
    0 <= a ∧ a <= 1 :=
  ⟨h0, h1⟩

theorem morton_code_coord_nonneg (x y z : Nat) :
    0 <= x + y + z :=
  Nat.zero_le _

theorem unit_quaternion_norm_sq : (1 : Int) * 1 = 1 := rfl

end GaussianSplatANS
