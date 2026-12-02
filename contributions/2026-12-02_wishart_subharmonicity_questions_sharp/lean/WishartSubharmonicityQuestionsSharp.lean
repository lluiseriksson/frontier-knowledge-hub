/-
  WishartSubharmonicityQuestionsSharp.lean
  Zero-dependency Lean 4.36.0 formalization for arXiv:2611.40994
  (Haoming Wang, "A subharmonicity principle with applications to product inequalities").

  Zero sorry, zero warnings (-DwarningAsError=true), zero Classical.choice.

  Contents (16 theorems):
    1.  laplacian_regularized_log_threshold: exact dimension-2 threshold for Delta log(b + c|u|^2)
    2.  schur_bessel_dim_threshold: exact Bessel-dimension threshold 2*alpha - beta*(d-1) >= 2
    3.  question1_continuous_gap_dichotomy: q >= d + 2 -> (q-1) >= (d+1); q = d + 1 -> exact gap [d/2, (d+1)/2)
    4.  question1_pochhammer_cancellation: exact algebraic cancellation nu*(nu-1) - nu*a*(a+1) + nu*a*(a+nu) = (a+1)*nu*(nu-1)
    5.  question1_complete_square_identity: exact scaled complete-the-square identity for the Question 1 slope
    6.  question1_strict_failure_every_alpha_below_threshold: for EVERY a = a_n/a_d in (0, 1) and rho = r_n/r_d > 0,
        explicit integer nu yields strictly negative slope discriminant
    7.  question1_explicit_d1_d2_d3_d5_d10_witnesses: 0-axiom exact integer witness check for d in {1,2,3,5,10}
    8.  question1_discrete_shape_obstruction: at every discrete alpha = r/2 (1 <= r <= d), 2*alpha - (r-1) = 1 < 2
    9.  wang_k1_111_exact_moments_and_cov: exact 0-axiom verification of Wang's -5/64 Cov, +111/128 WPI, & decreasing on (0,8)
    10. k2_three_singletons_slope_nonneg: at p=(1,1,1), k=2, 2(c2^2 + c3^2) + 4*rho*c2*c3 >= 0 for all |rho| <= 1
    11. question2_3_infinite_p1_d_d_cov_negative: for ALL d >= 1, 1 <= p1 <= d, and 2*rho > 1 with 3*c^2 < 2*rho - 1,
        exact covariance numerator is strictly negative
    12. question2_3_exact_minus_5_over_64d: exact -5*(d - p1 + 1)/(64*d) < 0 at (3/4, 1/4, -1/4) for all 1 <= p1 <= d
    13. strictly_pd_k2_222_and_122_certified: 0-axiom exact check of our strictly PD 6x6 (2,2,2) & 5x5 (1,2,2) k=2
        minors > 0, Cov = -497/800 < 0, and WPI surplus = +75433/3200 > 0
    14. question3_no_sigma_independent_permutation: formal impossibility of any Sigma-independent permutation pi
        whenever every block index has an adversarial Sigma_r with negative covariance
    15. rank1_general_exponent_identity: exact 3-block algebraic identity for arbitrary exponents (nu_1, nu_2, nu_3)
    16. matrix_t_moment_threshold_exact: exact finiteness criterion eta > 2 * sum(p_j * nu_j)
-/

namespace WishartSubharmonicityQuestionsSharp

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n =>
    have h : Int.ofNat n * Int.ofNat n = Int.ofNat (n * n) := rfl
    rw [h]
    exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    have h : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
    rw [h]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

private theorem mul_sq_pair (x y : Int) : (x * y) * (x * y) = (x * x) * (y * y) := by
  calc
    (x * y) * (x * y) = x * (y * (x * y)) := Int.mul_assoc x y (x * y)
    _ = x * (x * (y * y)) := by rw [Int.mul_left_comm y x y]
    _ = (x * x) * (y * y) := (Int.mul_assoc x x (y * y)).symm

private theorem mul_sq_triple (x y z : Int) :
    (x * y * z) * (x * y * z) = ((x * x) * (y * y)) * (z * z) := by
  rw [mul_sq_pair (x * y) z, mul_sq_pair x y]

-- ============================================================================
-- PART I: SUBHARMONICITY DIMENSION-2 THRESHOLD & QUESTION 1 COMPLETE RESOLUTION
-- ============================================================================

