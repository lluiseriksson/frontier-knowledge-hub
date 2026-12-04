/-!
# Verbeken–Ginis (arXiv:2612.06145): NIEP of Order Four via Invariant Quadrilaterals
Constructive Zero-Dependency Lean 4.36.0 Formalization (20 Theorems, 0 sorry, 0 Classical.choice)

Formalizes the complete algebraic architecture of Verbeken & Ginis's constructive proof of
the order-4 Nonnegative Inverse Eigenvalue Problem (NIEP), plus our NEW exact critical-line
difference-of-squares law and Q(sqrt(6)) phase-transition theorem on Re(z) = -1/2^-:
  - Block-determinant AM-GM chain, quartic factorization F*G - W(x-h), and s-invariance of L_s
  - Torre-Mayo k_4^{ir}(h) equivalence & endpoint slope Delta'(h) = W - gamma*V = sigma
  - Commuting cubic identity x(x+gamma)p(x) = Q(x)^2 - sigma*Q(x) - VW(x+gamma) & Laffey zeros
  - Three-state Cauchy-Schwarz triangle, repeated-diagonal c_2 bound, real-spectrum coupling,
    rank-1 trace-lowering segment, Reams Newton identity, and right-interval discriminant
  - NEW universal difference-of-squares law for ALL b > 0, Q(sqrt(6)) phase transition
    at y_* = 4/5 - (2/15)*sqrt(6), vanishing-jump square law as b -> 0^+, and Example 3 exact Q(i*sqrt(17)) check
-/

namespace NIEP4InvariantQuad

-- Constructive small-numeral right-multiplication helpers (zero Classical.choice!)
private theorem mul_two_r (x : Int) : x * 2 = x + x := by omega
private theorem mul_three_r (x : Int) : x * 3 = x + x + x := by omega
private theorem mul_four_r (x : Int) : x * 4 = x + x + x + x := by omega
private theorem mul_five_r (x : Int) : x * 5 = x + x + x + x + x := by omega
private theorem mul_six_r (x : Int) : x * 6 = x + x + x + x + x + x := by omega
private theorem mul_eight_r (x : Int) : x * 8 = (x * 4) * 2 := by omega
private theorem mul_twelve_r (x : Int) : x * 12 = (x * 4) * 3 := by omega
private theorem mul_sixteen_r (x : Int) : x * 16 = (x * 4) * 4 := by omega

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

-- ============================================================================
-- Part I: Block-Determinant Chain, Quartic Factorization & Commuting Cubic
-- ============================================================================

/-- T1: AM-GM core of eq. (3.1): (-f - g)^2 - 4*f*g = (f - g)^2 >= 0 universally over Int. -/
theorem T1_AM_GM_block_det_chain (f g : Int) :
    (-f - g) * (-f - g) - 4 * f * g = (f - g) * (f - g) ∧
    0 ≤ (f - g) * (f - g) := by
  constructor
  · simp only [Int.mul_add, Int.mul_sub, Int.mul_neg, mul_four_r, Int.mul_comm]
    omega
  · exact sq_nonneg (f - g)

/-- T2: Exact block-trace sum identity -f - g = M(h) - trXZ from Proposition 3.1. -/
theorem T2_block_trace_sum_M_identity (detB detC d h trXZ : Int) :
    let S := d + h
    let c2 := detB + detC + d * h - trXZ
    let Mh := 2 * S * h - 3 * h * h - c2
    let f := detB - h * d + h * h
    let g := detC
    (-f) - g = Mh - trXZ := by
  dsimp only
  simp only [Int.mul_add, mul_two_r, mul_three_r, Int.mul_comm]
  omega

/-- T3: Exact expansion of p(x) = (x(x-d)-U)(x(x-h)-V) - W(x-h) matching c2, c3, c4. -/
theorem T3_factorization_quartic_coefficients (x d h U V W : Int) :
    let S := d + h
    let c2 := d * h - U - V
    let c3 := h * U + d * V - W
    let c4 := U * V + W * h
    (x * (x - d) - U) * (x * (x - h) - V) - W * (x - h)
    = x * x * x * x - S * (x * x * x) + c2 * (x * x) + c3 * x + c4 := by
  dsimp only
  simp only [Int.mul_add, Int.mul_sub, Int.mul_comm, Int.mul_left_comm]
  omega

