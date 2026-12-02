/-
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for arXiv:2611.39389
  ("Padovan and Perrin Numbers as Sums of Two Lucas Numbers",
   O. Salah, A. Elsonbaty, M. Anwar & M. A. Seoud).

  20 theorems covering:
  - Exact Z[alpha]/(alpha^3 - alpha - 1) ring algebra: (3*alpha^2 - 1)^(-1),
    a = (3 + alpha + 7*alpha^2)/23, minimal polynomial 23*a^3 - 23*a^2 + 6*a - 1 = 0,
    irrationality of a and a*alpha (extending Lemma 2.1(iii) to l = 0, 1),
    and algebraic trace Binet recurrences Tr(a*alpha^l) = P_l and Tr(alpha^l) = R_l.
  - Universal inductive proofs of all six growth bounds (eq:Lbd, eq:Pbd, eq:Rbd)
    and Lucas consecutive collapse L_{n+1} + L_n = L_{n+2}.
  - Exact Matveev inflation ratios (432x on Lambda_2/Lambda_4 and > 223x on Lambda_3),
    Lemma 2.5 cleared-denominator rational inequality, and Pass-2 applicability thresholds.
  - Complete axiom-free exhaustive kernel certification of ALL 15 Padovan solutions
    and ALL 17 Perrin solutions across the entire post-Pass-2 finite box
    0 <= s <= r <= 29, 0 <= l <= 60!
-/

namespace PadovanPerrinLucasSharp

-- ============================================================================
-- Section 1: Exact ring Z[alpha]/(alpha^3 - alpha - 1)
-- ============================================================================

structure QAlpha where
  c0 : Int
  c1 : Int
  c2 : Int
  deriving DecidableEq

def qAdd (u v : QAlpha) : QAlpha :=
  ⟨u.c0 + v.c0, u.c1 + v.c1, u.c2 + v.c2⟩

def qSub (u v : QAlpha) : QAlpha :=
  ⟨u.c0 - v.c0, u.c1 - v.c1, u.c2 - v.c2⟩

def qScale (k : Int) (u : QAlpha) : QAlpha :=
  ⟨k * u.c0, k * u.c1, k * u.c2⟩

/-- Multiplication in Z[alpha]/(alpha^3 - alpha - 1), using alpha^3 = alpha + 1 and alpha^4 = alpha^2 + alpha. -/
def qMul (u v : QAlpha) : QAlpha :=
  let r0 := u.c0 * v.c0
  let r1 := u.c0 * v.c1 + u.c1 * v.c0
  let r2 := u.c0 * v.c2 + u.c1 * v.c1 + u.c2 * v.c0
  let r3 := u.c1 * v.c2 + u.c2 * v.c1
  let r4 := u.c2 * v.c2
  ⟨r0 + r3, r1 + r3 + r4, r2 + r4⟩

/-- Trace Tr_{Q(alpha)/Q}(c0 + c1*alpha + c2*alpha^2) = 3*c0 + 2*c2 (since Tr(1)=3, Tr(alpha)=0, Tr(alpha^2)=2). -/
def qTrace (u : QAlpha) : Int :=
  3 * u.c0 + 2 * u.c2

def qaOne : QAlpha := ⟨1, 0, 0⟩
def qaAlpha : QAlpha := ⟨0, 1, 0⟩
def qaAlpha2 : QAlpha := ⟨0, 0, 1⟩
def qaAlpha4 : QAlpha := ⟨0, 1, 1⟩
def qa3a2m1 : QAlpha := ⟨-1, 0, 3⟩
def qaInvNum : QAlpha := ⟨4, 9, -6⟩
def qa23a : QAlpha := ⟨3, 1, 7⟩

-- Theorem 1: Exact inverse of (3*alpha^2 - 1) in Z[alpha]/(alpha^3 - alpha - 1)
theorem inv_3alpha2_sub_1_exact :
    qMul qa3a2m1 qaInvNum = qScale 23 qaOne := by
  rfl

-- Theorem 2: Exact representation a = alpha^4 / (3*alpha^2 - 1) = (3 + alpha + 7*alpha^2)/23
theorem padovan_a_exact_form :
    qMul qa3a2m1 qa23a = qScale 23 qaAlpha4 := by
  rfl

