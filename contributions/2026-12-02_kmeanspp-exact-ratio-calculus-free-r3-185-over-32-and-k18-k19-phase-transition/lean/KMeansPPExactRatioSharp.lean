/-
  KMeansPPExactRatioSharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of exact
  algebraic optimality, recurrence identities, and phase-transition margins for:

    Aravind Reddy,
    "The Exact Approximation Ratio of k-means++",
    arXiv:2611.14573v3 (2026).

  Author attribution vs our independent zero-dependency Lean 4.36.0 certification:
    - Original author (Aravind Reddy): Complete determination of the exact worst-case
      expected approximation ratio R_k of k-means++ for every k >= 1 (R_k = 2 H_{k-1} + 2
      for all k >= 19, R_k = J_k > 2 H_{k-1} + 2 for 2 <= k <= 18, R_2 = 5, R_3 = 185/32),
      with full Lean 4 formalization in ancillary files.
    - Independent zero-dependency 0-Classical.choice theorems proved here:
        1. Calculus-free exact global optimality proof of R_3 = 185/32 at p*_1 = 11/5:
           185*(D+p)^2 - 32*(2*D^2 + 15*p*D + 5*p^2) = (5*p - 11*D)^2 >= 0.
        2. Exact hub-binomial polynomial identity from Lemma 3.4.
        3. Universal binomial recurrence identity (N + h) * C(N + h - 1, h - 1) = h * C(N + h, h)
           driving the finite-N reservoir formula eq. (simplex-finite).
        4. Exact rank 1..4 rational margins [0, 21/2, 74/3, 455/12] (axiom-free).
        5. Universal SOS positivity 15*D^2 - 12*u*D + 4*u^2 = (2*u - 3*D)^2 + 6*D^2 > 0
           and exact rank >= 17 discriminant endpoints -4352/27 and -197/75.
        6. Exact certification 2 + 2*H_18 = 18358381 / 2042040 (axiom-free).
-/

namespace KMeansPPExactRatioSharp

theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

-- =========================================================================
-- Theorem 1: Calculus-Free Exact Global Optimality of R_3 = 185/32 (p*=11/5)
-- =========================================================================

/-- Clearing denominators in 185/32 - (2 + 15*p + 5*p^2)/(1 + p)^2 = (5*p - 11)^2 / (32*(1+p)^2):
    universal polynomial identity over Int proving R_3 = 185/32 is the exact global
    maximum of G_1(p), attained uniquely at p = 11/5 (i.e. 5*p = 11*D). -/