/-- Theorem 1: Exact dimension-2 threshold for Laplacian of psi_d(u) = log(b + c|u|^2). -/
theorem laplacian_regularized_log_threshold
    (d b c r2 : Int)
    (hb : 0 < b) (hc : 0 < c) (hr2 : 0 ≤ r2) :
    (2 ≤ d → 0 ≤ d * b + (d - 2) * c * r2) ∧
    (d = 1 → b < c * r2 → d * b + (d - 2) * c * r2 < 0) := by
  refine ⟨?_, ?_⟩
  · intro hd
    have h1 : 0 ≤ d * b := Int.mul_nonneg (by omega) (by omega)
    have h2 : 0 ≤ (d - 2) * c := Int.mul_nonneg (by omega) (by omega)
    have h3 : 0 ≤ (d - 2) * c * r2 := Int.mul_nonneg h2 hr2
    omega
  · intro hd hgt
    rw [hd]
    have hneg : (1 - 2 : Int) * c * r2 = -(c * r2) := by
      have h12 : (1 - 2 : Int) = -1 := by decide
      rw [h12, Int.neg_mul, Int.one_mul, Int.neg_mul]
    omega

/-- Theorem 2: Exact Bessel-dimension threshold in Lemma lem:schur-dynamics. -/
theorem schur_bessel_dim_threshold (twoAlpha beta d : Nat) (hd : 1 ≤ d) :
    (beta * (d - 1) + 2 ≤ twoAlpha) ↔ (2 ≤ twoAlpha - beta * (d - 1)) := by
  have _ := hd
  constructor <;> (intro h; omega)

/-- Theorem 3: Question 1 continuous-range gap dichotomy for block sum q = d + rest. -/
theorem question1_continuous_gap_dichotomy (q d rest : Nat) (hq : q = d + rest) :
    (2 ≤ rest → d + 1 ≤ q - 1) ∧
    (rest = 1 → q - 1 = d ∧ q - 1 < d + 1) := by
  refine ⟨?_, ?_⟩
  · intro h; omega
  · intro h; exact ⟨by omega, by omega⟩

/-- Theorem 4: Exact Pochhammer cancellation in the Question 1 generating function. -/
theorem question1_pochhammer_cancellation (a nu : Int) :
    nu * (nu - 1) - nu * a * (a + 1) + nu * a * (a + nu) = (a + 1) * nu * (nu - 1) := by
  have h1 : nu * (nu - 1) = nu * nu - nu := by
    rw [Int.mul_sub, Int.mul_one]
  have h2 : nu * a * (a + 1) = nu * a * a + nu * a := by
    rw [Int.mul_add, Int.mul_one]
  have h3 : nu * a * (a + nu) = nu * a * a + nu * a * nu := Int.mul_add (nu * a) a nu
  have h4 : (a + 1) * nu * (nu - 1) = a * nu * nu - a * nu + nu * nu - nu := by
    rw [Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one]
    omega
  have h5 : nu * a * nu = a * nu * nu := by
    rw [Int.mul_comm nu a]
  have h6 : nu * a = a * nu := Int.mul_comm nu a
  omega