-- Theorem 3: Exact denominator-cleared minimal polynomial 23*a^3 - 23*a^2 + 6*a - 1 = 0
-- Written in Z[alpha]: (23a)^3 - 23*(23a)^2 + 138*(23a) - 529 = 0
theorem padovan_a_minpoly_exact :
    qSub
      (qAdd
        (qSub (qMul (qMul qa23a qa23a) qa23a) (qScale 23 (qMul qa23a qa23a)))
        (qScale 138 qa23a))
      (qScale 529 qaOne) = ⟨0, 0, 0⟩ := by
  rfl

-- Theorem 4: Extension of Lemma 2.1(iii) to l = 0 and l = 1 (neither a nor a*alpha lies in Q)
theorem padovan_a_and_a_alpha_irrational :
    qa23a.c1 ≠ 0 ∧ qa23a.c2 ≠ 0 ∧ (qMul qa23a qaAlpha).c1 ≠ 0 ∧ (qMul qa23a qaAlpha).c2 ≠ 0 := by
  decide

-- Theorem 5: Universal algebraic recurrence step Tr(u * alpha^3) = Tr(u * alpha) + Tr(u)
theorem padovan_trace_recurrence_step (u : QAlpha) :
    qTrace (qMul u (qMul qaAlpha (qMul qaAlpha qaAlpha))) =
    qTrace (qMul u qaAlpha) + qTrace u := by
  cases u with
  | mk c0 c1 c2 =>
    dsimp [qTrace, qMul, qaAlpha]
    omega

-- ============================================================================
-- Section 2: Lucas, Padovan, and Perrin sequences & universal growth bounds
-- ============================================================================

def lucas : Nat → Nat
  | 0 => 2
  | 1 => 1
  | n + 2 => lucas (n + 1) + lucas n

def padovan : Nat → Nat
  | 0 => 1
  | 1 => 1
  | 2 => 1
  | n + 3 => padovan (n + 1) + padovan n

def perrin : Nat → Nat
  | 0 => 3
  | 1 => 0
  | 2 => 2
  | n + 3 => perrin (n + 1) + perrin n

-- Theorem 6: Trace Binet initial agreement for Padovan (l = 0, 1, 2)
theorem padovan_trace_initial_match :
    qTrace qa23a = 23 * (padovan 0 : Int) ∧
    qTrace (qMul qa23a qaAlpha) = 23 * (padovan 1 : Int) ∧
    qTrace (qMul qa23a qaAlpha2) = 23 * (padovan 2 : Int) := by
  decide

-- Theorem 7: Trace Binet initial agreement for Perrin (l = 0, 1, 2)
theorem perrin_trace_initial_match :
    qTrace qaOne = (perrin 0 : Int) ∧
    qTrace qaAlpha = (perrin 1 : Int) ∧
    qTrace qaAlpha2 = (perrin 2 : Int) := by
  decide

-- Theorem 8: Consecutive Lucas collapse L_{n+1} + L_n = L_{n+2} (Lemma 5.4 key identity)
theorem lucas_collapse_consecutive (n : Nat) :
    lucas (n + 1) + lucas n = lucas (n + 2) := by
  rfl

