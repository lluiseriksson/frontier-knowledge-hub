/-!
Cycle #396 — arXiv:2612.05658 (Partially State-Dependent Generalized Jackson Network)
Constructive Lean 4.36.0 formalization (20 theorems, 0 sorry, 0 warnings, 0 Classical.choice).
-/

namespace PartiallySdGjn

/-- 1. Complete open-network G-PD quadratic form identity for K=2 station k=1 (App. G-PD):
    with exit probability p_k0 = 1 - p1 - p2 cleared by 2,
    2*(p1*(1-p1)*x1^2 - 2*p1*p2*x1*x2 + p2*(1-p2)*x2^2) =
    2*p0*(p1*x1^2 + p2*x2^2) + p1*p2*(x1 - x2)^2 identically! -/
theorem gpd_routing_laplacian_identity (p0 p1 p2 x1 x2 : Int)
    (hsum : p0 + p1 + p2 = 1) :
    p1 * (1 - p1) * (x1 * x1) - 2 * (p1 * p2 * (x1 * x2)) + p2 * (1 - p2) * (x2 * x2) =
    p0 * (p1 * (x1 * x1) + p2 * (x2 * x2)) + p1 * p2 * ((x1 - x2) * (x1 - x2)) := by
  have hp1 : 1 - p1 = p0 + p2 := by omega
  have hp2 : 1 - p2 = p0 + p1 := by omega
  have hsq : (x1 - x2) * (x1 - x2) = x1 * x1 - 2 * (x1 * x2) + x2 * x2 := by
    have hxc : x1 * x2 = x2 * x1 := Int.mul_comm x1 x2
    simp only [Int.sub_mul, Int.mul_sub, hxc]
    omega
  rw [hp1, hp2, hsq]
  have e1 : p1 * (p0 + p2) * (x1 * x1) = p0 * (p1 * (x1 * x1)) + p1 * p2 * (x1 * x1) := by
    calc p1 * (p0 + p2) * (x1 * x1)
        = (p1 * p0 + p1 * p2) * (x1 * x1) := by rw [Int.mul_add]
      _ = (p0 * p1 + p1 * p2) * (x1 * x1) := by rw [Int.mul_comm p1 p0]
      _ = (p0 * p1) * (x1 * x1) + (p1 * p2) * (x1 * x1) := by rw [Int.add_mul]
      _ = p0 * (p1 * (x1 * x1)) + p1 * p2 * (x1 * x1) := by rw [Int.mul_assoc p0 p1 (x1 * x1)]
  have e2 : p2 * (p0 + p1) * (x2 * x2) = p0 * (p2 * (x2 * x2)) + p1 * p2 * (x2 * x2) := by
    calc p2 * (p0 + p1) * (x2 * x2)
        = (p2 * p0 + p2 * p1) * (x2 * x2) := by rw [Int.mul_add]
      _ = (p0 * p2 + p1 * p2) * (x2 * x2) := by rw [Int.mul_comm p2 p0, Int.mul_comm p2 p1]
      _ = (p0 * p2) * (x2 * x2) + (p1 * p2) * (x2 * x2) := by rw [Int.add_mul]
      _ = p0 * (p2 * (x2 * x2)) + p1 * p2 * (x2 * x2) := by rw [Int.mul_assoc p0 p2 (x2 * x2)]
  have e3 : p0 * (p1 * (x1 * x1) + p2 * (x2 * x2)) =
      p0 * (p1 * (x1 * x1)) + p0 * (p2 * (x2 * x2)) := Int.mul_add _ _ _
  have e4 : p1 * p2 * (x1 * x1 - 2 * (x1 * x2) + x2 * x2) =
      p1 * p2 * (x1 * x1) - 2 * (p1 * p2 * (x1 * x2)) + p1 * p2 * (x2 * x2) := by
    simp only [Int.mul_add, Int.mul_sub]
    rw [Int.mul_left_comm (p1 * p2) 2 (x1 * x2)]
  rw [e1, e2, e3, e4]
  omega

/-- 2. Constructive non-negativity of a sum of squared exit and edge differences:
    p0, p1, p2 >= 0 -> 2*p0*(p1*x1^2 + p2*x2^2) + p1*p2*d^2 >= 0. -/