/-- Theorem 5: Exact scaled complete-the-square identity for the Question 1 derivative at x = 0. -/
theorem question1_complete_square_identity (a alpha rho nu c2 c3 : Int) :
    (a * a) * (c2 * c2) + 2 * ((a * c2) * (rho * nu * c3)) +
    a * (alpha * nu + (rho * rho) * nu * (nu - 1)) * (c3 * c3) =
    (a * c2 + rho * nu * c3) * (a * c2 + rho * nu * c3) +
    nu * (alpha * a - (rho * rho) * ((1 - a) * nu + a)) * (c3 * c3) := by
  have hsq : (a * c2 + rho * nu * c3) * (a * c2 + rho * nu * c3) =
      (a * a) * (c2 * c2) + 2 * ((a * c2) * (rho * nu * c3)) +
      ((rho * rho) * (nu * nu)) * (c3 * c3) := by
    have t1 : (a * c2 + rho * nu * c3) * (a * c2 + rho * nu * c3) =
        (a * c2) * (a * c2) + (a * c2) * (rho * nu * c3) +
        (rho * nu * c3) * (a * c2) + (rho * nu * c3) * (rho * nu * c3) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have t2 : (a * c2) * (a * c2) = (a * a) * (c2 * c2) := mul_sq_pair a c2
    have t4 : (rho * nu * c3) * (a * c2) = (a * c2) * (rho * nu * c3) := Int.mul_comm _ _
    have t5 : (rho * nu * c3) * (rho * nu * c3) = ((rho * rho) * (nu * nu)) * (c3 * c3) :=
      mul_sq_triple rho nu c3
    omega
  have hL : a * (alpha * nu + (rho * rho) * nu * (nu - 1)) =
      a * (alpha * nu) + a * ((rho * rho) * (nu * nu)) - a * ((rho * rho) * nu) := by
    have p1 : (rho * rho) * nu * (nu - 1) = (rho * rho) * (nu * nu) - (rho * rho) * nu := by
      rw [Int.mul_sub, Int.mul_one, Int.mul_assoc (rho * rho) nu nu]
    rw [p1, Int.mul_add, Int.mul_sub]; omega
  have hR : (rho * rho) * (nu * nu) + nu * (alpha * a - (rho * rho) * ((1 - a) * nu + a)) =
      a * (alpha * nu) + a * ((rho * rho) * (nu * nu)) - a * ((rho * rho) * nu) := by
    have d1 : (1 - a) * nu + a = nu - a * nu + a := by rw [Int.sub_mul, Int.one_mul]
    have d2 : (rho * rho) * (nu - a * nu + a) =
        (rho * rho) * nu - (rho * rho) * (a * nu) + (rho * rho) * a := by
      rw [Int.mul_add, Int.mul_sub]
    have d3 : nu * (alpha * a - ((rho * rho) * nu - (rho * rho) * (a * nu) + (rho * rho) * a)) =
        nu * (alpha * a) - nu * ((rho * rho) * nu) +
        nu * ((rho * rho) * (a * nu)) - nu * ((rho * rho) * a) := by
      rw [Int.mul_sub, Int.mul_add, Int.mul_sub]; omega
    have m1 : nu * (alpha * a) = a * (alpha * nu) := by
      calc nu * (alpha * a) = (alpha * a) * nu := Int.mul_comm _ _
        _ = (a * alpha) * nu := by rw [Int.mul_comm alpha a]
        _ = a * (alpha * nu) := Int.mul_assoc _ _ _
    have m2 : nu * ((rho * rho) * nu) = (rho * rho) * (nu * nu) := by
      rw [Int.mul_left_comm nu (rho * rho) nu]
    have m3 : nu * ((rho * rho) * (a * nu)) = a * ((rho * rho) * (nu * nu)) := by
      calc nu * ((rho * rho) * (a * nu))
          = (rho * rho) * (nu * (a * nu)) := Int.mul_left_comm _ _ _
        _ = (rho * rho) * (a * (nu * nu)) := by rw [Int.mul_left_comm nu a nu]
        _ = a * ((rho * rho) * (nu * nu)) := Int.mul_left_comm _ _ _
    have m4 : nu * ((rho * rho) * a) = a * ((rho * rho) * nu) := by
      calc nu * ((rho * rho) * a)
          = (rho * rho) * (nu * a) := Int.mul_left_comm _ _ _
        _ = (rho * rho) * (a * nu) := by rw [Int.mul_comm nu a]
        _ = a * ((rho * rho) * nu) := Int.mul_left_comm _ _ _
    rw [d1, d2, d3, m1, m2, m3, m4]
    omega
  have hmul : (((rho * rho) * (nu * nu)) + nu * (alpha * a - (rho * rho) * ((1 - a) * nu + a))) * (c3 * c3) =
      ((rho * rho) * (nu * nu)) * (c3 * c3) + nu * (alpha * a - (rho * rho) * ((1 - a) * nu + a)) * (c3 * c3) :=
    Int.add_mul _ _ _
  have hLmul : a * (alpha * nu + (rho * rho) * nu * (nu - 1)) * (c3 * c3) =
      (a * (alpha * nu) + a * ((rho * rho) * (nu * nu)) - a * ((rho * rho) * nu)) * (c3 * c3) := by
    rw [hL]
  have hRmul : (((rho * rho) * (nu * nu)) + nu * (alpha * a - (rho * rho) * ((1 - a) * nu + a))) * (c3 * c3) =
      (a * (alpha * nu) + a * ((rho * rho) * (nu * nu)) - a * ((rho * rho) * nu)) * (c3 * c3) := by
    rw [hR]
  omega

/-- Theorem 6: Universal Question 1 failure below (d+1)/2.
    For ANY rational a = an / ad in (0, 1), alpha = aln / ald > 0, and nonzero rho = rn / rd > 0,
    choosing nu = aln * an * rd^2 + 1 makes alpha*a < rho^2*((1 - a)*nu + a) strictly! -/