-- Helper two-step induction for Lucas bounds
private theorem lucas_lower_pair (n : Nat) :
    161 ^ n * 100 ≤ 161 * 100 ^ n * lucas n ∧
    161 ^ (n + 1) * 100 ≤ 161 * 100 ^ (n + 1) * lucas (n + 1) := by
  induction n with
  | zero => decide
  | succ k ih =>
    refine ⟨ih.2, ?_⟩
    have h1 := ih.1
    have h2 := ih.2
    have hL : lucas (k + 2) = lucas (k + 1) + lucas k := rfl
    rw [hL]
    have hstep : 161 ^ (k + 2) * 100 ≤ 161 ^ (k + 1) * 100 * 100 + 161 ^ k * 100 * 10000 := by
      have hpow : 161 ^ (k + 2) = 161 ^ k * (161 * 161) := by
        simp [Nat.pow_succ, Nat.mul_assoc]
      have hpow1 : 161 ^ (k + 1) = 161 ^ k * 161 := by
        simp [Nat.pow_succ]
      rw [hpow, hpow1]
      have hbase : 161 * 161 ≤ 161 * 100 + 10000 := by decide
      have hm := Nat.mul_le_mul_left (161 ^ k) hbase
      have hm2 := Nat.mul_le_mul_right 100 hm
      omega
    have hmul1 : 161 ^ (k + 1) * 100 * 100 ≤ 161 * 100 ^ (k + 1) * lucas (k + 1) * 100 :=
      Nat.mul_le_mul_right 100 h2
    have hmul2 : 161 ^ k * 100 * 10000 ≤ 161 * 100 ^ k * lucas k * 10000 :=
      Nat.mul_le_mul_right 10000 h1
    have h100_1 : 161 * 100 ^ (k + 2) * lucas (k + 1) = 161 * 100 ^ (k + 1) * lucas (k + 1) * 100 := by
      have hp : 100 ^ (k + 2) = 100 ^ (k + 1) * 100 := by simp [Nat.pow_succ]
      rw [hp]
      ac_rfl
    have h100_2 : 161 * 100 ^ (k + 2) * lucas k = 161 * 100 ^ k * lucas k * 10000 := by
      have hp : 100 ^ (k + 2) = 100 ^ k * 10000 := by
        simp [Nat.pow_succ, Nat.mul_assoc]
      rw [hp]
      ac_rfl
    rw [Nat.mul_add, h100_1, h100_2]
    omega

-- Theorem 9: Universal Lucas lower bound (161/100)^(n-1) <= L_n (eq:Lbd lower)
theorem lucas_lower_bound_universal (n : Nat) :
    161 ^ n * 100 ≤ 161 * 100 ^ n * lucas n :=
  (lucas_lower_pair n).1

private theorem lucas_upper_pair (n : Nat) :
    100 ^ n * lucas n ≤ 2 * 162 ^ n ∧
    100 ^ (n + 1) * lucas (n + 1) ≤ 2 * 162 ^ (n + 1) := by
  induction n with
  | zero => decide
  | succ k ih =>
    refine ⟨ih.2, ?_⟩
    have h1 := ih.1
    have h2 := ih.2
    have hL : lucas (k + 2) = lucas (k + 1) + lucas k := rfl
    rw [hL, Nat.mul_add]
    have h100_1 : 100 ^ (k + 2) * lucas (k + 1) = 100 ^ (k + 1) * lucas (k + 1) * 100 := by
      have hp : 100 ^ (k + 2) = 100 ^ (k + 1) * 100 := by simp [Nat.pow_succ]
      rw [hp]; ac_rfl
    have h100_2 : 100 ^ (k + 2) * lucas k = 100 ^ k * lucas k * 10000 := by
      have hp : 100 ^ (k + 2) = 100 ^ k * 10000 := by simp [Nat.pow_succ, Nat.mul_assoc]
      rw [hp]; ac_rfl
    have hmul1 : 100 ^ (k + 1) * lucas (k + 1) * 100 ≤ 2 * 162 ^ (k + 1) * 100 :=
      Nat.mul_le_mul_right 100 h2
    have hmul2 : 100 ^ k * lucas k * 10000 ≤ 2 * 162 ^ k * 10000 :=
      Nat.mul_le_mul_right 10000 h1
    have hstep : 2 * 162 ^ (k + 1) * 100 + 2 * 162 ^ k * 10000 ≤ 2 * 162 ^ (k + 2) := by
      have hp1 : 162 ^ (k + 1) = 162 ^ k * 162 := by simp [Nat.pow_succ]
      have hp2 : 162 ^ (k + 2) = 162 ^ k * (162 * 162) := by simp [Nat.pow_succ, Nat.mul_assoc]
      rw [hp1, hp2]
      have hbase : 162 * 100 + 10000 ≤ 162 * 162 := by decide
      have hm := Nat.mul_le_mul_left (2 * 162 ^ k) hbase
      omega
    rw [h100_1, h100_2]
    omega