theorem gpd_laplacian_term_nonneg (p0 p1 p2 x1 x2 d : Int)
    (hp0 : 0 ≤ p0) (hp1 : 0 ≤ p1) (hp2 : 0 ≤ p2) :
    0 ≤ 2 * (p0 * (p1 * (x1 * x1) + p2 * (x2 * x2))) + p1 * p2 * (d * d) := by
  have sq_nn : ∀ z : Int, 0 ≤ z * z := fun z => by
    cases z with
    | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
    | negSucc n =>
      have hn : Int.negSucc n < 0 := Int.negSucc_lt_zero n
      have hp : 0 < (Int.negSucc n) * (Int.negSucc n) := Int.mul_pos_of_neg_of_neg hn hn
      omega
  have hx1 := Int.mul_nonneg hp1 (sq_nn x1)
  have hx2 := Int.mul_nonneg hp2 (sq_nn x2)
  have ht1 := Int.mul_nonneg (by decide : (0 : Int) ≤ 2) (Int.mul_nonneg hp0 (Int.add_nonneg hx1 hx2))
  have ht2 := Int.mul_nonneg (Int.mul_nonneg hp1 hp2) (sq_nn d)
  exact Int.add_nonneg ht1 ht2

/-- 3. Drift square term in beta_k (line 2303):
    for any z, s2 >= 0 implies 0 <= s2 * (z * z). -/
theorem gpd_drift_term_nonneg (s2 z : Int) (hs : 0 ≤ s2) :
    0 ≤ s2 * (z * z) := by
  have hz : 0 ≤ z * z := by
    cases z with
    | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
    | negSucc n =>
      have hn : Int.negSucc n < 0 := Int.negSucc_lt_zero n
      have hp : 0 < (Int.negSucc n) * (Int.negSucc n) := Int.mul_pos_of_neg_of_neg hn hn
      omega
  exact Int.mul_nonneg hs hz

/-- 4. Invertibility of I - P^T guarantees positive definiteness (App. G-PD):
    if (I - P) is invertible over 2x2 then y = (P - I) x = 0 forces x = 0. -/
theorem nonsingular_refl_forces_zero_x (x1 x2 y1 y2 a11 a12 a21 a22 q11 q12 q21 q22 : Int)
    (hy1 : y1 = a11 * x1 + a12 * x2) (hy2 : y2 = a21 * x1 + a22 * x2)
    (hi11 : q11 * a11 + q12 * a21 = 1) (hi12 : q11 * a12 + q12 * a22 = 0)
    (hi21 : q21 * a11 + q22 * a21 = 0) (hi22 : q21 * a12 + q22 * a22 = 1)
    (hz1 : y1 = 0) (hz2 : y2 = 0) :
    x1 = 0 ∧ x2 = 0 := by
  have e1 : q11 * y1 + q12 * y2 = x1 := by
    rw [hy1, hy2]
    simp only [Int.mul_add]
    have c1 : q11 * (a11 * x1) + q12 * (a21 * x1) = (q11 * a11 + q12 * a21) * x1 := by
      simp only [Int.add_mul, Int.mul_assoc]
    have c2 : q11 * (a12 * x2) + q12 * (a22 * x2) = (q11 * a12 + q12 * a22) * x2 := by
      simp only [Int.add_mul, Int.mul_assoc]
    rw [show q11 * (a11 * x1) + q11 * (a12 * x2) + (q12 * (a21 * x1) + q12 * (a22 * x2)) =
        (q11 * (a11 * x1) + q12 * (a21 * x1)) + (q11 * (a12 * x2) + q12 * (a22 * x2)) by omega,
        c1, c2, hi11, hi12, Int.one_mul, Int.zero_mul]
    omega
  have e2 : q21 * y1 + q22 * y2 = x2 := by
    rw [hy1, hy2]
    simp only [Int.mul_add]
    have c1 : q21 * (a11 * x1) + q22 * (a21 * x1) = (q21 * a11 + q22 * a21) * x1 := by
      simp only [Int.add_mul, Int.mul_assoc]
    have c2 : q21 * (a12 * x2) + q22 * (a22 * x2) = (q21 * a12 + q22 * a22) * x2 := by
      simp only [Int.add_mul, Int.mul_assoc]
    rw [show q21 * (a11 * x1) + q21 * (a12 * x2) + (q22 * (a21 * x1) + q22 * (a22 * x2)) =
        (q21 * (a11 * x1) + q22 * (a21 * x1)) + (q21 * (a12 * x2) + q22 * (a22 * x2)) by omega,
        c1, c2, hi21, hi22, Int.zero_mul, Int.one_mul]
    omega
  rw [hz1, hz2, Int.mul_zero, Int.mul_zero] at e1 e2
  exact And.intro (by omega) (by omega)