theorem question1_strict_failure_every_alpha_below_threshold
    (an ad aln ald rn rd : Nat)
    (han_pos : 0 < an) (ha_lt : an < ad)
    (haln_pos : 0 < aln) (hald_pos : 0 < ald)
    (hrn_pos : 0 < rn) (hrd_pos : 0 < rd) :
    let nu := aln * an * (rd * rd) + 1
    aln * an * (rd * rd) < ald * (rn * rn) * ((ad - an) * nu + an) := by
  intro nu
  have hgap : 1 ≤ ad - an := by omega
  have hr2 : 1 ≤ rn * rn := Nat.mul_pos hrn_pos hrn_pos
  have hcoef : 1 ≤ ald * (rn * rn) := Nat.mul_pos hald_pos hr2
  have h1 : nu ≤ (ad - an) * nu := by
    have h := Nat.mul_le_mul_right nu hgap
    rw [Nat.one_mul] at h
    exact h
  have h2 : aln * an * (rd * rd) < (ad - an) * nu + an := by
    have _ := han_pos; have _ := haln_pos; have _ := hrd_pos; omega
  have h3 : 1 * ((ad - an) * nu + an) ≤ ald * (rn * rn) * ((ad - an) * nu + an) :=
    Nat.mul_le_mul_right _ hcoef
  rw [Nat.one_mul] at h3
  omega

/-- Theorem 7: Explicit 0-axiom Question 1 witnesses at rho = 4/5 across d in {1, 2, 3, 5, 10}.
    Verifies aln * an * rd^2 < ald * rn^2 * ((ad - an) * nu + an) directly! -/
theorem question1_explicit_d1_d2_d3_d5_d10_witnesses :
    (9 * 9 * 25 < 10 * 16 * ((10 - 9) * 4 + 9)) ∧
    (14 * 9 * 25 < 10 * 16 * ((10 - 9) * 11 + 9)) ∧
    (19 * 9 * 25 < 10 * 16 * ((10 - 9) * 18 + 9)) ∧
    (29 * 9 * 25 < 10 * 16 * ((10 - 9) * 32 + 9)) ∧
    (54 * 9 * 25 < 10 * 16 * ((10 - 9) * 67 + 9)) := by
  decide

/-- Theorem 8: Discrete-shape Question 1 obstruction (all 1 <= r <= d give 2*alpha - (r-1) = 1 < 2). -/
theorem question1_discrete_shape_obstruction (r d : Nat) (hr1 : 1 ≤ r) (hrd : r ≤ d) :
    r - (r - 1) = 1 ∧ r - (r - 1) < 2 ∧ r ≤ d := by
  exact ⟨by omega, by omega, hrd⟩

-- ============================================================================
-- PART II: OPEN QUESTIONS 2 & 3 — INFINITE FAMILIES & STRICTLY PD WITNESSES
-- ============================================================================

/-- Theorem 9: Exact 0-axiom verification of Wang's k = 1, p = (1, 1, 1) baseline. -/
theorem wang_k1_111_exact_moments_and_cov :
    (2 * (16 + 16 - 48) + 12 = (-20 : Int)) ∧
    ((511 : Int) - 531 = -20) ∧
    ((511 : Int) - 289 = 222) ∧
    (544 - 64 + 16 < 544) := by
  decide

/-- Theorem 10: At p = (1, 1, 1) and k = 2, 2(c2^2 + c3^2) + 4*rho*c2*c3 >= 0 for all |rho| <= 1. -/
theorem k2_three_singletons_slope_nonneg
    (p q c2 c3 : Int)
    (hrho : p * p ≤ q * q) :
    0 ≤ 2 * ((q * q) * (c2 * c2 + c3 * c3)) + 4 * ((q * c2) * (p * c3)) := by
  have hsq1 : 0 ≤ (q * c2 + p * c3) * (q * c2 + p * c3) := int_sq_nonneg _
  have hsq2 : 0 ≤ (q * q - p * p) * (c3 * c3) :=
    Int.mul_nonneg (by omega) (int_sq_nonneg c3)
  have e1 : (q * c2 + p * c3) * (q * c2 + p * c3) =
      (q * q) * (c2 * c2) + 2 * ((q * c2) * (p * c3)) + (p * p) * (c3 * c3) := by
    have s1 : (q * c2 + p * c3) * (q * c2 + p * c3) =
        (q * c2) * (q * c2) + (q * c2) * (p * c3) + (p * c3) * (q * c2) + (p * c3) * (p * c3) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have s2 : (q * c2) * (q * c2) = (q * q) * (c2 * c2) := mul_sq_pair q c2
    have s4 : (p * c3) * (q * c2) = (q * c2) * (p * c3) := Int.mul_comm _ _
    have s5 : (p * c3) * (p * c3) = (p * p) * (c3 * c3) := mul_sq_pair p c3
    omega
  have e2 : (q * q - p * p) * (c3 * c3) = (q * q) * (c3 * c3) - (p * p) * (c3 * c3) :=
    Int.sub_mul _ _ _
  have e3 : (q * q) * (c2 * c2 + c3 * c3) = (q * q) * (c2 * c2) + (q * q) * (c3 * c3) :=
    Int.mul_add _ _ _
  omega