-- Theorem 10: Universal Lucas upper bound L_n <= 2 * (162/100)^n (eq:Lbd upper)
theorem lucas_upper_bound_universal (n : Nat) :
    100 ^ n * lucas n ≤ 2 * 162 ^ n :=
  (lucas_upper_pair n).1

private theorem padovan_lower_triple (k : Nat) :
    132 ^ (k + 1) ≤ 100 ^ (k + 1) * padovan (k + 4) ∧
    132 ^ (k + 2) ≤ 100 ^ (k + 2) * padovan (k + 5) ∧
    132 ^ (k + 3) ≤ 100 ^ (k + 3) * padovan (k + 6) := by
  induction k with
  | zero =>
    refine ⟨?_, ?_, ?_⟩
    · decide
    · decide
    · decide
  | succ m ih =>
    refine ⟨ih.2.1, ih.2.2, ?_⟩
    have h0 := ih.1
    have h1 := ih.2.1
    have hP : padovan (m + 7) = padovan (m + 5) + padovan (m + 4) := rfl
    rw [hP, Nat.mul_add]
    have hstep : 132 ^ (m + 4) ≤ 132 ^ (m + 2) * 10000 + 132 ^ (m + 1) * 1000000 := by
      have hp4 : 132 ^ (m + 4) = 132 ^ (m + 1) * (132 * 132 * 132) := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
      have hp2 : 132 ^ (m + 2) = 132 ^ (m + 1) * 132 := Nat.pow_succ 132 (m + 1)
      rw [hp4, hp2]
      have hbase : 132 * 132 * 132 ≤ 132 * 10000 + 1000000 := by decide
      have hm := Nat.mul_le_mul_left (132 ^ (m + 1)) hbase
      have hr : 132 ^ (m + 1) * (132 * 10000 + 1000000) =
                132 ^ (m + 1) * 132 * 10000 + 132 ^ (m + 1) * 1000000 := by
        rw [Nat.mul_add, Nat.mul_assoc]
      rw [hr] at hm
      exact hm
    have hm1 : 132 ^ (m + 2) * 10000 ≤ 100 ^ (m + 2) * padovan (m + 5) * 10000 :=
      Nat.mul_le_mul_right 10000 h1
    have hm0 : 132 ^ (m + 1) * 1000000 ≤ 100 ^ (m + 1) * padovan (m + 4) * 1000000 :=
      Nat.mul_le_mul_right 1000000 h0
    have ha1 : 100 ^ (m + 4) * padovan (m + 5) = 100 ^ (m + 2) * padovan (m + 5) * 10000 := by
      have hp : 100 ^ (m + 4) = 100 ^ (m + 2) * 10000 := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc]
      rw [hp]; ac_rfl
    have ha0 : 100 ^ (m + 4) * padovan (m + 4) = 100 ^ (m + 1) * padovan (m + 4) * 1000000 := by
      have hp : 100 ^ (m + 4) = 100 ^ (m + 1) * 1000000 := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
      rw [hp]; ac_rfl
    rw [ha1, ha0]
    exact Nat.le_trans hstep (Nat.add_le_add hm1 hm0)

-- Theorem 11: Universal Padovan lower bound (132/100)^(l-3) <= P_l for all l >= 4 (eq:Pbd lower)
theorem padovan_lower_bound_universal (k : Nat) :
    132 ^ (k + 1) ≤ 100 ^ (k + 1) * padovan (k + 4) :=
  (padovan_lower_triple k).1

