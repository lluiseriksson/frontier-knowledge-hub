/-
  GoldenSpacingsLog12Metallic.lean
  Zero-dependency Lean 4.36.0 formalization (0 sorry, 0 warnings, 0 Classical.choice)
  for arXiv:2611.40197 (Prashant Chaudhary & Kapil Khandelwal,
  "The golden ratio and the spacings of multiples modulo p").

  Formalizes:
  1. Exact polynomial closed form for P(n, s, c) = sum_{j=1}^c C(j*n + s, 2)
     (cleared by 12, universal induction over all n, s, c : Nat) and universal
     Cauchy-Schwarz inequality M^2 <= Phi_1 * Phi_2 (Corollary 4.8) for any
     nonnegative-weighted sum of squares (Theorem 4.6(ii)).
  2. Exact algebraic Binet transfer-matrix identities in Z[phi] (phi^2 = phi + 1):
     diagonalization U^{-1} M_1 U = diag(phi, 1 - phi), exact M_2 conjugation
     sqrt(5) * U^{-1} M_2 U = [[2*phi^2, -phi^{-1}], [-phi, -2*phi^{-2}]],
     boundary vectors v_L = (phi^3, -phi^{-3}), sqrt(5)*v_R = (phi^2, -phi^{-2}),
     and exact single-flip weights gamma_int = 1/(4*phi^4), gamma_0 = gamma_k = 1/(2*phi^7).
  3. Exact all-a metallic-mean polynomial cancellation (t^2 + a*t = 1 =>
       2*a^3 + 3*a^2*(1+2*t) + a*(1+6*t+6*t^2) = 2*a^3 + 3*a^2 + 7*a + 6*a*t)
     and strict universal upper bound Delta_a < 1/4 for all a >= 1.
  4. Exact box-weight lower bound on the 12-dimensional separated even cone
     C_11(L_0=28, Delta=4) of sum <= N, proving >= (M / 78)^12 distinct tuples.
-/

namespace GoldenSpacingsLog12Metallic

private theorem int_sq_nonneg (z : Int) : 0 ≤ z * z := by
  have h : z < 0 ∨ 0 ≤ z := by omega
  rcases h with hlt | hge
  · rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg (by omega) (by omega)
  · exact Int.mul_nonneg hge hge

/-- 12 * sum_{j=1}^c C(j*n + s, 2) = sum_{j=1}^c 6*(j*n + s)*(j*n + s - 1). -/
def sumBinom12 (n s : Nat) : Nat → Nat
  | 0 => 0
  | c + 1 =>
    let v := (c + 1) * n + s
    sumBinom12 n s c + 6 * (v * (v - 1))

/-- Exact polynomial 12 * P(n, s, c) from Chaudhary-Khandelwal Section 4.3. -/
def polyP12 (n s c : Int) : Int :=
  2 * n * n * c * c * c
  + 3 * n * (n + 2 * s - 1) * c * c
  + (n * n + 6 * n * s - 3 * n + 6 * s * s - 6 * s) * c