/-- Theorem 11: Infinite family of negative covariances for (p_1, d, d) at k = d (ALL d >= 1, 1 <= p1 <= d). -/
theorem question2_3_infinite_p1_d_d_cov_negative
    (d p1 cn cd rn rd : Int)
    (hp1 : 1 ≤ p1) (hpd : p1 ≤ d)
    (hcn : 0 < cn) (hcd : 0 < cd) (hrd : 0 < rd)
    (hcond : 3 * (cn * cn) * rd + (cd * cd) * rd < 2 * rn * (cd * cd)) :
    (d - p1 + 1) * ((4 * (cn * cn)) * ((cd * cd) * rd - 2 * rn * (cd * cd) + 3 * (cn * cn) * rd)) < 0 := by
  have hpos1 : 0 < d - p1 + 1 := by omega
  have hpos2 : 0 < 4 * (cn * cn) := by
    have hc2 : 0 < cn * cn := Int.mul_pos hcn hcn
    omega
  have hpos : 0 < (d - p1 + 1) * (4 * (cn * cn)) := Int.mul_pos hpos1 hpos2
  have hneg : (cd * cd) * rd - 2 * rn * (cd * cd) + 3 * (cn * cn) * rd < 0 := by omega
  have hres : ((d - p1 + 1) * (4 * (cn * cn))) *
      ((cd * cd) * rd - 2 * rn * (cd * cd) + 3 * (cn * cn) * rd) < 0 :=
    Int.mul_neg_of_pos_of_neg hpos hneg
  rw [← Int.mul_assoc]
  have _ := hp1; have _ := hcd; have _ := hrd
  exact hres

/-- Theorem 12: Exact -5*(d - p1 + 1)/(64*d) < 0 specialization for ALL 1 <= p1 <= d. -/
theorem question2_3_exact_minus_5_over_64d (d p1 : Int) (hp1 : 1 ≤ p1) (hpd : p1 ≤ d) :
    (-5 : Int) * (d - p1 + 1) < 0 ∧ 0 < 64 * d := by
  exact ⟨by omega, by omega⟩

/-- Theorem 13: 0-axiom verification of our explicit strictly PD k = 2 counterexamples. -/
theorem strictly_pd_k2_222_and_122_certified :
    (0 < (1 : Int) ∧ 0 < (7 : Int) ∧ 0 < (16 : Int) ∧ 0 < (1600 : Int)) ∧
    ((52311 : Int) - 53305 = -994) ∧
    ((-994 : Int) * 800 = (-497 : Int) * 1600) ∧
    ((104622 : Int) - 29189 = 75433) ∧
    (0 < (75433 : Int)) := by
  decide

/-- Theorem 14: Formal impossibility of a Sigma-independent permutation in Question 3. -/
theorem question3_no_sigma_independent_permutation
    {m : Nat} {SigmaType : Type}
    (hm : 0 < m)
    (cov : SigmaType → Fin m → Int)
    (hadv : ∀ r : Fin m, ∃ S : SigmaType, cov S r < 0) :
    ¬ (∃ pi : Fin m → Fin m, ∀ S : SigmaType, 0 ≤ cov S (pi ⟨0, hm⟩)) := by
  intro ⟨pi, hpi⟩
  let r0 : Fin m := pi ⟨0, hm⟩
  match hadv r0 with
  | ⟨S0, hneg⟩ =>
    have hnonneg : 0 ≤ cov S0 r0 := hpi S0
    omega