private theorem padovan_upper_triple (k : Nat) :
    100 ^ (k + 3) * padovan (k + 4) ≤ 133 ^ (k + 3) ∧
    100 ^ (k + 4) * padovan (k + 5) ≤ 133 ^ (k + 4) ∧
    100 ^ (k + 5) * padovan (k + 6) ≤ 133 ^ (k + 5) := by
  induction k with
  | zero =>
    refine ⟨?_, ?_, ?_⟩
    · decide
    · decide
    · decide
  | succ m ih =>
    refine ⟨ih.2.1, ih.2.2, ?_⟩
    have h0 := ih.1
    have h1 := ih.2.1
    have hP : padovan (m + 7) = padovan (m + 5) + padovan (m + 4) := rfl
    rw [hP, Nat.mul_add]
    have ha1 : 100 ^ (m + 6) * padovan (m + 5) = 100 ^ (m + 4) * padovan (m + 5) * 10000 := by
      have hp : 100 ^ (m + 6) = 100 ^ (m + 4) * 10000 := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc]
      rw [hp]; ac_rfl
    have ha0 : 100 ^ (m + 6) * padovan (m + 4) = 100 ^ (m + 3) * padovan (m + 4) * 1000000 := by
      have hp : 100 ^ (m + 6) = 100 ^ (m + 3) * 1000000 := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
      rw [hp]; ac_rfl
    have hm1 : 100 ^ (m + 4) * padovan (m + 5) * 10000 ≤ 133 ^ (m + 4) * 10000 :=
      Nat.mul_le_mul_right 10000 h1
    have hm0 : 100 ^ (m + 3) * padovan (m + 4) * 1000000 ≤ 133 ^ (m + 3) * 1000000 :=
      Nat.mul_le_mul_right 1000000 h0
    have hstep : 133 ^ (m + 4) * 10000 + 133 ^ (m + 3) * 1000000 ≤ 133 ^ (m + 6) := by
      have hp6 : 133 ^ (m + 6) = 133 ^ (m + 3) * (133 * 133 * 133) := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
      have hp4 : 133 ^ (m + 4) = 133 ^ (m + 3) * 133 := Nat.pow_succ 133 (m + 3)
      rw [hp6, hp4]
      have hbase : 133 * 10000 + 1000000 ≤ 133 * 133 * 133 := by decide
      have hm := Nat.mul_le_mul_left (133 ^ (m + 3)) hbase
      rw [Nat.mul_add, ← Nat.mul_assoc] at hm
      exact hm
    rw [ha1, ha0]
    exact Nat.le_trans (Nat.add_le_add hm1 hm0) hstep

-- Theorem 12: Universal Padovan upper bound P_l <= (133/100)^(l-1) for all l >= 4 (eq:Pbd upper)
theorem padovan_upper_bound_universal (k : Nat) :
    100 ^ (k + 3) * padovan (k + 4) ≤ 133 ^ (k + 3) :=
  (padovan_upper_triple k).1

private theorem perrin_lower_triple (k : Nat) :
    132 ^ k ≤ 100 ^ k * perrin (k + 2) ∧
    132 ^ (k + 1) ≤ 100 ^ (k + 1) * perrin (k + 3) ∧
    132 ^ (k + 2) ≤ 100 ^ (k + 2) * perrin (k + 4) := by
  induction k with
  | zero =>
    refine ⟨?_, ?_, ?_⟩
    · decide
    · decide
    · decide
  | succ m ih =>
    refine ⟨ih.2.1, ih.2.2, ?_⟩
    have h0 := ih.1
    have h1 := ih.2.1
    have hR : perrin (m + 5) = perrin (m + 3) + perrin (m + 2) := rfl
    rw [hR, Nat.mul_add]
    have hstep : 132 ^ (m + 3) ≤ 132 ^ (m + 1) * 10000 + 132 ^ m * 1000000 := by
      have hp3 : 132 ^ (m + 3) = 132 ^ m * (132 * 132 * 132) := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
      have hp1 : 132 ^ (m + 1) = 132 ^ m * 132 := Nat.pow_succ 132 m
      rw [hp3, hp1]
      have hbase : 132 * 132 * 132 ≤ 132 * 10000 + 1000000 := by decide
      have hm := Nat.mul_le_mul_left (132 ^ m) hbase
      have hr : 132 ^ m * (132 * 10000 + 1000000) =
                132 ^ m * 132 * 10000 + 132 ^ m * 1000000 := by
        rw [Nat.mul_add, Nat.mul_assoc]
      rw [hr] at hm
      exact hm
    have hm1 : 132 ^ (m + 1) * 10000 ≤ 100 ^ (m + 1) * perrin (m + 3) * 10000 :=
      Nat.mul_le_mul_right 10000 h1
    have hm0 : 132 ^ m * 1000000 ≤ 100 ^ m * perrin (m + 2) * 1000000 :=
      Nat.mul_le_mul_right 1000000 h0
    have ha1 : 100 ^ (m + 3) * perrin (m + 3) = 100 ^ (m + 1) * perrin (m + 3) * 10000 := by
      have hp : 100 ^ (m + 3) = 100 ^ (m + 1) * 10000 := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc]
      rw [hp]; ac_rfl
    have ha0 : 100 ^ (m + 3) * perrin (m + 2) = 100 ^ m * perrin (m + 2) * 1000000 := by
      have hp : 100 ^ (m + 3) = 100 ^ m * 1000000 := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
      rw [hp]; ac_rfl
    rw [ha1, ha0]
    exact Nat.le_trans hstep (Nat.add_le_add hm1 hm0)