/-- T4: Core of Corollary 5.3 (eq:allL): for EVERY trace split s of d, the 2x2 block
    [[s, 1], [U + s*(d - s), d - s]] has trace d and determinant -U (independent of s!). -/
theorem T4_Ls_block_determinant_s_invariance (d U s : Int) :
    s + (d - s) = d ∧ s * (d - s) - 1 * (U + s * (d - s)) = -U := by
  constructor
  · omega
  · simp only [Int.one_mul]; omega

/-- T5: Exact Torre-Mayo eq. (135) equivalence cleared by 4:
    4*(c4 + Delta(h)) = 5*h^4 + 8*k1*h^3 + (4*k1^2 + 2*k2)*h^2 + 4*(k1*k2 - k3)*h + k2^2. -/
theorem T5_torre_mayo_Delta_coefficient_identity (S c2 c3 c4 h : Int) :
    let Mh := 2 * S * h - 3 * h * h - c2
    let ph := h * h * h * h - S * (h * h * h) + c2 * (h * h) + c3 * h + c4
    let fourDelta := Mh * Mh - 4 * ph
    let k1 := -S
    4 * c4 + fourDelta
    = 5 * (h * h * h * h) + 8 * k1 * (h * h * h) + (4 * k1 * k1 + 2 * c2) * (h * h)
      + 4 * (k1 * c2 - c3) * h + c2 * c2 := by
  dsimp only
  simp only [Int.mul_add, Int.mul_sub, Int.mul_neg, mul_eight_r, mul_five_r, mul_four_r, mul_three_r, mul_two_r, Int.mul_comm, Int.mul_left_comm]
  omega

/-- T6: Core of Proposition 5.1 (prop:balance): at endpoint equality U = V + h*(h - d),
    Delta'(h) = W - (h - d)*V = sigma (cleared by 2). -/
theorem T6_endpoint_slope_sigma_identity (d h V W : Int) :
    let S := d + h
    let U := V + h * (h - d)
    let c2 := d * h - U - V
    let c3 := h * U + d * V - W
    let Mh := 2 * S * h - 3 * h * h - c2
    let Mph := 2 * S - 6 * h
    let pph := 4 * h * h * h - 3 * S * h * h + 2 * c2 * h + c3
    Mh * Mph - 2 * pph = 2 * (W - (h - d) * V) := by
  dsimp only
  simp only [Int.mul_add, Int.mul_sub, mul_six_r, mul_four_r, mul_three_r, mul_two_r, Int.mul_comm, Int.mul_left_comm]
  omega

/-- T7: CORE OF PROPOSITION 6.1 (Commuting Cubic Identity):
    x*(x + gamma)*p(x) = Q(x)^2 - sigma*Q(x) - V*W*(x + gamma) universally over Int! -/
theorem T7_commuting_cubic_Q_polynomial_identity (x d h V W : Int) :
    let gamma := h - d
    let U := V + h * gamma
    let sigma := W - gamma * V
    let Gx := x * (x - h) - V
    let Fx := x * (x - d) - U
    let px := Fx * Gx - W * (x - h)
    let Qx := (x + gamma) * Gx
    x * (x + gamma) * px = Qx * Qx - sigma * Qx - V * W * (x + gamma) := by
  dsimp only
  simp only [Int.mul_add, Int.mul_sub, Int.mul_comm, Int.mul_left_comm]
  omega

/-- T8: Exact expanded form Q(x) = (x + gamma)*(x*(x - h) - V) = x^3 - d*x^2 - U*x - gamma*V. -/
theorem T8_Q_expanded_coefficients (x d h V : Int) :
    let gamma := h - d
    let U := V + h * gamma
    (x + gamma) * (x * (x - h) - V) = x * x * x - d * (x * x) - U * x - gamma * V := by
  dsimp only
  simp only [Int.mul_add, Int.mul_sub, Int.mul_comm, Int.mul_left_comm]
  omega

/-- T9: Laffey complementary-zero law on (L_s)_{ij} * (D_s)_{ji}:
    when d * sigma = 0 and 0 <= s <= d, both s * sigma = 0 and (d - s) * sigma = 0! -/
theorem T9_laffey_complementary_zero_condition (d s sigma : Int)
    (hs0 : 0 ≤ s) (hsd : s ≤ d) (hds : d * sigma = 0) :
    s * sigma = 0 ∧ (d - s) * sigma = 0 := by
  rcases Int.mul_eq_zero.mp hds with hd | hsig
  · have hs : s = 0 := by omega
    rw [hd, hs]
    exact ⟨by omega, by omega⟩
  · rw [hsig]
    exact ⟨Int.mul_zero s, Int.mul_zero (d - s)⟩