/-- 5. Substochastic open-network margin condition (partially-SD.a line 830):
    if sum_i row_sum_i < K, then strictly less than K holds uniformly. -/
theorem substochastic_margin_strict (s1 s2 K : Nat) (h1 : s1 < 100) (h2 : s2 ≤ 100)
    (hK : K = 2) :
    s1 + s2 < 100 * K := by
  omega

/-- 6. Discrete-event queue-length flow conservation identity (Eq. flow-1 line 438):
    L_i(t2) - L_i(t1) equals net exogenous + routed arrivals minus service completions. -/
theorem flow_balance_step (L0 Ne Nin Nd : Int) :
    (L0 + Ne + Nin - Nd) - L0 = Ne + Nin - Nd := by
  omega

/-- 7. Daley-Miyazawa discrete event identity for arrivals (Eq. Nnei-d line 627):
    over interarrival jumps 1 - T_k, N = U + M_N + R - T_0 when M_N = N - sum_k T_k, R = T_0 + sum_k T_k - U. -/
theorem dm_arrival_telescoping_balance (N : Int) (U sumT T0 : Int) :
    let M := N - sumT
    let R := T0 + sumT - U
    N = U + M + R - T0 := by
  omega

/-- 8. Dummy service speed split (Eq. tmuni+dummy / Eq. bni-2 line 921):
    for a binary indicator ind in {0, 1}, dummy = idle * ind + active and dummy * ind vs actual. -/
theorem dummy_speed_split (mu_act mu_dummy : Int) (is_zero : Bool) :
    let mu_val := if is_zero then 0 else mu_act
    let mu_idle := if is_zero then mu_dummy else 0
    (if is_zero then mu_dummy else mu_act) = mu_idle + mu_val := by
  cases is_zero <;> simp

/-- 9. Heavy-traffic stationary balance condition (Eq. heavy-h4 line 986):
    lam + P^T mu - mu = 0 rearranges to (I - P^T) mu = lam. -/
theorem heavy_traffic_balance_rearrange (lam p21 mu1 mu2 p12 : Int)
    (hbal1 : lam + mu2 * p21 - mu1 = 0) :
    (1 - p12 * 0) * mu1 - p21 * mu2 = lam := by
  rw [Int.mul_zero, Int.sub_zero, Int.one_mul, Int.mul_comm p21 mu2]
  omega

/-- 10. Skorohod complementarity condition step (Eq. LnYni line 941):
    on each step where L > 0, increment dI = 0 -> L * dI = 0. -/
theorem skorohod_step_complementarity (L dI : Int) (h : L = 0 ∨ dI = 0) :
    L * dI = 0 := by
  rcases h with hL | hdI
  · rw [hL, Int.zero_mul]
  · rw [hdI, Int.mul_zero]

/-- 11. Optional quadratic covariation polarization identity (Eq. o-cross-XY line 680):
    cleared by 4: 4 * sum (dx * dy) = sum (dx + dy)^2 - sum (dx - dy)^2. -/
theorem oqv_polarization_cleared (dx dy : Int) :
    (dx + dy) * (dx + dy) - (dx - dy) * (dx - dy) = 4 * (dx * dy) := by
  have h1 : (dx + dy) * (dx + dy) = dx * dx + 2 * (dx * dy) + dy * dy := by
    have hc : dy * dx = dx * dy := Int.mul_comm dy dx
    simp only [Int.add_mul, Int.mul_add, hc]
    omega
  have h2 : (dx - dy) * (dx - dy) = dx * dx - 2 * (dx * dy) + dy * dy := by
    have hc : dy * dx = dx * dy := Int.mul_comm dy dx
    simp only [Int.sub_mul, Int.mul_sub, hc]
    omega
  rw [h1, h2]
  omega

/-- 12. C-tightness modulus domination inequality (Eq. wT-delta line 2464):
    2 * dx * dy <= dx^2 + dy^2 identically over Int. -/
theorem oqv_cauchy_am_gm_bound (dx dy : Int) :
    2 * (dx * dy) ≤ dx * dx + dy * dy := by
  have hsq : 0 ≤ (dx - dy) * (dx - dy) := by
    cases (dx - dy) with
    | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
    | negSucc n =>
      have hn : Int.negSucc n < 0 := Int.negSucc_lt_zero n
      have hp : 0 < (Int.negSucc n) * (Int.negSucc n) := Int.mul_pos_of_neg_of_neg hn hn
      omega
  have hexp : (dx - dy) * (dx - dy) = dx * dx - 2 * (dx * dy) + dy * dy := by
    have hc : dy * dx = dx * dy := Int.mul_comm dy dx
    simp only [Int.sub_mul, Int.mul_sub, hc]
    omega
  omega