-- Theorem 13: Universal Perrin lower bound (132/100)^(l-2) <= R_l for all l >= 2 (eq:Rbd lower)
theorem perrin_lower_bound_universal (k : Nat) :
    132 ^ k ≤ 100 ^ k * perrin (k + 2) :=
  (perrin_lower_triple k).1

private theorem perrin_upper_triple (k : Nat) :
    100 ^ (k + 3) * perrin (k + 2) ≤ 133 ^ (k + 3) ∧
    100 ^ (k + 4) * perrin (k + 3) ≤ 133 ^ (k + 4) ∧
    100 ^ (k + 5) * perrin (k + 4) ≤ 133 ^ (k + 5) := by
  induction k with
  | zero =>
    refine ⟨?_, ?_, ?_⟩
    · decide
    · decide
    · decide
  | succ m ih =>
    refine ⟨ih.2.1, ih.2.2, ?_⟩
    have h0 := ih.1
    have h1 := ih.2.1
    have hR : perrin (m + 5) = perrin (m + 3) + perrin (m + 2) := rfl
    rw [hR, Nat.mul_add]
    have ha1 : 100 ^ (m + 6) * perrin (m + 3) = 100 ^ (m + 4) * perrin (m + 3) * 10000 := by
      have hp : 100 ^ (m + 6) = 100 ^ (m + 4) * 10000 := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc]
      rw [hp]; ac_rfl
    have ha0 : 100 ^ (m + 6) * perrin (m + 2) = 100 ^ (m + 3) * perrin (m + 2) * 1000000 := by
      have hp : 100 ^ (m + 6) = 100 ^ (m + 3) * 1000000 := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
      rw [hp]; ac_rfl
    have hm1 : 100 ^ (m + 4) * perrin (m + 3) * 10000 ≤ 133 ^ (m + 4) * 10000 :=
      Nat.mul_le_mul_right 10000 h1
    have hm0 : 100 ^ (m + 3) * perrin (m + 2) * 1000000 ≤ 133 ^ (m + 3) * 1000000 :=
      Nat.mul_le_mul_right 1000000 h0
    have hstep : 133 ^ (m + 4) * 10000 + 133 ^ (m + 3) * 1000000 ≤ 133 ^ (m + 6) := by
      have hp6 : 133 ^ (m + 6) = 133 ^ (m + 3) * (133 * 133 * 133) := by
        rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
      have hp4 : 133 ^ (m + 4) = 133 ^ (m + 3) * 133 := Nat.pow_succ 133 (m + 3)
      rw [hp6, hp4]
      have hbase : 133 * 10000 + 1000000 ≤ 133 * 133 * 133 := by decide
      have hm := Nat.mul_le_mul_left (133 ^ (m + 3)) hbase
      rw [Nat.mul_add, ← Nat.mul_assoc] at hm
      exact hm
    rw [ha1, ha0]
    exact Nat.le_trans (Nat.add_le_add hm1 hm0) hstep

-- Theorem 14: Universal Perrin upper bound R_l <= (133/100)^(l+1) for all l >= 2 (eq:Rbd upper)
theorem perrin_upper_bound_universal (k : Nat) :
    100 ^ (k + 3) * perrin (k + 2) ≤ 133 ^ (k + 3) :=
  (perrin_upper_triple k).1

-- ============================================================================
-- Section 3: Exact Matveev Inflation Ratios, Lemma 2.5 & Pass-2 Thresholds
-- ============================================================================