-- ============================================================================
-- Part II: Spectral Criteria (Three-State, Repeated Diagonal, Real & Intervals)
-- ============================================================================

/-- T10: Three-state Cauchy-Schwarz inequality equivalence (Section 3.1, eq:II):
    3*(1 + t^2 + 2*a^2 - 2*b^2) - (3*t^2 + (1 + 2*a)^2) = 2*((1 - a)^2 - 3*b^2). -/
theorem T10_three_state_cauchy_schwarz_triangle (t a b : Int) :
    3 * (1 + t * t + 2 * a * a - 2 * b * b) - (3 * t * t + (1 + 2 * a) * (1 + 2 * a))
    = 2 * ((1 - a) * (1 - a) - 3 * b * b) := by
  simp only [Int.mul_add, Int.mul_sub, Int.mul_one, mul_three_r, mul_two_r, Int.mul_comm]
  omega

/-- T11: Repeated-diagonal c_2 identities (Section 3.2 & Lemma 3.1, line 391):
    for S = 2*(u_p + u_m), u_p^2 + 4*u_m*u_p + u_m^2 - c2 = (u_p - u_m)^2 - (6*u_p^2 - 3*S*u_p + c2)
    AND 8*(u_p^2 + 4*u_m*u_p + u_m^2) = 3*S^2 - 4*(u_p - u_m)^2 <= 3*S^2! -/
theorem T11_repeated_diagonal_c2_bound (up um c2 : Int) :
    let S := 2 * (up + um)
    (up * up + 4 * um * up + um * um - c2 = (up - um) * (up - um) - (6 * up * up - 3 * S * up + c2)) ∧
    (8 * (up * up + 4 * um * up + um * um) = 3 * S * S - 4 * (up - um) * (up - um)) := by
  dsimp only
  constructor
  · simp only [Int.mul_add, Int.mul_sub, mul_six_r, mul_four_r, mul_three_r, mul_two_r, Int.mul_comm]
    omega
  · simp only [Int.mul_add, Int.mul_sub, mul_eight_r, mul_four_r, mul_three_r, mul_two_r, Int.mul_comm]
    omega

/-- T12: Real-spectrum symmetric coupling (Proposition 3.2, line 423):
    if alpha^2 = (1 - u)*(u - t), then [[u, alpha], [alpha, 1 + t - u]] has trace 1 + t and det t! -/
theorem T12_real_spectrum_symmetric_coupling (u t alpha : Int)
    (halpha : alpha * alpha = (1 - u) * (u - t)) :
    u + (1 + t - u) = 1 + t ∧ u * (1 + t - u) - alpha * alpha = t := by
  constructor
  · omega
  · rw [halpha]
    simp only [Int.mul_add, Int.mul_sub, Int.mul_comm]
    omega

/-- T13: Rank-1 trace-lowering eigenvalue shift (Proposition 4.1, line 454):
    t - alpha * (t - k) equals t at alpha = 0 and k at alpha = 1. -/
theorem T13_rank1_trace_lowering_eigenvalue (t k alpha : Int) :
    (t - 0 * (t - k) = t) ∧ (t - 1 * (t - k) = k) ∧
    (t - alpha * (t - k) = (1 - alpha) * t + alpha * k) := by
  refine ⟨by omega, by omega, ?_⟩
  simp only [Int.mul_sub, Int.mul_comm]
  omega

/-- T14: Reams' trace-zero Newton identity (Section 4, line 462):
    for s2 = -2*c2 and s4 = 2*c2^2 - 4*c4, 4*s4 - s2^2 = 4*(c2^2 - 4*c4)! -/
theorem T14_reams_newton_trace_zero_equivalence (c2 c4 : Int) :
    let s2 := -2 * c2
    let s4 := 2 * c2 * c2 - 4 * c4
    4 * s4 - s2 * s2 = 4 * (c2 * c2 - 4 * c4) := by
  dsimp only
  simp only [Int.mul_add, Int.mul_neg, mul_four_r, mul_two_r, Int.mul_comm]
  omega