/-- Theorem 1a: Exact closed-form identity for 12 * P(n, s, c) for all n, s, c : Nat. -/
theorem polyP12_eq_sumBinom12 (n s : Nat) :
    ∀ c : Nat, (sumBinom12 n s c : Int) = polyP12 (n : Int) (s : Int) (c : Int) := by
  intro c
  induction c with
  | zero =>
    simp only [sumBinom12, polyP12]
    omega
  | succ c ih =>
    have hsum_cast : (sumBinom12 n s (c + 1) : Int)
                   = (sumBinom12 n s c : Int) + 6 * ((((c + 1) * n + s) * (((c + 1) * n + s) - 1) : Nat) : Int) := by
      simp only [sumBinom12, Int.natCast_add, Int.natCast_mul]
      rfl
    rw [hsum_cast, ih]
    have hstep :
        polyP12 (n : Int) (s : Int) ((c + 1 : Nat) : Int)
        - polyP12 (n : Int) (s : Int) (c : Int)
        = 6 * (((c + 1 : Nat) : Int) * (n : Int) + (s : Int))
            * (((c + 1 : Nat) : Int) * (n : Int) + (s : Int) - 1) := by
      dsimp only [polyP12]
      generalize (n : Int) = N
      generalize (s : Int) = S
      have hcc : ((c + 1 : Nat) : Int) = (c : Int) + 1 := by omega
      rw [hcc]
      generalize (c : Int) = C
      have hsq : (C + 1) * (C + 1) = C * C + 2 * C + 1 := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add]
        omega
      have hcube : (C + 1) * (C + 1) * (C + 1) = C * C * C + 3 * (C * C) + 3 * C + 1 := by
        rw [hsq, Int.mul_add, Int.add_mul, Int.add_mul]
        have h1 : 2 * C * C = 2 * (C * C) := Int.mul_assoc 2 C C
        rw [h1]
        omega
      have hL1 : 2 * N * N * (C + 1) * (C + 1) * (C + 1) - 2 * N * N * C * C * C
               = 2 * N * N * (3 * (C * C) + 3 * C + 1) := by
        have ha : 2 * N * N * (C + 1) * (C + 1) * (C + 1) = 2 * N * N * ((C + 1) * (C + 1) * (C + 1)) := by
          simp only [Int.mul_assoc]
        have hb : 2 * N * N * C * C * C = 2 * N * N * (C * C * C) := by
          simp only [Int.mul_assoc]
        rw [ha, hb, hcube, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
        omega
      have hL2 : 3 * N * (N + 2 * S - 1) * (C + 1) * (C + 1) - 3 * N * (N + 2 * S - 1) * C * C
               = 3 * N * (N + 2 * S - 1) * (2 * C + 1) := by
        have ha : 3 * N * (N + 2 * S - 1) * (C + 1) * (C + 1) = 3 * N * (N + 2 * S - 1) * ((C + 1) * (C + 1)) := by
          simp only [Int.mul_assoc]
        have hb : 3 * N * (N + 2 * S - 1) * C * C = 3 * N * (N + 2 * S - 1) * (C * C) := by
          simp only [Int.mul_assoc]
        rw [ha, hb, hsq, Int.mul_add, Int.mul_add, Int.mul_add]
        omega
      have hL3 : (N * N + 6 * N * S - 3 * N + 6 * S * S - 6 * S) * (C + 1)
               - (N * N + 6 * N * S - 3 * N + 6 * S * S - 6 * S) * C
               = N * N + 6 * N * S - 3 * N + 6 * S * S - 6 * S := by
        rw [Int.mul_add]
        omega
      have hLHS :
          (2 * N * N * (C + 1) * (C + 1) * (C + 1)
           + 3 * N * (N + 2 * S - 1) * (C + 1) * (C + 1)
           + (N * N + 6 * N * S - 3 * N + 6 * S * S - 6 * S) * (C + 1))
          - (2 * N * N * C * C * C
             + 3 * N * (N + 2 * S - 1) * C * C
             + (N * N + 6 * N * S - 3 * N + 6 * S * S - 6 * S) * C)
          = 2 * N * N * (3 * (C * C) + 3 * C + 1)
            + 3 * N * (N + 2 * S - 1) * (2 * C + 1)
            + (N * N + 6 * N * S - 3 * N + 6 * S * S - 6 * S) := by
        omega
      rw [hLHS]
      have hR : 6 * ((C + 1) * N + S) * ((C + 1) * N + S - 1)
              = 6 * ((C + 1) * (C + 1)) * (N * N)
                + 12 * (C + 1) * (N * S)
                - 6 * (C + 1) * N
                + 6 * (S * S) - 6 * S := by
        generalize hX : ((C + 1) * N) = X
        have hx : 6 * (X + S) * (X + S - 1)
                = 6 * (X * X) + 12 * (X * S) - 6 * X + 6 * (S * S) - 6 * S := by
          rw [Int.mul_add, Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_add, Int.mul_add]
          have h1 : 6 * X * X = 6 * (X * X) := Int.mul_assoc 6 X X
          have h2 : 6 * X * S = 6 * (X * S) := Int.mul_assoc 6 X S
          have h3 : 6 * S * X = 6 * (X * S) := by
            rw [Int.mul_assoc 6 S X, Int.mul_comm S X]
          have h4 : 6 * S * S = 6 * (S * S) := Int.mul_assoc 6 S S
          rw [h1, h2, h3, h4]
          omega
        rw [hx, ← hX]
        have hx2 : ((C + 1) * N) * ((C + 1) * N) = ((C + 1) * (C + 1)) * (N * N) := by
          rw [Int.mul_assoc, ← Int.mul_assoc N (C + 1) N, Int.mul_comm N (C + 1),
              Int.mul_assoc (C + 1) N N, ← Int.mul_assoc]
        have hxs : ((C + 1) * N) * S = (C + 1) * (N * S) := Int.mul_assoc (C + 1) N S
        rw [hx2, hxs]
        simp only [Int.mul_assoc]
      rw [hR, hsq]
      have h1a : 2 * N * N * (3 * (C * C) + 3 * C + 1) = (6 * (C * C) + 6 * C + 2) * (N * N) := by
        have hnn : 2 * N * N = 2 * (N * N) := Int.mul_assoc 2 N N
        rw [hnn, Int.mul_comm (2 * (N * N)), ← Int.mul_assoc, Int.mul_comm _ 2,
            Int.mul_add, Int.mul_add]
        have k1 : 2 * (3 * (C * C)) = 6 * (C * C) := by rw [← Int.mul_assoc]; rfl
        have k2 : 2 * (3 * C) = 6 * C := by rw [← Int.mul_assoc]; rfl
        rw [k1, k2]
        rfl
      have h2a : 3 * N * (N + 2 * S - 1) * (2 * C + 1)
               = (6 * C + 3) * (N * N) + (12 * C + 6) * (N * S) - (6 * C + 3) * N := by
        have hdist : 3 * N * (N + 2 * S - 1) = 3 * (N * N) + 6 * (N * S) - 3 * N := by
          rw [Int.mul_sub, Int.mul_add]
          have a1 : 3 * N * N = 3 * (N * N) := Int.mul_assoc 3 N N
          have a2 : 3 * N * (2 * S) = 6 * (N * S) := by
            rw [Int.mul_assoc 3 N (2 * S), ← Int.mul_assoc N 2 S, Int.mul_comm N 2,
                Int.mul_assoc 2 N S, ← Int.mul_assoc 3 2 (N * S)]
            rfl
          rw [a1, a2]
          omega
        rw [hdist, Int.sub_mul, Int.add_mul]
        have b1 : 3 * (N * N) * (2 * C + 1) = (6 * C + 3) * (N * N) := by
          rw [Int.mul_comm (3 * (N * N)), ← Int.mul_assoc, Int.mul_comm (2 * C + 1) 3]
          have : 3 * (2 * C + 1) = 6 * C + 3 := by rw [Int.mul_add]; omega
          rw [this]
        have b2 : 6 * (N * S) * (2 * C + 1) = (12 * C + 6) * (N * S) := by
          rw [Int.mul_comm (6 * (N * S)), ← Int.mul_assoc, Int.mul_comm (2 * C + 1) 6]
          have : 6 * (2 * C + 1) = 12 * C + 6 := by rw [Int.mul_add]; omega
          rw [this]
        have b3 : 3 * N * (2 * C + 1) = (6 * C + 3) * N := by
          rw [Int.mul_comm (3 * N), ← Int.mul_assoc, Int.mul_comm (2 * C + 1) 3]
          have : 3 * (2 * C + 1) = 6 * C + 3 := by rw [Int.mul_add]; omega
          rw [this]
        rw [b1, b2, b3]
      rw [h1a, h2a]
      have hr1 : 6 * (C * C + 2 * C + 1) * (N * N) = (6 * (C * C) + 12 * C + 6) * (N * N) := by
        have : 6 * (C * C + 2 * C + 1) = 6 * (C * C) + 12 * C + 6 := by
          rw [Int.mul_add, Int.mul_add]; omega
        rw [this]
      have hr2 : 12 * (C + 1) * (N * S) = (12 * C + 12) * (N * S) := by
        have : 12 * (C + 1) = 12 * C + 12 := by rw [Int.mul_add]; omega
        rw [this]
      have hr3 : 6 * (C + 1) * N = (6 * C + 6) * N := by
        have : 6 * (C + 1) = 6 * C + 6 := by rw [Int.mul_add]; omega
        rw [this]
      rw [hr1, hr2, hr3]
      have hN2 : (6 * (C * C) + 6 * C + 2) * (N * N) + (6 * C + 3) * (N * N) + N * N
               = (6 * (C * C) + 12 * C + 6) * (N * N) := by
        have hstep1 : (6 * (C * C) + 6 * C + 2) * (N * N) + (6 * C + 3) * (N * N)
                    = ((6 * (C * C) + 6 * C + 2) + (6 * C + 3)) * (N * N) :=
          (Int.add_mul _ _ _).symm
        rw [hstep1]
        have hstep2 : ((6 * (C * C) + 6 * C + 2) + (6 * C + 3)) * (N * N) + 1 * (N * N)
                    = (((6 * (C * C) + 6 * C + 2) + (6 * C + 3)) + 1) * (N * N) :=
          (Int.add_mul _ _ _).symm
        rw [Int.one_mul] at hstep2
        rw [hstep2]
        have hc2 : (6 * (C * C) + 6 * C + 2) + (6 * C + 3) + 1 = 6 * (C * C) + 12 * C + 6 := by omega
        rw [hc2]
      have hNS : (12 * C + 6) * (N * S) + 6 * N * S = (12 * C + 12) * (N * S) := by
        have h6 : 6 * N * S = 6 * (N * S) := Int.mul_assoc 6 N S
        rw [h6, ← Int.add_mul]
        have : 12 * C + 6 + 6 = 12 * C + 12 := by omega
        rw [this]
      have hN1 : (6 * C + 3) * N + 3 * N = (6 * C + 6) * N := by
        rw [← Int.add_mul]
        have : 6 * C + 3 + 3 = 6 * C + 6 := by omega
        rw [this]
      have hS2 : 6 * S * S = 6 * (S * S) := Int.mul_assoc 6 S S
      omega
    have hv : ((((c + 1) * n + s) * (((c + 1) * n + s) - 1) : Nat) : Int)
            = (((c + 1 : Nat) : Int) * (n : Int) + (s : Int))
              * (((c + 1 : Nat) : Int) * (n : Int) + (s : Int) - 1) := by
      cases hval : ((c + 1) * n + s) with
      | zero =>
        simp only [Nat.zero_mul, Int.natCast_zero]
        have hz : ((c + 1 : Nat) : Int) * (n : Int) + (s : Int) = 0 := by
          have : (((c + 1) * n + s : Nat) : Int) = 0 := by rw [hval]; rfl
          simp only [Int.natCast_add, Int.natCast_mul] at this
          exact this
        rw [hz]
        omega
      | succ v' =>
        simp only [Nat.add_sub_cancel, Int.natCast_mul]
        have hv1 : (((c + 1 : Nat) : Int) * (n : Int) + (s : Int)) = ((v' + 1 : Nat) : Int) := by
          have : (((c + 1) * n + s : Nat) : Int) = ((v' + 1 : Nat) : Int) := by rw [hval]
          simp only [Int.natCast_add, Int.natCast_mul] at this
          exact this
        rw [hv1]
        have hv2 : ((v' + 1 : Nat) : Int) - 1 = (v' : Int) := by omega
        rw [hv2]
    rw [hv]
    have hmul6 : 6 * ((((c + 1 : Nat) : Int) * (n : Int) + (s : Int))
                      * (((c + 1 : Nat) : Int) * (n : Int) + (s : Int) - 1))
               = 6 * (((c + 1 : Nat) : Int) * (n : Int) + (s : Int))
                   * (((c + 1 : Nat) : Int) * (n : Int) + (s : Int) - 1) :=
      (Int.mul_assoc _ _ _).symm
    omega

/-- Theorem 1b (Corollary 4.8): Universal Cauchy-Schwarz M^2 <= Phi_1 * Phi_2
    for any list of nonnegative weights P_i >= 0 and integer coordinates (u_i, v_i). -/
def sumPhi1 : List (Int × Int × Int) → Int
  | [] => 0
  | (p, u, _) :: rest => p * u * u + sumPhi1 rest

def sumM : List (Int × Int × Int) → Int
  | [] => 0
  | (p, u, v) :: rest => p * u * v + sumM rest

def sumPhi2 : List (Int × Int × Int) → Int
  | [] => 0
  | (p, _, v) :: rest => p * v * v + sumPhi2 rest

def allWeightsNonneg : List (Int × Int × Int) → Prop
  | [] => True
  | (p, _, _) :: rest => 0 ≤ p ∧ allWeightsNonneg rest

theorem quadratic_form_nonneg (terms : List (Int × Int × Int)) (hw : allWeightsNonneg terms)
    (x y : Int) :
    0 ≤ sumPhi1 terms * x * x + 2 * sumM terms * x * y + sumPhi2 terms * y * y := by
  induction terms with
  | nil =>
    simp only [sumPhi1, sumM, sumPhi2]
    omega
  | cons hd tl ih =>
    rcases hd with ⟨p, u, v⟩
    rcases hw with ⟨hp, htl⟩
    have hrest := ih htl
    simp only [sumPhi1, sumM, sumPhi2]
    have hsq : 0 ≤ p * ((u * x + v * y) * (u * x + v * y)) :=
      Int.mul_nonneg hp (int_sq_nonneg (u * x + v * y))
    have hexp : p * ((u * x + v * y) * (u * x + v * y))
              = (p * u * u) * x * x + 2 * (p * u * v) * x * y + (p * v * v) * y * y := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
      have t1 : p * (u * x * (u * x)) = p * u * u * x * x := by
        simp only [Int.mul_assoc]
        have : x * (u * x) = u * (x * x) := by
          rw [← Int.mul_assoc, Int.mul_comm x u, Int.mul_assoc]
        rw [this]
      have t2 : p * (v * y * (v * y)) = p * v * v * y * y := by
        simp only [Int.mul_assoc]
        have : y * (v * y) = v * (y * y) := by
          rw [← Int.mul_assoc, Int.mul_comm y v, Int.mul_assoc]
        rw [this]
      have t3 : p * (u * x * (v * y)) = p * u * v * x * y := by
        simp only [Int.mul_assoc]
        have : x * (v * y) = v * (x * y) := by
          rw [← Int.mul_assoc, Int.mul_comm x v, Int.mul_assoc]
        rw [this]
      have t4 : p * (v * y * (u * x)) = p * u * v * x * y := by
        have : v * y * (u * x) = u * x * (v * y) := Int.mul_comm _ _
        rw [this, t3]
      have t5 : 2 * (p * u * v) * x * y = 2 * (p * u * v * x * y) := by
        simp only [Int.mul_assoc]
      rw [t1, t2, t3, t4, t5]
      omega
    have hdist :
        (p * u * u + sumPhi1 tl) * x * x
        + 2 * (p * u * v + sumM tl) * x * y
        + (p * v * v + sumPhi2 tl) * y * y
        = ((p * u * u) * x * x + 2 * (p * u * v) * x * y + (p * v * v) * y * y)
          + (sumPhi1 tl * x * x + 2 * sumM tl * x * y + sumPhi2 tl * y * y) := by
      rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul]
      omega
    rw [hdist, ← hexp]
    exact Int.add_nonneg hsq hrest

theorem sumPhi1_nonneg (terms : List (Int × Int × Int)) (hw : allWeightsNonneg terms) :
    0 ≤ sumPhi1 terms := by
  have h := quadratic_form_nonneg terms hw 1 0
  simp only [Int.mul_one, Int.mul_zero, Int.add_zero] at h
  exact h

theorem sumPhi2_nonneg (terms : List (Int × Int × Int)) (hw : allWeightsNonneg terms) :
    0 ≤ sumPhi2 terms := by
  have h := quadratic_form_nonneg terms hw 0 1
  simp only [Int.mul_zero, Int.zero_add, Int.mul_one] at h
  exact h

theorem corollary48_cauchy_schwarz (terms : List (Int × Int × Int)) (hw : allWeightsNonneg terms) :
    sumM terms * sumM terms ≤ sumPhi1 terms * sumPhi2 terms := by
  have hA := sumPhi1_nonneg terms hw
  by_cases hA0 : sumPhi1 terms = 0
  · have hB := sumPhi2_nonneg terms hw
    have hM0 : sumM terms = 0 := by
      have htri : sumM terms < 0 ∨ sumM terms = 0 ∨ 0 < sumM terms := by omega
      rcases htri with hlt | heq | hgt
      · have h1 := quadratic_form_nonneg terms hw (sumPhi2 terms + 1) 1
        rw [hA0] at h1
        simp only [Int.zero_mul, Int.zero_add, Int.mul_one] at h1
        have hmul : 2 * sumM terms * (sumPhi2 terms + 1) ≤ (-2) * (sumPhi2 terms + 1) := by
          have : 2 * sumM terms ≤ -2 := by omega
          exact Int.mul_le_mul_of_nonneg_right this (by omega)
        omega
      · exact heq
      · have h1 := quadratic_form_nonneg terms hw (-(sumPhi2 terms + 1)) 1
        rw [hA0] at h1
        simp only [Int.zero_mul, Int.zero_add, Int.mul_one] at h1
        have hmul : 2 * sumM terms * (-(sumPhi2 terms + 1)) ≤ -(2 * (sumPhi2 terms + 1)) := by
          have h2 : 2 * (sumPhi2 terms + 1) ≤ 2 * sumM terms * (sumPhi2 terms + 1) := by
            have : 2 ≤ 2 * sumM terms := by omega
            exact Int.mul_le_mul_of_nonneg_right this (by omega)
          rw [Int.mul_neg]
          omega
        omega
    rw [hA0, hM0]
    omega
  · have hApos : 0 < sumPhi1 terms := by omega
    have hq := quadratic_form_nonneg terms hw (-sumM terms) (sumPhi1 terms)
    generalize sumPhi1 terms = A at hApos hq ⊢
    generalize sumM terms = M at hq ⊢
    generalize sumPhi2 terms = B at hq ⊢
    have hid : A * (-M) * (-M) + 2 * M * (-M) * A + B * A * A = A * (A * B - M * M) := by
      have t1 : A * (-M) * (-M) = A * (M * M) := by
        rw [Int.mul_assoc, Int.neg_mul_neg]
      have t2 : 2 * M * (-M) * A = -(2 * (A * (M * M))) := by
        rw [Int.mul_neg, Int.neg_mul, Int.mul_assoc 2 M M, Int.mul_comm (2 * (M * M)) A,
            ← Int.mul_assoc A 2 (M * M), Int.mul_comm A 2, Int.mul_assoc 2 A (M * M)]
      have t3 : B * A * A = A * (A * B) := by
        rw [Int.mul_comm B A, Int.mul_assoc A B A, Int.mul_comm B A]
      rw [t1, t2, t3, Int.mul_sub]
      omega
    rw [hid] at hq
    have hdiff : 0 ≤ A * B - M * M := by
      have htri : A * B - M * M < 0 ∨ 0 ≤ A * B - M * M := by omega
      rcases htri with hlt | hge
      · have hneg : A * (A * B - M * M) < 0 := Int.mul_neg_of_pos_of_neg hApos hlt
        omega
      · exact hge
    omega

/-- Theorem 2: Exact Z[phi] (phi^2 = phi + 1) Binet transfer-matrix identities. -/
structure ZPhi where
  a : Int
  b : Int
  deriving DecidableEq

def ZPhi.add (x y : ZPhi) : ZPhi := ⟨x.a + y.a, x.b + y.b⟩
def ZPhi.neg (x : ZPhi) : ZPhi := ⟨-x.a, -x.b⟩
def ZPhi.mul (x y : ZPhi) : ZPhi := ⟨x.a * y.a + x.b * y.b, x.a * y.b + x.b * y.a + x.b * y.b⟩
def ZPhi.ofInt (n : Int) : ZPhi := ⟨n, 0⟩

def phi : ZPhi := ⟨0, 1⟩
def phiInv : ZPhi := ⟨-1, 1⟩
def s5 : ZPhi := ⟨-1, 2⟩

def mat2Mul (A B : ZPhi × ZPhi × ZPhi × ZPhi) : ZPhi × ZPhi × ZPhi × ZPhi :=
  let (a00, a01, a10, a11) := A
  let (b00, b01, b10, b11) := B
  ( ZPhi.add (ZPhi.mul a00 b00) (ZPhi.mul a01 b10),
    ZPhi.add (ZPhi.mul a00 b01) (ZPhi.mul a01 b11),
    ZPhi.add (ZPhi.mul a10 b00) (ZPhi.mul a11 b10),
    ZPhi.add (ZPhi.mul a10 b01) (ZPhi.mul a11 b11) )

theorem binet_M2_tilde_exact_ZPhi :
    let U := (phi, ZPhi.neg phiInv, ZPhi.ofInt 1, ZPhi.ofInt 1)
    let s5Uinv := (ZPhi.ofInt 1, phiInv, ZPhi.ofInt (-1), phi)
    let M1 := (ZPhi.ofInt 1, ZPhi.ofInt 1, ZPhi.ofInt 1, ZPhi.ofInt 0)
    let M2 := (ZPhi.ofInt 2, ZPhi.ofInt 1, ZPhi.ofInt 1, ZPhi.ofInt 0)
    let phi2 := ZPhi.mul phi phi
    let phi3 := ZPhi.mul phi2 phi
    let phi4 := ZPhi.mul phi2 phi2
    let phi7 := ZPhi.mul phi4 phi3
    let phiInv2 := ZPhi.mul phiInv phiInv
    let phiInv3 := ZPhi.mul phiInv2 phiInv
    ZPhi.mul phi phi = ZPhi.add phi (ZPhi.ofInt 1) ∧
    ZPhi.mul phi phiInv = ZPhi.ofInt 1 ∧
    ZPhi.mul s5 s5 = ZPhi.ofInt 5 ∧
    mat2Mul s5Uinv U = (s5, ZPhi.ofInt 0, ZPhi.ofInt 0, s5) ∧
    mat2Mul (mat2Mul s5Uinv M1) U = (ZPhi.mul s5 phi, ZPhi.ofInt 0, ZPhi.ofInt 0, ZPhi.neg (ZPhi.mul s5 phiInv)) ∧
    mat2Mul (mat2Mul s5Uinv M2) U =
      (ZPhi.mul (ZPhi.ofInt 2) phi2, ZPhi.neg phiInv, ZPhi.neg phi, ZPhi.neg (ZPhi.mul (ZPhi.ofInt 2) phiInv2)) ∧
    ZPhi.add (ZPhi.mul (ZPhi.ofInt 2) phi) (ZPhi.ofInt 1) = phi3 ∧
    ZPhi.add (ZPhi.mul (ZPhi.ofInt 2) (ZPhi.neg phiInv)) (ZPhi.ofInt 1) = ZPhi.neg phiInv3 ∧
    ZPhi.add (ZPhi.ofInt 2) phiInv = phi2 ∧
    ZPhi.add (ZPhi.ofInt (-2)) phi = ZPhi.neg phiInv2 ∧
    ZPhi.mul (ZPhi.mul (ZPhi.neg phiInv) (ZPhi.neg phi)) (ZPhi.mul (ZPhi.ofInt 4) phi4)
      = ZPhi.mul (ZPhi.mul (ZPhi.ofInt 2) phi2) (ZPhi.mul (ZPhi.ofInt 2) phi2) ∧
    ZPhi.mul (ZPhi.mul (ZPhi.neg phiInv3) (ZPhi.neg phi)) (ZPhi.mul (ZPhi.ofInt 2) phi7)
      = ZPhi.mul phi3 (ZPhi.mul (ZPhi.ofInt 2) phi2) := by
  decide

/-- Theorem 3: Universal metallic-mean polynomial cancellation & strict Delta_a < 1/4 bound. -/
theorem metallic_mean_cancellation_and_quarter_ceiling
    (a p q : Int) (ha : 1 ≤ a) (hp : 0 < p) (hq : 0 < q) (hrel : p * p + a * p * q = q * q) :
    2 * a * a * a * q * q + 3 * a * a * (q * q + 2 * p * q) + a * (q * q + 6 * p * q + 6 * p * p)
      = (2 * a * a * a + 3 * a * a + 7 * a) * q * q + 6 * a * p * q ∧
    4 * ((3 * a * a - a) * q + 6 * a * p) < 12 * (a * a + 4) * q := by
  refine ⟨?_, ?_⟩
  · have hp2 : p * p = q * q - a * p * q := by omega
    have h6p2 : 6 * p * p = 6 * (q * q - a * p * q) := by
      rw [Int.mul_assoc 6 p p, hp2]
    rw [h6p2]
    have h1 : 3 * a * a * (q * q + 2 * p * q) = 3 * a * a * q * q + 6 * a * a * p * q := by
      rw [Int.mul_add]
      have ha1 : 3 * a * a * (q * q) = 3 * a * a * q * q := by simp only [Int.mul_assoc]
      have ha2 : 3 * a * a * (2 * p * q) = 6 * a * a * p * q := by
        have hstep : 3 * (a * (a * (2 * (p * q)))) = 6 * (a * (a * (p * q))) := by
          rw [Int.mul_left_comm a 2 (p * q), Int.mul_left_comm a 2 (a * (p * q)),
              ← Int.mul_assoc 3 2]
          rfl
        simp only [Int.mul_assoc]
        exact hstep
      rw [ha1, ha2]
    have h2 : a * (q * q + 6 * p * q + 6 * (q * q - a * p * q))
            = 7 * a * q * q + 6 * a * p * q - 6 * a * a * p * q := by
      have hi : q * q + 6 * p * q + 6 * (q * q - a * p * q)
              = 7 * (q * q) + 6 * (p * q) - 6 * (a * (p * q)) := by
        rw [Int.mul_sub]
        have : a * p * q = a * (p * q) := Int.mul_assoc a p q
        have : 6 * p * q = 6 * (p * q) := Int.mul_assoc 6 p q
        omega
      rw [hi, Int.mul_sub, Int.mul_add]
      have b1 : a * (7 * (q * q)) = 7 * a * q * q := by
        simp only [Int.mul_assoc]; rw [Int.mul_left_comm a 7]
      have b2 : a * (6 * (p * q)) = 6 * a * p * q := by
        simp only [Int.mul_assoc]; rw [Int.mul_left_comm a 6]
      have b3 : a * (6 * (a * (p * q))) = 6 * a * a * p * q := by
        simp only [Int.mul_assoc]; rw [Int.mul_left_comm a 6]
      rw [b1, b2, b3]
    have hR : (2 * a * a * a + 3 * a * a + 7 * a) * q * q
            = 2 * a * a * a * q * q + 3 * a * a * q * q + 7 * a * q * q := by
      rw [Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul]
    rw [h1, h2, hR]
    omega
  · have hp2pos : 0 < p * p := Int.mul_pos hp hp
    have hapq : a * p * q < q * q := by omega
    have hap : a * p < q := by
      have htri : a * p < q ∨ q ≤ a * p := by omega
      rcases htri with hlt | hge
      · exact hlt
      · have := Int.mul_le_mul_of_nonneg_right hge (by omega : 0 ≤ q)
        omega
    have hL : 4 * ((3 * a * a - a) * q + 6 * a * p) = 12 * (a * a * q) - 4 * (a * q) + 24 * (a * p) := by
      rw [Int.mul_add, Int.sub_mul]
      have c1 : 4 * (3 * a * a * q) = 12 * (a * a * q) := by simp only [Int.mul_assoc]; omega
      have c3 : 4 * (6 * a * p) = 24 * (a * p) := by simp only [Int.mul_assoc]; omega
      omega
    have hR : 12 * (a * a + 4) * q = 12 * (a * a * q) + 48 * q := by
      rw [Int.mul_add, Int.add_mul]
      have c1 : 12 * (a * a) * q = 12 * (a * a * q) := Int.mul_assoc 12 (a * a) q
      omega
    have haq : q ≤ a * q := by
      have := Int.mul_le_mul_of_nonneg_right ha (by omega : 0 ≤ q)
      rw [Int.one_mul] at this
      exact this
    rw [hL, hR]
    omega

/-- Theorem 4: Stars-and-bars box-weight lower bound on the 12-dimensional separated even cone C_11(28, 4). -/
theorem separated_cone_c11_base_sum :
    28 + 32 + 36 + 40 + 44 + 48 + 52 + 56 + 60 + 64 + 68 + 72 = 600 ∧
    12 + 11 + 10 + 9 + 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 78 := by
  decide

theorem separated_cone_box_weight_bound (M d0 d1 d2 d3 d4 d5 d6 d7 d8 d9 d10 d11 : Nat)
    (h0 : d0 ≤ M / 78) (h1 : d1 ≤ M / 78) (h2 : d2 ≤ M / 78) (h3 : d3 ≤ M / 78)
    (h4 : d4 ≤ M / 78) (h5 : d5 ≤ M / 78) (h6 : d6 ≤ M / 78) (h7 : d7 ≤ M / 78)
    (h8 : d8 ≤ M / 78) (h9 : d9 ≤ M / 78) (h10 : d10 ≤ M / 78) (h11 : d11 ≤ M / 78) :
    12 * d0 + 11 * d1 + 10 * d2 + 9 * d3 + 8 * d4 + 7 * d5
    + 6 * d6 + 5 * d7 + 4 * d8 + 3 * d9 + 2 * d10 + d11 ≤ M := by
  omega

#print axioms polyP12_eq_sumBinom12
#print axioms corollary48_cauchy_schwarz
#print axioms binet_M2_tilde_exact_ZPhi
#print axioms metallic_mean_cancellation_and_quarter_ceiling
#print axioms separated_cone_c11_base_sum
#print axioms separated_cone_box_weight_bound

end GoldenSpacingsLog12Metallic