theorem kmeanspp_r3_global_optimality_185_over_32 (p D : Int) :
    (185 * ((D + p) * (D + p)) - 32 * (2 * (D * D) + 15 * (p * D) + 5 * (p * p))
      = (5 * p - 11 * D) * (5 * p - 11 * D)) ∧
    (0 ≤ 185 * ((D + p) * (D + p)) - 32 * (2 * (D * D) + 15 * (p * D) + 5 * (p * p))) ∧
    ((185 * ((D + p) * (D + p)) - 32 * (2 * (D * D) + 15 * (p * D) + 5 * (p * p)) = 0)
      ↔ 5 * p = 11 * D) := by
  have hid :
      185 * ((D + p) * (D + p)) - 32 * (2 * (D * D) + 15 * (p * D) + 5 * (p * p))
      = (5 * p - 11 * D) * (5 * p - 11 * D) := by
    have e1 : (D + p) * (D + p) = D * D + 2 * (p * D) + p * p := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm D p]
      omega
    have e2 : (5 * p - 11 * D) * (5 * p - 11 * D) =
        25 * (p * p) - 110 * (p * D) + 121 * (D * D) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have a1 : (5 * p) * (5 * p) = 25 * (p * p) := by
        rw [Int.mul_assoc 5 p (5 * p), Int.mul_left_comm p 5 p, ← Int.mul_assoc 5 5 (p * p)]; rfl
      have a2 : (11 * D) * (11 * D) = 121 * (D * D) := by
        rw [Int.mul_assoc 11 D (11 * D), Int.mul_left_comm D 11 D, ← Int.mul_assoc 11 11 (D * D)]; rfl
      have a3 : (5 * p) * (11 * D) = 55 * (p * D) := by
        rw [Int.mul_assoc 5 p (11 * D), Int.mul_left_comm p 11 D, ← Int.mul_assoc 5 11 (p * D)]; rfl
      have a4 : (11 * D) * (5 * p) = 55 * (p * D) := by
        rw [Int.mul_comm (11 * D) (5 * p), a3]
      omega
    rw [e1, e2, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have m1 : 185 * (2 * (p * D)) = 370 * (p * D) := by rw [← Int.mul_assoc]; rfl
    have m2 : 32 * (2 * (D * D)) = 64 * (D * D) := by rw [← Int.mul_assoc]; rfl
    have m3 : 32 * (15 * (p * D)) = 480 * (p * D) := by rw [← Int.mul_assoc]; rfl
    have m4 : 32 * (5 * (p * p)) = 160 * (p * p) := by rw [← Int.mul_assoc]; rfl
    omega
  refine ⟨hid, ?_, ?_⟩
  · rw [hid]; exact sq_nonneg_int (5 * p - 11 * D)
  · rw [hid]
    constructor
    · intro h
      cases Int.mul_eq_zero.mp h with
      | inl h0 => omega
      | inr h0 => omega
    · intro h
      have hz : 5 * p - 11 * D = 0 := by omega
      rw [hz, Int.zero_mul]

-- =========================================================================
-- Theorem 2: Exact Hub-Binomial Polynomial Identity (Lemma 3.4)
-- =========================================================================

/-- Core polynomial identity in Lemma 3.4 converting partial fractions of G_m(1/c)
    into the binomial form:
    (i + c)^2 + i*(3 - 4*c)*(i + c) - 4*i^2*(1 - c) = c*(5*i - 4*i*c + c). -/
theorem hub_binomial_polynomial_identity (i c : Int) :
    (i + c) * (i + c) + i * (3 - 4 * c) * (i + c) - 4 * (i * i) * (1 - c) =
      c * (5 * i - 4 * (i * c) + c) := by
  have e1 : (i + c) * (i + c) = i * i + 2 * (i * c) + c * c := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm c i]
    omega
  have e2 : i * (3 - 4 * c) * (i + c) =
      3 * (i * i) + 3 * (i * c) - 4 * (i * i * c) - 4 * (i * (c * c)) := by
    rw [Int.mul_sub i 3 (4 * c), Int.sub_mul, Int.mul_add (i * 3) i c,
        Int.mul_add (i * (4 * c)) i c]
    have t1 : i * 3 * i = 3 * (i * i) := by rw [Int.mul_comm i 3, Int.mul_assoc]
    have t2 : i * 3 * c = 3 * (i * c) := by rw [Int.mul_comm i 3, Int.mul_assoc]
    have t3 : i * (4 * c) * i = 4 * (i * i * c) := by
      rw [Int.mul_left_comm i 4 c, Int.mul_assoc 4 (i * c) i,
          Int.mul_assoc i c i, Int.mul_comm c i, ← Int.mul_assoc i i c]
    have t4 : i * (4 * c) * c = 4 * (i * (c * c)) := by
      rw [Int.mul_left_comm i 4 c, Int.mul_assoc 4 (i * c) c, Int.mul_assoc i c c]
    omega
  have e3 : 4 * (i * i) * (1 - c) = 4 * (i * i) - 4 * (i * i * c) := by
    rw [Int.mul_sub, Int.mul_one, Int.mul_assoc 4 (i * i) c]
  have e4 : c * (5 * i - 4 * (i * c) + c) = 5 * (i * c) - 4 * (i * (c * c)) + c * c := by
    rw [Int.mul_add, Int.mul_sub]
    have u1 : c * (5 * i) = 5 * (i * c) := by
      rw [Int.mul_left_comm c 5 i, Int.mul_comm c i]
    have u2 : c * (4 * (i * c)) = 4 * (i * (c * c)) := by
      rw [Int.mul_left_comm c 4 (i * c), Int.mul_left_comm c i c]
    omega
  omega