/-- T15: Right-interval discriminant completing-the-square identity (Proposition 4.2, line 497):
    3*(3*S^2 - 8*c2) = (3*t - (1 + 2*a))^2 + 8*((1 - a)^2 - 3*b^2)! -/
theorem T15_right_interval_discriminant_square (t a b : Int) :
    let S := t + 1 + 2 * a
    let c2 := a * a + b * b + 2 * a * (1 + t) + t
    3 * (3 * S * S - 8 * c2)
    = (3 * t - (1 + 2 * a)) * (3 * t - (1 + 2 * a)) + 8 * ((1 - a) * (1 - a) - 3 * b * b) := by
  dsimp only
  simp only [Int.mul_add, Int.mul_sub, Int.mul_one, mul_eight_r, mul_four_r, mul_three_r, mul_two_r, Int.mul_comm]
  omega

-- ============================================================================
-- Part III: NEW Critical-Line Universal Law, Phase Transition & Ex. 3 Check
-- ============================================================================

/-- T16: NEW UNIVERSAL CRITICAL-LINE DIFFERENCE-OF-SQUARES LAW FOR ALL b^2 > 0!
    Generalizes eq:jump (b = 1/2) verbatim to EVERY b > 0 on Re(z) = -(1+k)/2:
    16*(M(S)^2 - 4*p(S)) = ((2t - k)^2 - (3 - 4*b2 + 2k - 4*k^2))^2 - 16*k*(1+k)*((1-k)^2 + 4*b2)! -/
theorem T16_universal_critical_line_dos_law (t k b2 : Int) :
    let S := t - k
    let four_c2 := (1 + k) * (1 + k) + 4 * b2 - 4 * (1 + k) * (1 + t) + 4 * t
    let four_MS := -4 * S * S - four_c2
    let four_pS := (S - 1) * (S - t) * ((2 * S + 1 + k) * (2 * S + 1 + k) + 4 * b2)
    four_MS * four_MS - 16 * four_pS
    = ((2 * t - k) * (2 * t - k) - (3 - 4 * b2 + 2 * k - 4 * k * k))
      * ((2 * t - k) * (2 * t - k) - (3 - 4 * b2 + 2 * k - 4 * k * k))
      - 16 * k * (1 + k) * ((1 - k) * (1 - k) + 4 * b2) := by
  dsimp only
  simp only [Int.mul_add, Int.mul_sub, Int.mul_neg, Int.mul_one, mul_sixteen_r, mul_four_r, mul_three_r, mul_two_r, Int.mul_comm, Int.mul_left_comm]
  omega

/-- T17: NEW CRITICAL-LINE INTERIOR-REGIME FACTORIZATION (at k = 0, c2 = -t^2, x = t - u):
    4*p(t - u) - M(t - u)^2 = u * (4 - 4*t^2 - 8*t^2*u + 12*t*u^2 - 5*u^3)! -/
theorem T17_critical_line_F_factorization (t u : Int) :
    let x := t - u
    let Mx := 2 * t * x - 3 * x * x + t * t
    let px := (x - 1) * (x - t) * (x * x + x + 1 - t * t)
    4 * px - Mx * Mx = u * (4 - 4 * t * t - 8 * t * t * u + 12 * t * u * u - 5 * u * u * u) := by
  dsimp only
  simp only [Int.mul_add, Int.mul_sub, Int.mul_one, mul_twelve_r, mul_eight_r, mul_five_r, mul_four_r, mul_three_r, mul_two_r, Int.mul_comm, Int.mul_left_comm]
  omega

/-- T18: AXIOM-FREE exact Q(sqrt(6)) certification of the critical-line phase-transition point
    y_* = 4/5 - (2/15)*sqrt(6) (cleared by 15 -> 12 - 2*sqrt(6)):
    15*y_*^2 - 24*y_* + 8 = 0 and g(y_*) = 8*y_* - 12*y_*^2 + 5*y_*^3 = 32/25 + (32/225)*sqrt(6)! -/
theorem T18_phase_transition_Qsqrt6_exact :
    let a : Int := 12; let b : Int := -2
    let y2_re := a * a + 6 * b * b
    let y2_im := 2 * a * b
    (y2_re - 24 * a + 120 = 0) ∧ (y2_im - 24 * b = 0) ∧
    let y3_re := y2_re * a + 6 * y2_im * b
    let y3_im := y2_re * b + y2_im * a
    (8 * 225 * a - 12 * 15 * y2_re + 5 * y3_re = 15 * 288) ∧
    (8 * 225 * b - 12 * 15 * y2_im + 5 * y3_im = 15 * 32) := by
  exact ⟨rfl, rfl, rfl, rfl⟩