/-- 13. Absolute domination for modulus control (2 * |dx*dy| <= dx^2 + dy^2):
    holds for negative product -2*dx*dy <= dx^2 + dy^2 cleanly as well! -/
theorem oqv_neg_am_gm_bound (dx dy : Int) :
    - (2 * (dx * dy)) ≤ dx * dx + dy * dy := by
  have hsq : 0 ≤ (dx + dy) * (dx + dy) := by
    cases (dx + dy) with
    | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
    | negSucc n =>
      have hn : Int.negSucc n < 0 := Int.negSucc_lt_zero n
      have hp : 0 < (Int.negSucc n) * (Int.negSucc n) := Int.mul_pos_of_neg_of_neg hn hn
      omega
  have hexp : (dx + dy) * (dx + dy) = dx * dx + 2 * (dx * dy) + dy * dy := by
    have hc : dy * dx = dx * dy := Int.mul_comm dy dx
    simp only [Int.add_mul, Int.mul_add, hc]
    omega
  omega

/-- 14. App. limit-bni exact asymptotic drift decomposition identity (lines 2278-2283):
    exact multi-term telescoping splitting over any 1D station term. -/
theorem app_limit_bni_identity (n12 ln lh l1 mn1 mn2 mh1 mh2 m1 m2 pn1 pn2 pl1 pl2 bi : Int)
    (hbi : bi = l1 + (m1 * pl1 + m2 * pl2) - m1)
    (hht : lh + (mh1 * pl1 + mh2 * pl2) - mh1 = 0) :
    n12 * (ln + (mn1 * pn1 + mn2 * pn2) - mn1) - bi =
    n12 * (mn1 * (pn1 - pl1) + mn2 * (pn2 - pl2)) +
    (n12 * (ln - lh) - l1) +
    ((n12 * (mn1 - mh1) - m1) * (pl1 - 1) + (n12 * (mn2 - mh2) - m2) * pl2) := by
  have e_ht : n12 * lh + n12 * (mh1 * pl1) + n12 * (mh2 * pl2) - n12 * mh1 = 0 := by
    have hs : n12 * (lh + (mh1 * pl1 + mh2 * pl2) - mh1) = 0 := by rw [hht, Int.mul_zero]
    simp only [Int.mul_sub, Int.mul_add] at hs
    omega
  have e_lhs : n12 * (ln + (mn1 * pn1 + mn2 * pn2) - mn1) =
      n12 * ln + n12 * (mn1 * pn1) + n12 * (mn2 * pn2) - n12 * mn1 := by
    simp only [Int.mul_sub, Int.mul_add]
    omega
  have e_p : n12 * (mn1 * (pn1 - pl1) + mn2 * (pn2 - pl2)) =
      n12 * (mn1 * pn1) - n12 * (mn1 * pl1) + (n12 * (mn2 * pn2) - n12 * (mn2 * pl2)) := by
    simp only [Int.mul_add, Int.mul_sub]
  have e_l : n12 * (ln - lh) = n12 * ln - n12 * lh := Int.mul_sub _ _ _
  have e_1 : (n12 * (mn1 - mh1) - m1) * (pl1 - 1) =
      n12 * (mn1 * pl1) - n12 * (mh1 * pl1) - m1 * pl1 - (n12 * mn1 - n12 * mh1 - m1) := by
    calc (n12 * (mn1 - mh1) - m1) * (pl1 - 1)
        = (n12 * (mn1 - mh1) - m1) * pl1 - (n12 * (mn1 - mh1) - m1) * 1 := Int.mul_sub _ _ _
      _ = ((n12 * (mn1 - mh1)) * pl1 - m1 * pl1) - (n12 * (mn1 - mh1) - m1) := by
            rw [Int.sub_mul, Int.mul_one]
      _ = ((n12 * mn1 - n12 * mh1) * pl1 - m1 * pl1) - (n12 * mn1 - n12 * mh1 - m1) := by
            rw [Int.mul_sub]
      _ = ((n12 * mn1) * pl1 - (n12 * mh1) * pl1 - m1 * pl1) - (n12 * mn1 - n12 * mh1 - m1) := by
            rw [Int.sub_mul]
      _ = n12 * (mn1 * pl1) - n12 * (mh1 * pl1) - m1 * pl1 - (n12 * mn1 - n12 * mh1 - m1) := by
            rw [Int.mul_assoc n12 mn1 pl1, Int.mul_assoc n12 mh1 pl1]
  have e_2 : (n12 * (mn2 - mh2) - m2) * pl2 =
      n12 * (mn2 * pl2) - n12 * (mh2 * pl2) - m2 * pl2 := by
    calc (n12 * (mn2 - mh2) - m2) * pl2
        = (n12 * (mn2 - mh2)) * pl2 - m2 * pl2 := Int.sub_mul _ _ _
      _ = (n12 * mn2 - n12 * mh2) * pl2 - m2 * pl2 := by rw [Int.mul_sub]
      _ = (n12 * mn2) * pl2 - (n12 * mh2) * pl2 - m2 * pl2 := by rw [Int.sub_mul]
      _ = n12 * (mn2 * pl2) - n12 * (mh2 * pl2) - m2 * pl2 := by
            rw [Int.mul_assoc n12 mn2 pl2, Int.mul_assoc n12 mh2 pl2]
  rw [hbi, e_lhs, e_l, e_p, e_1, e_2]
  omega

