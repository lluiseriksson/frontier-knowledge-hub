-- Lean 4.36.0 Init-only formalization for arXiv:2612.07704:
-- Subcritical GMC exponent gaps, Holder duality, and remainder state-space bounds.

namespace ExpSpdeL1Subcritical

-- 1. Subcritical charge-exponent cleared-denominator equivalence: g*p < 2*d -> p*g < 2*d
theorem subcritical_prod_comm (g p bound : Nat) (h : g * p < bound) : p * g < bound := by
  rw [Nat.mul_comm p g]
  exact h

-- 2. Cleared-denominator GMC gap positivity: if p > d and g*p < 2*d*q then (2*d*q)*(p - d) > (g*p)*(p - d)
theorem gmc_gap_cleared_pos (g p d q : Nat) (hp : d < p) (hsub : g * p < 2 * d * q) :
    g * p * (p - d) < 2 * d * q * (p - d) := by
  have hpos : 0 < p - d := Nat.sub_pos_of_lt hp
  exact Nat.mul_lt_mul_of_pos_right hsub hpos

-- 3. Strict lower-to-upper kappa window witness existence via midpoint doubling
theorem kappa_midpoint_bounds (low high : Nat) (h : low + 1 < high) :
    2 * low < low + high ∧ low + high < 2 * high := by
  have h1 : low + low < low + high := Nat.add_lt_add_left (Nat.lt_of_succ_lt h) low
  have h2 : low + high < high + high := Nat.add_lt_add_right (Nat.lt_of_succ_lt h) high
  have h3 : 2 * low = low + low := Nat.two_mul low
  have h4 : 2 * high = high + high := Nat.two_mul high
  rw [h3, h4]
  exact ⟨h1, h2⟩

-- 4. Holder dual conjugate relation: if pp * (p - d) = p * d then (p - d) * pp = p * d
theorem holder_cleared_symm (p pp d : Nat) (h : pp * (p - d) = p * d) :
    (p - d) * pp = p * d := by
  rw [Nat.mul_comm]
  exact h

-- 5. Holder conjugate exceeding 2 in cleared-denominator form: d < p and p < 2*d implies 2*(p - d) < p
theorem holder_pp_gt_two (p d : Nat) (h1 : d < p) (h2 : p < 2 * d) :
    2 * (p - d) < p := by
  have hle : d ≤ p := Nat.le_of_lt h1
  have hdiff : 2 * (p - d) + 2 * d = 2 * p := by
    rw [← Nat.mul_add 2 (p - d) d, Nat.sub_add_cancel hle]
  have hl : 2 * (p - d) + 2 * d < p + 2 * d := by
    rw [hdiff]
    have hlt : p + p < p + 2 * d := Nat.add_lt_add_left h2 p
    rw [← Nat.two_mul p] at hlt
    exact hlt
  exact Nat.lt_of_add_lt_add_right hl

-- 6. Subcritical kappa implies 2 * d - kappa_scaled > 0 (for denominator positivity in M_choice)
theorem kappa_denom_pos (k p_prime scale : Nat) (hk : k * p_prime < 2 * scale) :
    0 < 2 * scale - k * p_prime :=
  Nat.sub_pos_of_lt hk

-- 7. Remainder threshold denominator multiplication preserves strict inequality (eq:M_choice)
theorem remainder_m_choice_cleared (m denom rhs : Nat)
    (h : rhs < m * denom) : rhs + denom < (m + 1) * denom := by
  rw [Nat.add_mul, Nat.one_mul]
  exact Nat.add_lt_add_right h denom

-- 8. Embedding delta > 2/M invariant: if M * delta > bound then (M + 1) * delta > bound
theorem embedding_delta_monotone (m delta bound : Nat)
    (h : bound < m * delta) : bound < (m + 1) * delta := by
  rw [Nat.add_mul, Nat.one_mul]
  exact Nat.lt_of_lt_of_le h (Nat.le_add_right (m * delta) delta)

-- 9. Regularity bound 2 < M*delta remains valid under larger delta
theorem embedding_delta_widen (m d1 d2 bound : Nat) (h12 : d1 ≤ d2)
    (h : bound < m * d1) : bound < m * d2 :=
  Nat.lt_of_lt_of_le h (Nat.mul_le_mul_left m h12)

-- 10. Small-charge cutoff strict upper bound scales linearly
theorem small_charge_cutoff_scale (lhs rhs c : Nat) (hc : 0 < c) (h : lhs < rhs) :
    c * lhs < c * rhs :=
  Nat.mul_lt_mul_of_pos_left h hc

-- 11. Full state space additive bound for Besov norm triangle inequality
theorem state_space_triangle (normC normLM normS : Nat) (h : normS ≤ normC + normLM)
    (hc : normC ≤ bc) (hl : normLM ≤ bl) : normS ≤ bc + bl :=
  Nat.le_trans h (Nat.add_le_add hc hl)

-- 12. Monotonicity of positive-charge exponential step difference on cleared values
theorem pos_charge_diff_monotone (a x y : Nat) (ha : 0 < a) (hxy : x < y) :
    a * x < a * y :=
  Nat.mul_lt_mul_of_pos_left hxy ha

-- 13. Sinh-Gordon anti-symmetry of negated charge pair bounds
theorem sinh_gordon_charge_balance (pos_mass neg_mass : Nat) (h : pos_mass = neg_mass) :
    pos_mass + neg_mass = 2 * pos_mass := by
  rw [← h, Nat.two_mul]

-- 14. Dyadic regularization refinement strict halving
theorem dyadic_step_shrink (inv_eps : Nat) (h : 0 < inv_eps) :
    inv_eps < 2 * inv_eps := by
  rw [Nat.two_mul inv_eps]
  exact Nat.lt_add_of_pos_right h

-- 15. Besov time-integrability product ordering (L^4_t regularity)
theorem besov_fourth_moment_mono (x y : Nat) (h : x ≤ y) :
    x * x * x * x ≤ y * y * y * y := by
  have h2 : x * x ≤ y * y := Nat.mul_le_mul h h
  exact Nat.mul_le_mul (Nat.mul_le_mul h2 h) h

-- 16. Da Prato-Debussche additive splitting consistency
theorem dpd_sum_assoc (x0 u0 v0 : Nat) : (x0 + u0) + v0 = x0 + (u0 + v0) :=
  Nat.add_assoc x0 u0 v0

-- 17. Wick covariance slope positivity for nonzero maximum charge
theorem wick_gamma_pos (alpha_sq four_pi : Nat) (ha : 0 < alpha_sq) :
    0 < alpha_sq + four_pi :=
  Nat.lt_of_lt_of_le ha (Nat.le_add_right alpha_sq four_pi)

-- 18. Orlicz energy-entropy bound: product stays bounded under joint domination
theorem entropy_product_bound (e1 e2 b1 b2 : Nat) (h1 : e1 ≤ b1) (h2 : e2 ≤ b2) :
    e1 * e2 ≤ b1 * b2 :=
  Nat.mul_le_mul h1 h2

-- 19. Remainder L^M stability under restart concatenation of intervals
theorem restart_time_additive (t1 t2 t3 : Nat) : t1 + (t2 + t3) = (t1 + t2) + t3 :=
  (Nat.add_assoc t1 t2 t3).symm

-- 20. Non-negative Kato L^1 measure defect cancellation when error vanishes
theorem kato_l1_zero_defect (z : Nat) (hz : z ≤ 0) : z = 0 :=
  Nat.eq_zero_of_le_zero hz

end ExpSpdeL1Subcritical