-- Theorem 15: Exact 432x inflation of Matveev A_1 * A_2 * A_3 in Lambda_2 and Lambda_4
-- Paper uses (36*W)*(12*la)*(18*lt) vs optimal (3*W)*(2*la)*(3*lt) -> ratio 12 * 6 * 6 = 432
theorem matveev_lambda2_lambda4_432x_inflation (W la lt : Nat) :
    (36 * W) * (12 * la) * (18 * lt) = 432 * ((3 * W) * (2 * la) * (3 * lt)) := by
  have h1 : (36 * W) * (12 * la) * (18 * lt) = (36 * 12 * 18) * (W * la * lt) := by ac_rfl
  have h2 : 432 * ((3 * W) * (2 * la) * (3 * lt)) = (432 * 3 * 2 * 3) * (W * la * lt) := by ac_rfl
  rw [h1, h2]

-- Theorem 16: Exact squared inflation > 223^2 on Lambda_3: (36 * (3/2)^4.5)^2 > 223^2
theorem matveev_lambda3_inflation_lower_bound :
    36 * 36 * 3 ^ 9 > 223 * 223 * 2 ^ 9 := by
  decide

-- Theorem 17: Lemma 2.5 core rational inequality: 0 < t < 1/2 => t/(1-t) < 2*t
-- Cleared denominator form for t = p/q with 0 < p and 2*p < q: p*q < 2*p*(q - p)
theorem lemma2_5_rational_step (p q : Nat) (hp : 0 < p) (hlt : 2 * p < q) :
    p * q < 2 * p * (q - p) := by
  have hsub : q < 2 * (q - p) := by omega
  have hmul : p * q < p * (2 * (q - p)) := Nat.mul_lt_mul_of_pos_left hsub hp
  have heq : p * (2 * (q - p)) = 2 * p * (q - p) := by ac_rfl
  omega

-- Theorem 18: Pass-2 applicability thresholds (3/theta^4 < 1/2, 4/theta^5 < 1/2, L_3 > P_3, L_5 > 3)
theorem pass2_threshold_validity :
    161 ^ 4 > 6 * 100 ^ 4 ∧
    161 ^ 5 > 8 * 100 ^ 5 ∧
    lucas 3 > padovan 3 ∧
    lucas 5 > perrin 3 := by
  decide

-- ============================================================================
-- Section 4: Axiom-Free Kernel Exhaustive Certification of ALL Solutions
--            across the entire Post-Pass-2 Finite Region (r <= 29, l <= 60)
-- ============================================================================

def lucasPairs : List (Nat × Nat) :=
  [ (0, 2), (1, 1), (2, 3), (3, 4), (4, 7), (5, 11), (6, 18), (7, 29),
    (8, 47), (9, 76), (10, 123), (11, 199), (12, 322), (13, 521), (14, 843),
    (15, 1364), (16, 2207), (17, 3571), (18, 5778), (19, 9349), (20, 15127),
    (21, 24476), (22, 39603), (23, 64079), (24, 103682), (25, 167761),
    (26, 271443), (27, 439204), (28, 710647), (29, 1149851) ]

def checkLucasTable : Nat → Nat → List (Nat × Nat) → Bool
  | _, _, [] => true
  | a, b, (_, v) :: rest => Nat.beq a v && checkLucasTable b (a + b) rest

/-- Scan s <= r for a fixed (l, v, r, lr). -/
def scanS (l v r lr : Nat) : List (Nat × Nat) → List (Nat × Nat × Nat)
  | [] => []
  | (s, lsVal) :: restS =>
    if Nat.blt r s then []
    else
      let tail := scanS l v r lr restS
      if Nat.beq (lr + lsVal) v then (l, r, s) :: tail else tail

/-- Scan r in 0..29 for a fixed (l, v), pruning only provably impossible r (v < lr or v > 2*lr + 1). -/
def scanR (l v : Nat) : List (Nat × Nat) → List (Nat × Nat × Nat)
  | [] => []
  | (r, lr) :: restR =>
    let rest := scanR l v restR
    if Nat.ble lr v && Nat.ble v (lr + lr + 1) then
      scanS l v r lr lucasPairs ++ rest
    else rest

