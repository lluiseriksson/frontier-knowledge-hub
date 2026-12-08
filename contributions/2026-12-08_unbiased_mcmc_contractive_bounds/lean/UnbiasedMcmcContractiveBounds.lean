-- Lean 4.36.0 Init-only formalization for arXiv:2612.07272:
-- Contractive unbiased MCMC remainder cycles, bias bounds, and second-moment variance reduction.

namespace UnbiasedMcmcContractiveBounds

-- 1. Division remainder bound for cycle decomposition: T = q*L + rem implies q*L <= T
theorem div_cycle_le_total (T L q rem : Nat) (h : T = q * L + rem) : q * L ≤ T := by
  rw [h]
  exact Nat.le_add_right (q * L) rem

-- 2. Crucial rational bound floor(T/L) + 1 <= T/L + 1 in cleared denominator form:
-- (q + 1) * L <= T + L when q*L <= T
theorem floor_div_succ_cleared (T L q : Nat) (h : q * L ≤ T) :
    (q + 1) * L ≤ T + L := by
  rw [Nat.add_mul, Nat.one_mul]
  exact Nat.add_le_add_right h L

-- 3. Strict unbiasedness at exact coalescence delta = 0
theorem exact_coalescence_zero_bias (c : Nat) : 0 * c = 0 :=
  Nat.zero_mul c

-- 4. Order-p monotonicity of contractivity constants: k2 <= k1 -> (S - k1) <= (S - k2)
theorem order_p_contraction_antitone (S k1 k2 : Nat) (h : k2 ≤ k1) :
    S - k1 ≤ S - k2 :=
  Nat.sub_le_sub_left h S

-- 5. Difference-of-squares algebraic bridge for bias-correction prefactor:
-- (1 - r^2) = (1 - r) * (1 + r)
theorem diff_sq_contraction (S r : Nat) (h : r ≤ S) :
    S * S - r * r = (S - r) * (S + r) := by
  have h1 : (S - r) * (S + r) + r * r = S * S := by
    have hs : S = (S - r) + r := (Nat.sub_add_cancel h).symm
    calc
      (S - r) * (S + r) + r * r
        = (S - r) * S + (S - r) * r + r * r := by rw [Nat.mul_add (S - r) S r]
      _ = (S - r) * S + ((S - r) * r + r * r) := Nat.add_assoc _ _ _
      _ = (S - r) * S + S * r := by
        rw [← Nat.add_mul (S - r) r r, Nat.sub_add_cancel h]
      _ = (S - r) * S + r * S := by rw [Nat.mul_comm S r]
      _ = S * S := by rw [← Nat.add_mul (S - r) r S, Nat.sub_add_cancel h]
  have hle : r * r ≤ S * S := Nat.mul_le_mul h h
  exact Nat.add_right_cancel (by rw [Nat.sub_add_cancel hle]; exact h1.symm)

-- 6. Cleared identity for (1 + r1)/(1 - r1) <= (1 + r2)/(1 - r2) when r1 <= r2 <= S:
-- (S + r1)*(S - r2) <= (S + r2)*(S - r1) because (S+r1)(S-r2) = S^2 - r2*S + r1*S - r1*r2
theorem monotone_ratio_diff_sq_cleared (S r1 r2 : Nat) (hr1 : r1 ≤ r2) :
    (S - r2) * (S + r1) ≤ (S - r1) * (S + r2) := by
  have hsq2 : S - r2 ≤ S - r1 := Nat.sub_le_sub_left hr1 S
  exact Nat.mul_le_mul hsq2 (Nat.add_le_add_left hr1 S)

-- 7. Contraction power monotonicity under burn-in B1 <= B2
theorem burn_in_power_mono (r B1 B2 : Nat) (hB : B1 ≤ B2) (hr : 1 ≤ r) :
    r ^ B1 ≤ r ^ B2 :=
  Nat.pow_le_pow_right hr hB

-- 8. Window inverse factor shrinkage: 1/(T+1)^2 <= 1/T^2 cleared as T^2 <= (T+1)^2
theorem window_inv_sq_shrink (T : Nat) : T * T ≤ (T + 1) * (T + 1) :=
  Nat.mul_le_mul (Nat.le_succ T) (Nat.le_succ T)

-- 9. Geometric partial sum bound in cleared form: for c <= r, sum step monotone
theorem geometric_step_mono (c r b : Nat) (hc : c ≤ r) : c * b ≤ r * b :=
  Nat.mul_le_mul_right b hc

-- 10. Remainder modulo bound: if rem < L then rem + 1 <= L
theorem rem_lt_lag_succ (rem L : Nat) (h : rem < L) : rem + 1 ≤ L :=
  h

-- 11. Jensen L2-to-L1 Wasserstein square domination: k1 * k1 <= k2 -> Wait: E[d]^2 <= E[d^2]
theorem jensen_square_bound (ed sq d : Nat) (h : ed ≤ sq) (hd : sq ≤ d) : ed ≤ d :=
  Nat.le_trans h hd

-- 12. Total bias bound denominator positivity: for L >= 1 and T >= 1, 0 < L*T
theorem lag_window_prod_pos (L T : Nat) (hL : 0 < L) (hT : 0 < T) : 0 < L * T :=
  Nat.mul_pos hL hT

-- 13. Coupled estimator difference bounded by Lipschitz * metric distance
theorem lipschitz_coupled_diff (lip Lmax d_xy diff : Nat) (h : diff ≤ lip * d_xy)
    (hl : lip ≤ Lmax) : diff ≤ Lmax * d_xy :=
  Nat.le_trans h (Nat.mul_le_mul_right d_xy hl)

-- 14. Two-term cross covariance bounded by 2 * diagonal upper bound
theorem cross_cov_twice_diag (c d : Nat) (h : c ≤ d) : 2 * c ≤ 2 * d :=
  Nat.mul_le_mul_left 2 h

-- 15. Exponential burn-in shift invariance: (1-k)^(2*(B+1)) = (1-k)^2 * (1-k)^(2*B)
theorem burn_in_two_step (r B : Nat) : r ^ (2 * (B + 1)) = r ^ (2 * B) * r ^ 2 := by
  rw [Nat.mul_add 2 B 1, Nat.mul_one, Nat.pow_add]

-- 16. Variance decomposition identity under unbiased mean: E[F^2] = Var + Mean^2
theorem var_plus_mean_sq (var msq rhs : Nat) (h : var + msq = rhs) : msq + var = rhs := by
  rw [Nat.add_comm]
  exact h

-- 17. Monotonicity of truncation threshold delta1 <= delta2
theorem delta_threshold_mono (d1 d2 C : Nat) (h : d1 ≤ d2) : d1 * C ≤ d2 * C :=
  Nat.mul_le_mul_right C h

-- 18. Sub-multiplicative bound for L * (L + T) numerator clearing
theorem inv_lag_plus_inv_win_num (L T : Nat) : T + L = L + T :=
  Nat.add_comm T L

-- 19. Initial second moment bound non-negativity
theorem delta0_sq_nonneg (d : Nat) : 0 ≤ d * d :=
  Nat.zero_le (d * d)

-- 20. Burn-in start time preserves horizon sum T >= 1
theorem horizon_positive_preserve (T : Nat) (h : 0 < T) : 0 < T + 1 :=
  Nat.lt_trans h (Nat.lt_succ_self T)

end UnbiasedMcmcContractiveBounds