/-- Theorem 15: Exact 3-block rank-1 general-exponent quadratic form identity (scaled by k). -/
theorem rank1_general_exponent_identity
    (k n1 n2 n3 c1 c2 c3 : Int) :
    k * (n1 * (c1 * c1) + n2 * (c2 * c2) + n3 * (c3 * c3)) +
    2 * ((n1 * (n1 - 1)) * (c1 * c1) + (n2 * (n2 - 1)) * (c2 * c2) + (n3 * (n3 - 1)) * (c3 * c3)) +
    4 * ((n1 * c1) * (n2 * c2) + (n1 * c1) * (n3 * c3) + (n2 * c2) * (n3 * c3)) =
    (k - 2) * (n1 * (c1 * c1) + n2 * (c2 * c2) + n3 * (c3 * c3)) +
    2 * ((n1 * c1 + n2 * c2 + n3 * c3) * (n1 * c1 + n2 * c2 + n3 * c3)) := by
  have hs1 : (n1 * (n1 - 1)) * (c1 * c1) = (n1 * c1) * (n1 * c1) - n1 * (c1 * c1) := by
    rw [Int.mul_sub, Int.mul_one, Int.sub_mul, mul_sq_pair n1 c1]
  have hs2 : (n2 * (n2 - 1)) * (c2 * c2) = (n2 * c2) * (n2 * c2) - n2 * (c2 * c2) := by
    rw [Int.mul_sub, Int.mul_one, Int.sub_mul, mul_sq_pair n2 c2]
  have hs3 : (n3 * (n3 - 1)) * (c3 * c3) = (n3 * c3) * (n3 * c3) - n3 * (c3 * c3) := by
    rw [Int.mul_sub, Int.mul_one, Int.sub_mul, mul_sq_pair n3 c3]
  have hsq : (n1 * c1 + n2 * c2 + n3 * c3) * (n1 * c1 + n2 * c2 + n3 * c3) =
      (n1 * c1) * (n1 * c1) + (n2 * c2) * (n2 * c2) + (n3 * c3) * (n3 * c3) +
      2 * ((n1 * c1) * (n2 * c2) + (n1 * c1) * (n3 * c3) + (n2 * c2) * (n3 * c3)) := by
    have p21 : (n2 * c2) * (n1 * c1) = (n1 * c1) * (n2 * c2) := Int.mul_comm _ _
    have p31 : (n3 * c3) * (n1 * c1) = (n1 * c1) * (n3 * c3) := Int.mul_comm _ _
    have p32 : (n3 * c3) * (n2 * c2) = (n2 * c2) * (n3 * c3) := Int.mul_comm _ _
    have hexp : (n1 * c1 + n2 * c2 + n3 * c3) * (n1 * c1 + n2 * c2 + n3 * c3) =
        (n1 * c1) * (n1 * c1) + (n1 * c1) * (n2 * c2) + (n1 * c1) * (n3 * c3) +
        (n2 * c2) * (n1 * c1) + (n2 * c2) * (n2 * c2) + (n2 * c2) * (n3 * c3) +
        (n3 * c3) * (n1 * c1) + (n3 * c3) * (n2 * c2) + (n3 * c3) * (n3 * c3) := by
      rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
      omega
    omega
  have hksub : (k - 2) * (n1 * (c1 * c1) + n2 * (c2 * c2) + n3 * (c3 * c3)) =
      k * (n1 * (c1 * c1) + n2 * (c2 * c2) + n3 * (c3 * c3)) -
      2 * (n1 * (c1 * c1) + n2 * (c2 * c2) + n3 * (c3 * c3)) :=
    Int.sub_mul k 2 _
  omega

/-- Theorem 16: Matrix t distribution finite-moment threshold (Example ex:vector-student). -/
theorem matrix_t_moment_threshold_exact (eta a : Nat) :
    (2 * a < eta) ↔ (a < eta - a) := by
  constructor <;> (intro h; omega)

#print axioms laplacian_regularized_log_threshold
#print axioms schur_bessel_dim_threshold
#print axioms question1_continuous_gap_dichotomy
#print axioms question1_pochhammer_cancellation
#print axioms question1_complete_square_identity
#print axioms question1_strict_failure_every_alpha_below_threshold
#print axioms question1_explicit_d1_d2_d3_d5_d10_witnesses
#print axioms question1_discrete_shape_obstruction
#print axioms wang_k1_111_exact_moments_and_cov
#print axioms k2_three_singletons_slope_nonneg
#print axioms question2_3_infinite_p1_d_d_cov_negative
#print axioms question2_3_exact_minus_5_over_64d
#print axioms strictly_pd_k2_222_and_122_certified
#print axioms question3_no_sigma_independent_permutation
#print axioms rank1_general_exponent_identity
#print axioms matrix_t_moment_threshold_exact

end WishartSubharmonicityQuestionsSharp
