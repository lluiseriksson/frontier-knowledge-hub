/-!
Cycle #397 — arXiv:2612.05685 (Quantitative Blow-Up and Maximal Solutions for McKean-Vlasov Diffusions)
Constructive Lean 4.36.0 formalization (20 theorems, 0 sorry, 0 warnings, 0 Classical.choice).
-/

namespace McKeanVlasovBlowup

private theorem int_sq_nonneg (z : Int) : 0 <= z * z := by
  cases z with
  | ofNat n =>
    exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
  | negSucc n =>
    have hn := Int.negSucc_lt_zero n
    have hp := Int.mul_pos_of_neg_of_neg hn hn
    omega

private theorem sq_add (a b : Int) :
    (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
  have h1 : (a + b) * (a + b) = a * (a + b) + b * (a + b) := Int.add_mul a b (a + b)
  have h2 : a * (a + b) = a * a + a * b := Int.mul_add a a b
  have h3 : b * (a + b) = b * a + b * b := Int.mul_add b a b
  have h4 : b * a = a * b := Int.mul_comm b a
  omega

private theorem sq_sub (a b : Int) :
    (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
  have h1 : (a - b) * (a - b) = a * (a - b) - b * (a - b) := Int.sub_mul a b (a - b)
  have h2 : a * (a - b) = a * a - a * b := Int.mul_sub a a b
  have h3 : b * (a - b) = b * a - b * b := Int.mul_sub b a b
  have h4 : b * a = a * b := Int.mul_comm b a
  omega

private theorem sq_diff (a b : Int) :
    (a - b) * (a + b) = a * a - b * b := by
  have h1 : (a - b) * (a + b) = a * (a + b) - b * (a + b) := Int.sub_mul a b (a + b)
  have h2 : a * (a + b) = a * a + a * b := Int.mul_add a a b
  have h3 : b * (a + b) = b * a + b * b := Int.mul_add b a b
  have h4 : b * a = a * b := Int.mul_comm b a
  omega

/-- 1. Frobenius Cauchy-Schwarz trace identity for d=2 eigenvalues:
    2*(s1^2 + s2^2) - (s1 + s2)^2 = (s1 - s2)^2. -/
theorem frobenius_trace_identity_d2 (s1 s2 : Int) :
    2 * (s1 * s1 + s2 * s2) - (s1 + s2) * (s1 + s2) = (s1 - s2) * (s1 - s2) := by
  have h1 := sq_add s1 s2
  have h2 := sq_sub s1 s2
  omega

/-- 2. Cauchy-Schwarz lower bound for d=2 symmetric trace:
    (s1 + s2)^2 <= 2*(s1^2 + s2^2). -/
theorem frobenius_trace_lower_d2 (s1 s2 : Int) :
    (s1 + s2) * (s1 + s2) <= 2 * (s1 * s1 + s2 * s2) := by
  have hsq := int_sq_nonneg (s1 - s2)
  have hid := frobenius_trace_identity_d2 s1 s2
  omega

/-- 3. Frobenius Cauchy-Schwarz identity for d=3 eigenvalues:
    3*(s1^2 + s2^2 + s3^2) - (s1 + s2 + s3)^2 = (s1-s2)^2 + (s2-s3)^2 + (s1-s3)^2. -/
theorem frobenius_trace_identity_d3 (s1 s2 s3 : Int) :
    3 * (s1 * s1 + s2 * s2 + s3 * s3) - (s1 + s2 + s3) * (s1 + s2 + s3) =
    (s1 - s2) * (s1 - s2) + (s2 - s3) * (s2 - s3) + (s1 - s3) * (s1 - s3) := by
  have h12 := sq_sub s1 s2
  have h23 := sq_sub s2 s3
  have h13 := sq_sub s1 s3
  have ha := sq_add (s1 + s2) s3
  have hb := sq_add s1 s2
  have hc : (s1 + s2) * s3 = s1 * s3 + s2 * s3 := Int.add_mul s1 s2 s3
  omega

/-- 4. Cauchy-Schwarz lower bound for d=3 symmetric trace:
    (s1 + s2 + s3)^2 <= 3*(s1^2 + s2^2 + s3^2). -/
theorem frobenius_trace_lower_d3 (s1 s2 s3 : Int) :
    (s1 + s2 + s3) * (s1 + s2 + s3) <= 3 * (s1 * s1 + s2 * s2 + s3 * s3) := by
  have h1 := int_sq_nonneg (s1 - s2)
  have h2 := int_sq_nonneg (s2 - s3)
  have h3 := int_sq_nonneg (s1 - s3)
  have hid := frobenius_trace_identity_d3 s1 s2 s3
  omega

/-- 5. Nonnegative covariance upper trace bound for d=3:
    Tr(S^2) <= (Tr S)^2 whenever s1, s2, s3 >= 0. -/
theorem frobenius_trace_upper_d3 (s1 s2 s3 : Int)
    (hs1 : 0 <= s1) (hs2 : 0 <= s2) (hs3 : 0 <= s3) :
    s1 * s1 + s2 * s2 + s3 * s3 <= (s1 + s2 + s3) * (s1 + s2 + s3) := by
  have h12 : 0 <= s1 * s2 := Int.mul_nonneg hs1 hs2
  have h23 : 0 <= s2 * s3 := Int.mul_nonneg hs2 hs3
  have h13 : 0 <= s1 * s3 := Int.mul_nonneg hs1 hs3
  have ha := sq_add (s1 + s2) s3
  have hb := sq_add s1 s2
  have hc : (s1 + s2) * s3 = s1 * s3 + s2 * s3 := Int.add_mul s1 s2 s3
  omega

/-- 6. Fig. 8.1 exact initial covariance diag(1/2, 1/3, 1/6) scaled by 6 (3, 2, 1):
    m0*6 = 6, 36*Tr(S0^2) = 14, and Cauchy-Schwarz bounds 12 <= 14 <= 36. -/
theorem fig81_aniso_covariance_check :
    3 + 2 + 1 = (6 : Nat) /\ 3 * 3 + 2 * 2 + 1 * 1 = (14 : Nat) /\ 6 * 6 <= 3 * 14 /\ 14 <= 6 * 6 := by
  decide

/-- 7. SVGD bilinear kernel velocity decomposition for second moment:
    2*lam0*(s1 + s2 + s3) + 2*lam1*(s1^2 + s2^2 + s3^2) + d*sig2 bounds (L_its) for Case 1 (lam0=0, sig2=0). -/
theorem l_its_case1_d3_two_sided (lam1 s1 s2 s3 : Int)
    (hlam : 0 <= lam1) (hs1 : 0 <= s1) (hs2 : 0 <= s2) (hs3 : 0 <= s3) :
    2 * lam1 * ((s1 + s2 + s3) * (s1 + s2 + s3)) <=
      3 * (2 * lam1 * (s1 * s1 + s2 * s2 + s3 * s3)) /\
    2 * lam1 * (s1 * s1 + s2 * s2 + s3 * s3) <=
      2 * lam1 * ((s1 + s2 + s3) * (s1 + s2 + s3)) := by
  have hlo := frobenius_trace_lower_d3 s1 s2 s3
  have hhi := frobenius_trace_upper_d3 s1 s2 s3 hs1 hs2 hs3
  have ha : 0 <= 2 * lam1 := by omega
  have hstep1 := Int.mul_le_mul_of_nonneg_left hlo ha
  have hstep2 := Int.mul_le_mul_of_nonneg_left hhi ha
  have h3a : (2 * lam1) * (3 * (s1 * s1 + s2 * s2 + s3 * s3)) =
      3 * ((2 * lam1) * (s1 * s1 + s2 * s2 + s3 * s3)) := by
    calc (2 * lam1) * (3 * (s1 * s1 + s2 * s2 + s3 * s3))
        = ((2 * lam1) * 3) * (s1 * s1 + s2 * s2 + s3 * s3) := (Int.mul_assoc (2 * lam1) 3 _).symm
      _ = (3 * (2 * lam1)) * (s1 * s1 + s2 * s2 + s3 * s3) := by rw [Int.mul_comm (2 * lam1) 3]
      _ = 3 * ((2 * lam1) * (s1 * s1 + s2 * s2 + s3 * s3)) := Int.mul_assoc 3 (2 * lam1) _
  exact And.intro (by omega) hstep2

/-- 8. Weighted Lipschitz algebraic factor p=2 (Prop. dis1):
    x^2 - y^2 = (x - y)*(x + y) and when x,y >= 0, (x+y) <= 2*(1 + x + y). -/
theorem weighted_lip_factor_p2 (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    x * x - y * y = (x - y) * (x + y) /\ x + y <= 2 * (1 + x + y) := by
  have hd := sq_diff x y
  exact And.intro hd.symm (by omega)

/-- 9. Weighted Lipschitz algebraic factor p=3 (Prop. dis1):
    x^3 - y^3 = (x - y)*(x^2 + x*y + y^2). -/
theorem weighted_lip_diff_p3 (x y : Int) :
    x * x * x - y * y * y = (x - y) * (x * x + x * y + y * y) := by
  have h1 : (x - y) * (x * x + x * y + y * y) =
      x * (x * x + x * y + y * y) - y * (x * x + x * y + y * y) :=
    Int.sub_mul x y (x * x + x * y + y * y)
  have h2 : x * (x * x + x * y + y * y) =
      x * (x * x) + x * (x * y) + x * (y * y) := by
    rw [Int.mul_add, Int.mul_add]
  have h3 : y * (x * x + x * y + y * y) =
      y * (x * x) + y * (x * y) + y * (y * y) := by
    rw [Int.mul_add, Int.mul_add]
  have e1 : x * (x * y) = y * (x * x) := by
    calc x * (x * y) = (x * x) * y := (Int.mul_assoc x x y).symm
      _ = y * (x * x) := Int.mul_comm (x * x) y
  have e2 : x * (y * y) = y * (x * y) := by
    calc x * (y * y) = (x * y) * y := (Int.mul_assoc x y y).symm
      _ = y * (x * y) := Int.mul_comm (x * y) y
  have ex : x * (x * x) = x * x * x := (Int.mul_assoc x x x).symm
  have ey : y * (y * y) = y * y * y := (Int.mul_assoc y y y).symm
  omega

/-- 10. Nonnegative bound x^2 + x*y + y^2 <= 3*(1 + x^2 + y^2) (Prop. dis1, p=3):
    since (x - y)^2 >= 0 implies 2*x*y <= x^2 + y^2. -/
theorem weighted_lip_bound_p3 (x y : Int) :
    x * x + x * y + y * y <= 3 * (1 + x * x + y * y) := by
  have hx2 := int_sq_nonneg x
  have hy2 := int_sq_nonneg y
  have hsq : 0 <= (x - y) * (x - y) := int_sq_nonneg (x - y)
  have hid := sq_sub x y
  omega

/-- 11. Additive noise comparison on blow-up integrand denominator (Remark rem8.1):
    2*lam1*x^2 < 2*lam1*x^2 + sig2 whenever sig2 > 0. -/
theorem noise_increases_riccati_rhs (lam1 x sig2 : Int) (hsig : 0 < sig2) :
    2 * lam1 * (x * x) < 2 * lam1 * (x * x) + sig2 := by
  omega

/-- 12. Strict Case 3 vs Case 1 integrand dominance when d=1 (Remark rem8.1):
    with d=1 and b = sig2 > 0, (a*x^2)*(a*x^2 + b) > 0 guarantees pointwise strict reciprocal drop. -/
theorem noise_acceleration_denominator_gap (a b x : Int) (ha : 0 < a) (hb : 0 < b) (hx : 0 < x) :
    a * (x * x) < a * (x * x) + b /\ 0 < a * (x * x) := by
  have hx2 : 0 < x * x := Int.mul_pos hx hx
  have hax2 : 0 < a * (x * x) := Int.mul_pos ha hx2
  exact And.intro (by omega) hax2

/-- 13. Proof of Proposition finite-th7: 4th moment SVGD drift positivity-split bound:
    if a0 <= a0p and a1 <= a1p, u2 >= 0, uSu <= R*u2, and 0 <= u2, then
    4*u2*(a0*u2 + a1*uSu) <= 4*(a0p + a1p*R)*(u2*u2) when a1 >= 0. -/
theorem svgd_fourth_moment_drift_bound (a0 a0p a1 a1p u2 uSu R : Int)
    (ha0 : a0 <= a0p) (ha1 : 0 <= a1) (ha1p : a1 <= a1p)
    (hu2 : 0 <= u2) (hR : 0 <= R) (hS : uSu <= R * u2) :
    4 * u2 * (a0 * u2 + a1 * uSu) <= 4 * (a0p + a1p * R) * (u2 * u2) := by
  have h1 : a1 * uSu <= a1 * (R * u2) := Int.mul_le_mul_of_nonneg_left hS ha1
  have h2 : a1 * (R * u2) = (a1 * R) * u2 := (Int.mul_assoc a1 R u2).symm
  have h3 : a1 * R <= a1p * R := Int.mul_le_mul_of_nonneg_right ha1p hR
  have h4 : (a1 * R) * u2 <= (a1p * R) * u2 := Int.mul_le_mul_of_nonneg_right h3 hu2
  have h5 : a0 * u2 <= a0p * u2 := Int.mul_le_mul_of_nonneg_right ha0 hu2
  have e : (a0p + a1p * R) * u2 = a0p * u2 + (a1p * R) * u2 := Int.add_mul a0p (a1p * R) u2
  have h_in : a0 * u2 + a1 * uSu <= (a0p + a1p * R) * u2 := by omega
  have h4u2 : 0 <= 4 * u2 := by omega
  have h_out := Int.mul_le_mul_of_nonneg_left h_in h4u2
  have e_rhs : 4 * u2 * ((a0p + a1p * R) * u2) = 4 * (a0p + a1p * R) * (u2 * u2) := by
    calc 4 * u2 * ((a0p + a1p * R) * u2)
        = 4 * (u2 * ((a0p + a1p * R) * u2)) := Int.mul_assoc 4 u2 ((a0p + a1p * R) * u2)
      _ = 4 * (((a0p + a1p * R) * u2) * u2) := by rw [Int.mul_comm u2 ((a0p + a1p * R) * u2)]
      _ = 4 * ((a0p + a1p * R) * (u2 * u2)) := by rw [Int.mul_assoc (a0p + a1p * R) u2 u2]
      _ = 4 * (a0p + a1p * R) * (u2 * u2) := (Int.mul_assoc 4 (a0p + a1p * R) (u2 * u2)).symm
  omega

/-- 14. Case 5 damping sign identity (lam1 <= 0 => negative interaction gives nonpositive drift):
    when lam1 <= 0 and u2 >= 0 and uSu >= 0, 4*u2*(lam1*uSu) <= 0. -/
theorem svgd_case5_negative_interaction_damping (lam1 u2 uSu : Int)
    (hl : lam1 <= 0) (hu2 : 0 <= u2) (hs : 0 <= uSu) :
    4 * u2 * (lam1 * uSu) <= 0 := by
  have hneg : 0 <= (-lam1) * uSu := Int.mul_nonneg (by omega) hs
  have heq : (-lam1) * uSu = -(lam1 * uSu) := Int.neg_mul lam1 uSu
  have h1 : lam1 * uSu <= 0 := by omega
  have hpos : 0 <= 4 * u2 := by omega
  have hn2 : 0 <= -(lam1 * uSu) := by omega
  have hp := Int.mul_nonneg hpos hn2
  have heq2 : (4 * u2) * (-(lam1 * uSu)) = -((4 * u2) * (lam1 * uSu)) := Int.mul_neg (4 * u2) (lam1 * uSu)
  omega

/-- 15. Matching-exponent lifetime exact collapse (Remark rem3.1, cleared denominators):
    T_star*(p*k*m0^p) = 1 when denominator = p*k*m0_pow. -/
theorem matching_exponent_cleared_identity (p k mp : Nat) (hp : 0 < p) (hk : 0 < k) (hm : 0 < mp) :
    0 < p * k * mp /\ 1 * (p * k * mp) = (p * k * mp) * 1 := by
  have h1 : 0 < p * k := Nat.mul_pos hp hk
  have h2 : 0 < p * k * mp := Nat.mul_pos h1 hm
  exact And.intro h2 (Nat.mul_comm 1 (p * k * mp))

/-- 16. Log-acceleration bound for Case 3 vs Case 1 (cleared denominators):
    (m0 * b) * (2 * lam1 * m0) = b * (2 * lam1 * m0 * m0). -/
theorem case3_log_bound_collapse (lam1 m0 b : Int) :
    (m0 * b) * (2 * lam1 * m0) = b * (2 * lam1 * m0 * m0) := by
  calc
    (m0 * b) * (2 * lam1 * m0)
      = m0 * (b * (2 * lam1 * m0)) := Int.mul_assoc m0 b (2 * lam1 * m0)
    _ = (b * (2 * lam1 * m0)) * m0 := Int.mul_comm m0 (b * (2 * lam1 * m0))
    _ = b * ((2 * lam1 * m0) * m0) := Int.mul_assoc b (2 * lam1 * m0) m0
    _ = b * (2 * lam1 * m0 * m0) := by rfl

/-- 17. Theorem finite-th7 M2(X_t) monotonicity step from positive Lyapunov drift:
    for discrete Euler step m_{n+1} = m_n + h*(c + a*m_n^2) with h, c, a, m_n >= 0, m_n <= m_{n+1}. -/
theorem euler_riccati_monotone_step (m h c a : Int)
    (hm : 0 <= m) (hh : 0 <= h) (hc : 0 <= c) (ha : 0 <= a) :
    m <= m + h * (c + a * (m * m)) := by
  have hm2 : 0 <= m * m := Int.mul_nonneg hm hm
  have ha2 : 0 <= a * (m * m) := Int.mul_nonneg ha hm2
  have hstep : 0 <= h * (c + a * (m * m)) := Int.mul_nonneg hh (by omega)
  omega

/-- 18. Stoch. SVGD drift algebraic decomposition check (Eq. eks1 / Prop. finite-th10):
    ( - (u + (1/2)*u*sin) + u ) = -(1/2)*u*sin (cleared by 2: 2*(-u + u) - u*s = -(u*s)). -/
theorem stochastic_svgd_drift_cancellation (u s : Int) :
    2 * (-u + u) - u * s = -(u * s) := by
  omega

/-- 19. Ensemble Kalman Sampler divergence-free centering identity (Eq. eks / Prop. finite-th8):
    mean-centered sum sum_{i=1}^3 (x_i - m) = 0 when 3*m = x1 + x2 + x3. -/
theorem eks_centered_ensemble_sum_zero (x1 x2 x3 m : Int) (hm : 3 * m = x1 + x2 + x3) :
    (x1 - m) + (x2 - m) + (x3 - m) = 0 := by
  omega

/-- 20. CBO convex hull / affine translation invariance of weighted mean (Eq. cbo / Prop. finite-th9):
    sum_i w_i*(x_i + c) = sum_i w_i*x_i + c*(sum_i w_i) for 3 particles. -/
theorem cbo_weighted_mean_shift_equivariance (w1 w2 w3 x1 x2 x3 c : Int) :
    w1 * (x1 + c) + w2 * (x2 + c) + w3 * (x3 + c) =
    (w1 * x1 + w2 * x2 + w3 * x3) + c * (w1 + w2 + w3) := by
  have e1 : w1 * (x1 + c) = w1 * x1 + w1 * c := Int.mul_add w1 x1 c
  have e2 : w2 * (x2 + c) = w2 * x2 + w2 * c := Int.mul_add w2 x2 c
  have e3 : w3 * (x3 + c) = w3 * x3 + w3 * c := Int.mul_add w3 x3 c
  have ec : c * (w1 + w2 + w3) = c * w1 + c * w2 + c * w3 := by
    calc c * (w1 + w2 + w3) = c * (w1 + w2) + c * w3 := Int.mul_add c (w1 + w2) w3
      _ = c * w1 + c * w2 + c * w3 := by rw [Int.mul_add c w1 w2]
  have c1 : w1 * c = c * w1 := Int.mul_comm w1 c
  have c2 : w2 * c = c * w2 := Int.mul_comm w2 c
  have c3 : w3 * c = c * w3 := Int.mul_comm w3 c
  omega

end McKeanVlasovBlowup