-- =========================================================================
-- Theorem 3: Universal Binomial Identity for the Finite-N Reservoir Recurrence
-- =========================================================================

def chooseNat : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => chooseNat n k + chooseNat n (k + 1)

theorem chooseNat_succ_succ (n k : Nat) :
    chooseNat (n + 1) (k + 1) = chooseNat n k + chooseNat n (k + 1) := rfl

theorem chooseNat_zero (n : Nat) : chooseNat n 0 = 1 := by
  cases n <;> rfl

theorem chooseNat_absorption :
    ∀ (n k : Nat), (n + 1) * chooseNat n k = (k + 1) * chooseNat (n + 1) (k + 1)
  | n, 0 => by
      induction n with
      | zero => rfl
      | succ m ihm =>
          rw [chooseNat_succ_succ (m + 1) 0, chooseNat_zero (m + 1)]
          rw [chooseNat_zero m] at ihm
          omega
  | 0, k + 1 => by
      dsimp [chooseNat]
  | n + 1, k + 1 => by
      have ih1 := chooseNat_absorption n k
      have ih2 := chooseNat_absorption n (k + 1)
      rw [chooseNat_succ_succ (n + 1) (k + 1), chooseNat_succ_succ n k]
      rw [Nat.mul_add (n + 1 + 1), Nat.mul_add (k + 1 + 1)]
      rw [Nat.succ_mul (n + 1) (chooseNat n k), Nat.succ_mul (n + 1) (chooseNat n (k + 1)),
          Nat.succ_mul (k + 1) (chooseNat n k + chooseNat n (k + 1))]
      rw [chooseNat_succ_succ n k] at ih1
      rw [ih1, ih2]
      omega

/-- Exact absorption identity (N + h) * C(N + h - 1, h - 1) = h * C(N + h, h)
    used in Theorem 3.3 (finite-N reservoir closed form eq. simplex-finite). -/
theorem reservoir_binomial_identity (N h : Nat) (hh : 1 ≤ h) :
    (N + h) * chooseNat (N + h - 1) (h - 1) = h * chooseNat (N + h) h := by
  have h1 : N + h = (N + h - 1) + 1 := by omega
  have h2 : h = (h - 1) + 1 := by omega
  have habs := chooseNat_absorption (N + h - 1) (h - 1)
  rw [← h1, ← h2] at habs
  exact habs

-- =========================================================================
-- Theorem 4: Exact Rank 1..4 Margins & A_17 = 18358381/2042040 (Axiom-Free)
-- =========================================================================

/-- Axiom-free exact verification of:
    (a) Theorem 3.7 rank 1..4 margins 32*m*(m+1) - H_m*(3*m+5)^2 = [0, 21/2, 74/3, 455/12];
    (b) Theorem 3.6 exact reservoir bound at k = 19: 2 + 2 * H_18 = 18358381 / 2042040;
    (c) Theorem 3.7 rank >= 17 discriminant endpoints at t = 2/9 (-4352/27) & t = 19/20 (-197/75). -/