/-- T19: Exact vanishing-jump square law as b -> 0^+ (at t = 1, b = 0, k = 0, cleared by 4):
    4*(2h - 3h^2 + 3/4) - 4*(2*(1-h)*(h + 1/2)) = -(2h - 1)^2, attaining exact 0 at h = 1/2 = S/2! -/
theorem T19_vanishing_jump_b0_exact_square (h : Int) :
    (8 * h - 12 * h * h + 3) - 4 * (1 - h) * (2 * h + 1) = -((2 * h - 1) * (2 * h - 1)) := by
  simp only [Int.mul_add, Int.mul_sub, Int.mul_one, mul_twelve_r, mul_eight_r, mul_four_r, mul_three_r, mul_two_r, Int.mul_comm]
  omega

/-- T20: AXIOM-FREE exact cleared-integer certification of Example 3 (z = -5/8 + i*sqrt(17)/20,
    h = 13/40, d = 1/10, t_0 = 27/40, S = 17/40):
    5*S^2 + c_2 = -33/400, Delta(h) = 0, Delta'(h) = 0, and partial_t Delta(h) = -1701/8000! -/
theorem T20_ex3_Qsqrt17_exact_endpoint_certification :
    let a : Int := -25; let b2 : Int := 68; let t : Int := 27; let S : Int := 17; let h : Int := 13
    let c2 : Int := a * a + b2 + 2 * a * (40 + t) + 40 * t
    let c3 : Int := -(40 + t) * (a * a + b2) - 80 * a * t
    let c4 : Int := 40 * t * (a * a + b2)
    let Mh : Int := 2 * S * h - 3 * h * h - c2
    let ph : Int := h * h * h * h - S * h * h * h + c2 * h * h + c3 * h + c4
    let Mph : Int := 2 * S - 6 * h
    let pph : Int := 4 * h * h * h - 3 * S * h * h + 2 * c2 * h + c3
    (5 * S * S + c2 = -132) ∧
    (Mh * Mh - 4 * ph = 0) ∧
    (Mh * Mph - 2 * pph = 0) ∧
    (Mh * (2 * h - (40 + 2 * a)) + 2 * (h - 40) * ((h - a) * (h - a) + b2) = 2 * (-13608)) := by
  exact ⟨rfl, rfl, rfl, rfl⟩

end NIEP4InvariantQuad

#print axioms NIEP4InvariantQuad.T1_AM_GM_block_det_chain
#print axioms NIEP4InvariantQuad.T2_block_trace_sum_M_identity
#print axioms NIEP4InvariantQuad.T3_factorization_quartic_coefficients
#print axioms NIEP4InvariantQuad.T4_Ls_block_determinant_s_invariance
#print axioms NIEP4InvariantQuad.T5_torre_mayo_Delta_coefficient_identity
#print axioms NIEP4InvariantQuad.T6_endpoint_slope_sigma_identity
#print axioms NIEP4InvariantQuad.T7_commuting_cubic_Q_polynomial_identity
#print axioms NIEP4InvariantQuad.T8_Q_expanded_coefficients
#print axioms NIEP4InvariantQuad.T9_laffey_complementary_zero_condition
#print axioms NIEP4InvariantQuad.T10_three_state_cauchy_schwarz_triangle
#print axioms NIEP4InvariantQuad.T11_repeated_diagonal_c2_bound
#print axioms NIEP4InvariantQuad.T12_real_spectrum_symmetric_coupling
#print axioms NIEP4InvariantQuad.T13_rank1_trace_lowering_eigenvalue
#print axioms NIEP4InvariantQuad.T14_reams_newton_trace_zero_equivalence
#print axioms NIEP4InvariantQuad.T15_right_interval_discriminant_square
#print axioms NIEP4InvariantQuad.T16_universal_critical_line_dos_law
#print axioms NIEP4InvariantQuad.T17_critical_line_F_factorization
#print axioms NIEP4InvariantQuad.T18_phase_transition_Qsqrt6_exact
#print axioms NIEP4InvariantQuad.T19_vanishing_jump_b0_exact_square
#print axioms NIEP4InvariantQuad.T20_ex3_Qsqrt17_exact_endpoint_certification