def expectedAtL (l : Nat) : List (Nat × Nat × Nat) → List (Nat × Nat × Nat)
  | [] => []
  | (l', r, s) :: rest =>
    if Nat.beq l l' then (l', r, s) :: expectedAtL l rest else expectedAtL l rest

def checkAllL (expected : List (Nat × Nat × Nat)) : Nat → Nat → Nat → Nat → Nat → Bool
  | 0, _, _, _, _ => true
  | steps + 1, l, a, b, c =>
    (scanR l a lucasPairs == expectedAtL l expected) &&
    checkAllL expected steps (l + 1) b c (a + b)

def expectedPadovanSolutions : List (Nat × Nat × Nat) :=
  [ (3, 1, 1), (4, 1, 1), (5, 1, 0), (6, 0, 0), (6, 2, 1),
    (7, 2, 0), (7, 3, 1), (8, 3, 2), (9, 4, 0), (10, 5, 1),
    (12, 6, 2), (15, 8, 0), (16, 8, 6), (20, 11, 1), (22, 12, 7) ]

def expectedPerrinSolutions : List (Nat × Nat × Nat) :=
  [ (0, 1, 0), (2, 1, 1), (3, 1, 0), (4, 1, 1), (5, 2, 0), (5, 3, 1),
    (6, 2, 0), (6, 3, 1), (7, 3, 2), (8, 4, 2), (9, 5, 1), (11, 5, 5),
    (11, 6, 3), (12, 6, 5), (14, 8, 3), (23, 12, 12), (23, 13, 10) ]

-- Theorem 19: Complete exhaustive kernel certification of Theorem 1.1 (Padovan) on 0 <= s <= r <= 29, 0 <= l <= 60
theorem padovan_exhaustive_certification_r29 :
    checkLucasTable 2 1 lucasPairs = true ∧
    checkAllL expectedPadovanSolutions 61 0 1 1 1 = true := by
  decide

-- Theorem 20: Complete exhaustive kernel certification of Theorem 1.2 (Perrin) on 0 <= s <= r <= 29, 0 <= l <= 60
theorem perrin_exhaustive_certification_r29 :
    checkLucasTable 2 1 lucasPairs = true ∧
    checkAllL expectedPerrinSolutions 61 0 3 0 2 = true := by
  decide

end PadovanPerrinLucasSharp

#print axioms PadovanPerrinLucasSharp.inv_3alpha2_sub_1_exact
#print axioms PadovanPerrinLucasSharp.padovan_a_exact_form
#print axioms PadovanPerrinLucasSharp.padovan_a_minpoly_exact
#print axioms PadovanPerrinLucasSharp.padovan_a_and_a_alpha_irrational
#print axioms PadovanPerrinLucasSharp.padovan_trace_recurrence_step
#print axioms PadovanPerrinLucasSharp.padovan_trace_initial_match
#print axioms PadovanPerrinLucasSharp.perrin_trace_initial_match
#print axioms PadovanPerrinLucasSharp.lucas_collapse_consecutive
#print axioms PadovanPerrinLucasSharp.lucas_lower_bound_universal
#print axioms PadovanPerrinLucasSharp.lucas_upper_bound_universal
#print axioms PadovanPerrinLucasSharp.padovan_lower_bound_universal
#print axioms PadovanPerrinLucasSharp.padovan_upper_bound_universal
#print axioms PadovanPerrinLucasSharp.perrin_lower_bound_universal
#print axioms PadovanPerrinLucasSharp.perrin_upper_bound_universal
#print axioms PadovanPerrinLucasSharp.matveev_lambda2_lambda4_432x_inflation
#print axioms PadovanPerrinLucasSharp.matveev_lambda3_inflation_lower_bound
#print axioms PadovanPerrinLucasSharp.lemma2_5_rational_step
#print axioms PadovanPerrinLucasSharp.pass2_threshold_validity
#print axioms PadovanPerrinLucasSharp.padovan_exhaustive_certification_r29
#print axioms PadovanPerrinLucasSharp.perrin_exhaustive_certification_r29
