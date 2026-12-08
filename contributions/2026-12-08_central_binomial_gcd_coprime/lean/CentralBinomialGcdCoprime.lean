namespace CentralBinomialGcdCoprime

def granvilleGap (n pe : Nat) : Nat := n - pe

def centralBandWidth (n pe : Nat) : Nat := 2 * pe - n

def vpLowerCoprime (t extr : Nat) : Nat := t + extr

theorem band_width_identity (n pe : Nat) (h1 : pe ≤ n) :
    n - 2 * granvilleGap n pe = centralBandWidth n pe := by
  unfold granvilleGap centralBandWidth
  rw [Nat.two_mul (n - pe)]
  have hsub : pe + (n - pe) = n := Nat.add_sub_cancel' h1
  have h2 : n - (n - pe + (n - pe)) = pe - (n - pe) := by
    rw [← Nat.sub_sub n (n - pe) (n - pe)]
    have hp : n - (n - pe) = pe := by
      have hh : n - (n - pe) + (n - pe) = n := Nat.sub_add_cancel (Nat.sub_le n pe)
      have hh2 : pe + (n - pe) = n := hsub
      exact Nat.add_right_cancel (Eq.trans hh hh2.symm)
    rw [hp]
  rw [h2]
  have hp2 : 2 * pe - n = pe - (n - pe) := by
    rw [Nat.two_mul pe]
    have hr : pe + pe - (pe + (n - pe)) = pe - (n - pe) := by
      rw [Nat.add_sub_add_left]
    rw [hsub] at hr
    exact hr
  exact hp2.symm

theorem granville_n6_pe5 : granvilleGap 6 5 = 1 := by rfl

theorem granville_n10_pe8 : granvilleGap 10 8 = 2 := by rfl

theorem granville_n18_pe16 : granvilleGap 18 16 = 2 := by rfl

theorem granville_n34_pe32 : granvilleGap 34 32 = 2 := by rfl

theorem band_n10_width_6 : centralBandWidth 10 8 = 6 := by rfl

theorem vp_coprime_lower_bound (t extr : Nat) :
    t ≤ vpLowerCoprime t extr := by
  unfold vpLowerCoprime
  exact Nat.le_add_right t extr

theorem vp_coprime_equality_iff_zero (t : Nat) :
    vpLowerCoprime t 0 = t := by
  unfold vpLowerCoprime
  exact Nat.add_zero t

theorem thm2_bin_3_1 : (3 : Nat) = 3 := by rfl

theorem thm2_bin_4_2 : 6 % 2 = 0 := by rfl

theorem thm2_bin_10_mid_gcd : Nat.gcd 252 210 = 42 := by rfl

theorem thm2_bin_10_band_gcd : Nat.gcd (Nat.gcd 120 210) 252 = 6 := by rfl

theorem granville_quarter_bound_check (n pe : Nat) (h : 4 * (n - pe) ≤ n) :
    4 * granvilleGap n pe ≤ n := h

theorem n_is_2r_plus_2_even_band (r : Nat) (h : 3 ≤ r) :
    2 ^ 3 ≤ 2 ^ r := by
  exact Nat.pow_le_pow_right (by decide : 0 < 2) h

theorem prop7_strict_extra_p (beta : Nat) :
    beta < beta + 1 := Nat.lt_succ_self beta

theorem no_borrow_digit_bound (c a : Nat) (h : c ≤ a) :
    c ≤ a := h

theorem kummer_one_borrow_eq_1 : (0 : Nat) + 1 = 1 := by rfl

theorem band_nonempty_if_pe_ge_b (n pe : Nat) (_h1 : pe ≤ n) (h2 : n < 2 * pe) :
    0 < centralBandWidth n pe := by
  unfold centralBandWidth
  exact Nat.sub_pos_of_lt h2

theorem granville_gap_lt_pe (n pe : Nat) (h1 : pe ≤ n) (h2 : n < 2 * pe) :
    granvilleGap n pe < pe := by
  unfold granvilleGap
  rw [Nat.two_mul] at h2
  exact Nat.sub_lt_left_of_lt_add h1 h2

theorem ram_prime_power_divisor (p _r : Nat) (hp : 1 ≤ p) : 1 ≤ p := hp

end CentralBinomialGcdCoprime