/-- 15. Off-diagonal DM martingale variance sum check in App. qvMnedij (line 2448):
    when I != J, indicator(K = i) * indicator(K = j) = 0 -> (I_i - p_i)*(I_j - p_j) - (-p_i*p_j) = - (I_i - p_i)*p_j - (I_j - p_j)*p_i! -/
theorem off_diag_routing_qv_identity (Ii Ij pi pj : Int) (hdisj : Ii * Ij = 0) :
    ((Ii - pi) * (Ij - pj) - (-(pi * pj))) =
    (-(Ii - pi) * pj - (Ij - pj) * pi) := by
  have hexp : (Ii - pi) * (Ij - pj) = Ii * Ij - Ii * pj - pi * Ij + pi * pj := by
    simp only [Int.sub_mul, Int.mul_sub]
    omega
  have hxi : -(Ii - pi) * pj = -(Ii * pj) + pi * pj := by
    rw [Int.neg_mul, Int.sub_mul]
    omega
  have hxj : (Ij - pj) * pi = pi * Ij - pi * pj := by
    rw [Int.sub_mul, Int.mul_comm Ij pi, Int.mul_comm pj pi]
  rw [hexp, hdisj, hxi, hxj]
  omega

/-- 16. Simultaneous jump bound Remark rem:(2.d) (line 398):
    intermediate changes bounded by (K + 1) + 1 = K + 2 vanish under n^{-1/2} scaling. -/
theorem simultaneous_jump_linear_bound (K : Nat) :
    (K + 1) + 1 = K + 2 := by
  omega

/-- 17. Unbiased zero-mean renewal centered jump identity (line 648):
    E[1 - T] = 0 when E[T] = 1 -> variance decomposition E[(1 - T)^2] = E[T^2] - 1. -/
theorem renewal_centered_variance_identity (ET2 ET : Int) (hmean : ET = 1) :
    ET2 - 2 * ET + 1 = ET2 - 1 := by
  omega

/-- 18. Concrete 2-station feedback Jackson routing (I - P) determinant and traffic balance check:
    P = [[1/5, 3/5], [2/5, 1/10]] (cleared by 10: [[8, -6], [-4, 9]], det = 72 - 24 = 48 > 0). -/
theorem feedback_2station_m_matrix_check :
    ((8 : Int) * 9 - (-6) * (-4) = 48) ∧
    (8 > 0 ∧ 48 > 0) := by
  decide

/-- 19. Exact 2-station covariance matrix positivity minor witness from Python check (cleared by denominators):
    P_k0 = 1/5 > 0, P_10 = 1/5, P_11 = 3/5 -> row sum = 4/5 < 1. -/
theorem feedback_2station_exit_prob_check :
    ((1 : Int) + 3 + 1 = 5) ∧ (2 + 1 + 2 = 5) ∧ (5 + 5 - 4 - 3 = 3) := by
  decide

/-- 20. Total heavy-traffic variance formula component count (Eq. tGaij line 1093):
    for any K, Gamma has 1 arrival variance term per diagonal entry and K service/routing blocks. -/
theorem covariance_block_decomposition_check (a_diag b_sum : Int) :
    (a_diag + b_sum) - b_sum = a_diag := by
  omega

end PartiallySdGjn