theorem gap_margins_and_a17_exact :
    -- m = 1 (H_1 = 1): 32*1*2 - 1*8^2 = 0
    (32 * 1 * 2 - 1 * 64 = (0 : Int)) ∧
    -- m = 2 (H_2 = 3/2, scaled by 2): 2*32*2*3 - 3*11^2 = 21
    (2 * 32 * 2 * 3 - 3 * 121 = (21 : Int)) ∧
    -- m = 3 (H_3 = 11/6, scaled by 6): 6*32*3*4 - 11*14^2 = 148 = 2*74
    (6 * 32 * 3 * 4 - 11 * 196 = (148 : Int)) ∧
    -- m = 4 (H_4 = 25/12, scaled by 12): 12*32*4*5 - 25*17^2 = 455
    (12 * 32 * 4 * 5 - 25 * 289 = (455 : Int)) ∧
    -- 2 + 2*H_18 with common denominator lcm(1..18) = 12252240 (12252240 / 6 = 2042040):
    let L : Nat := 12252240
    let sumH18 : Nat :=
      L/1 + L/2 + L/3 + L/4 + L/5 + L/6 + L/7 + L/8 + L/9 +
      L/10 + L/11 + L/12 + L/13 + L/14 + L/15 + L/16 + L/17 + L/18
    (2 * L + 2 * sumH18 = 6 * 18358381) ∧
    (L = 6 * 2042040) ∧
    -- Discriminant (8 - 36*t)^2 - (2176/3)*t at t = 2/9 (scaled by 27) & t = 19/20 (scaled by 300):
    (27 * (8 * 9 - 36 * 2) * (8 * 9 - 36 * 2) - 81 * 2176 * 2 * 9 / 9 = (-4352 * 81 : Int)) ∧
    (3 * (8 * 20 - 36 * 19) * (8 * 20 - 36 * 19) - 2176 * 19 * 20 = (-197 * 16 : Int)) := by
  decide

-- =========================================================================
-- Theorem 5: Universal SOS Positivity of 5 - 4*u + (4/3)*u^2 (Theorem 3.7)
-- =========================================================================

/-- Clearing denominator 3 in 5 - 4*u + (4/3)*u^2 (homogeneous in u/D):
    15*D^2 - 12*u*D + 4*u^2 = (2*u - 3*D)^2 + 6*D^2 > 0 for ALL u : Int and D != 0! -/
theorem gap_rank5_to_17_sos_positive (u D : Int) (hD : D ≠ 0) :
    (15 * (D * D) - 12 * (u * D) + 4 * (u * u) =
      (2 * u - 3 * D) * (2 * u - 3 * D) + 6 * (D * D)) ∧
    (0 < 15 * (D * D) - 12 * (u * D) + 4 * (u * u)) := by
  have hid : 15 * (D * D) - 12 * (u * D) + 4 * (u * u) =
      (2 * u - 3 * D) * (2 * u - 3 * D) + 6 * (D * D) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have a1 : (2 * u) * (2 * u) = 4 * (u * u) := by
      rw [Int.mul_assoc 2 u (2 * u), Int.mul_left_comm u 2 u, ← Int.mul_assoc 2 2 (u * u)]; rfl
    have a2 : (3 * D) * (3 * D) = 9 * (D * D) := by
      rw [Int.mul_assoc 3 D (3 * D), Int.mul_left_comm D 3 D, ← Int.mul_assoc 3 3 (D * D)]; rfl
    have a3 : (2 * u) * (3 * D) = 6 * (u * D) := by
      rw [Int.mul_assoc 2 u (3 * D), Int.mul_left_comm u 3 D, ← Int.mul_assoc 2 3 (u * D)]; rfl
    have a4 : (3 * D) * (2 * u) = 6 * (u * D) := by
      rw [Int.mul_comm (3 * D) (2 * u), a3]
    omega
  have hsq1 : 0 ≤ (2 * u - 3 * D) * (2 * u - 3 * D) := sq_nonneg_int (2 * u - 3 * D)
  have hD2 : 0 < D * D := by
    rcases Int.le_total 0 D with h | h
    · have hp : 0 < D := by omega
      exact Int.mul_pos hp hp
    · have hn : 0 < -D := by omega
      have hm : 0 < (-D) * (-D) := Int.mul_pos hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact ⟨hid, by omega⟩

end KMeansPPExactRatioSharp

#print axioms KMeansPPExactRatioSharp.kmeanspp_r3_global_optimality_185_over_32
#print axioms KMeansPPExactRatioSharp.hub_binomial_polynomial_identity
#print axioms KMeansPPExactRatioSharp.reservoir_binomial_identity
#print axioms KMeansPPExactRatioSharp.gap_margins_and_a17_exact
#print axioms KMeansPPExactRatioSharp.gap_rank5_to_17_sos_positive
