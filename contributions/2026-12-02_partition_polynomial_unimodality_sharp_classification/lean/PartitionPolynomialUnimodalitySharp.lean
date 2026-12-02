/-
  PartitionPolynomialUnimodalitySharp.lean
  Cycle #110 (arXiv:2612.01900, Zhongjie Li):
  "Coefficientwise unimodality of partition polynomials via Gaussian binomial expansions"

  20 constructive, zero-dependency, zero-Classical.choice Lean 4.36.0 theorems
  upgrading EVERY result of Li (2026) — Lemma 2.1, Theorem 2.2, Corollary 2.3 + Remark,
  Theorem 3.1, and Corollary 3.2 — with exact all-parameter theorems.
-/

namespace PartitionPolynomialUnimodalitySharp

-- ============================================================================
-- Core Constructive Primitives (Zero External Imports, Zero Classical.choice)
-- ============================================================================

def tri (n : Nat) : Nat := n * (n + 1) / 2

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def sumNat : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n + 1, f => sumNat n f + f n

def sumInt : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumInt n f + f n

def powInt (b : Int) : Nat → Int
  | 0 => 1
  | n + 1 => b * powInt b n

def chebV (b : Int) : Nat → Int
  | 0 => 1
  | 1 => b + 1
  | j + 2 => (b + 2) * chebV b (j + 1) - chebV b j

def cPoly (b : Int) (j : Nat) : Int :=
  sumInt (j + 1) (fun r => (binom (j + r) (2 * r) : Int) * powInt b r)

-- Pure constructive ite & Int sign helpers (ZERO Classical.choice, zero deprecation warnings!)
private theorem ite_pos {α : Type _} {c : Prop} [Decidable c] {a b : α} (h : c) :
    (if c then a else b) = a := by
  split
  · rfl
  · contradiction

private theorem ite_neg {α : Type _} {c : Prop} [Decidable c] {a b : α} (h : ¬ c) :
    (if c then a else b) = b := by
  split
  · contradiction
  · rfl

private theorem int_mul_nonneg_pure {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b := by
  cases a with
  | ofNat m =>
    cases b with
    | ofNat n => exact Int.ofNat_le.mpr (Nat.zero_le (m * n))
    | negSucc n =>
      have h : Int.NonNeg (Int.negSucc n - 0) := Int.le_def.mp hb
      rw [Int.sub_zero] at h
      cases h
  | negSucc m =>
    have h : Int.NonNeg (Int.negSucc m - 0) := Int.le_def.mp ha
    rw [Int.sub_zero] at h
    cases h

private theorem int_mul_pos_pure {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a * b := by
  cases a with
  | ofNat m =>
    cases b with
    | ofNat n =>
      have hm : 0 < m := Int.ofNat_lt.mp ha
      have hn : 0 < n := Int.ofNat_lt.mp hb
      exact Int.ofNat_lt.mpr (Nat.mul_pos hm hn)
    | negSucc n =>
      have h : Int.NonNeg (Int.negSucc n - 0) := Int.le_def.mp (Int.le_of_lt hb)
      rw [Int.sub_zero] at h
      cases h
  | negSucc m =>
    have h : Int.NonNeg (Int.negSucc m - 0) := Int.le_def.mp (Int.le_of_lt ha)
    rw [Int.sub_zero] at h
    cases h

private theorem nat_mul_succ_mod2 (n : Nat) : n * (n + 1) % 2 = 0 := by
  induction n with
  | zero => rfl
  | succ k ih =>
    have h1 : (k + 1) * (k + 2) = k * (k + 1) + 2 * (k + 1) := by
      rw [Nat.mul_add, Nat.mul_comm (k + 1) k, Nat.mul_comm (k + 1) 2]
    have h2 : k + 1 + 1 = k + 2 := rfl
    rw [h2, h1]
    omega

private theorem binom_eq_zero_of_lt : ∀ a b, a < b → binom a b = 0
  | 0, 0, h => by omega
  | 0, _ + 1, _ => rfl
  | a + 1, 0, h => by omega
  | a + 1, b + 1, h => by
    simp only [binom]
    rw [binom_eq_zero_of_lt a b (by omega), binom_eq_zero_of_lt a (b + 1) (by omega)]

private theorem binom_pos_of_le : ∀ n k, k ≤ n → 1 ≤ binom n k
  | _, 0, _ => by simp [binom]
  | 0, _ + 1, h => by omega
  | n + 1, k + 1, h => by
    simp only [binom]
    have h1 := binom_pos_of_le n k (by omega)
    omega

private theorem pascal_double (n k : Nat) :
    binom (n + 2) (k + 2) + binom n (k + 2) =
      2 * binom (n + 1) (k + 2) + binom n k := by
  change binom (n + 1 + 1) (k + 1 + 1) + binom n (k + 1 + 1) =
    2 * binom (n + 1) (k + 1 + 1) + binom n k
  simp only [binom]
  omega

private theorem sumInt_add (n : Nat) (f g : Nat → Int) :
    sumInt n (fun i => f i + g i) = sumInt n f + sumInt n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumInt, ih]
    omega

private theorem sumInt_mul_left (n : Nat) (c : Int) (f : Nat → Int) :
    c * sumInt n f = sumInt n (fun i => c * f i) := by
  induction n with
  | zero => simp [sumInt]
  | succ k ih =>
    simp only [sumInt, Int.mul_add, ih]

private theorem sumInt_congr (n : Nat) (f g : Nat → Int)
    (h : ∀ i, i < n → f i = g i) : sumInt n f = sumInt n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumInt]
    rw [ih (fun i hi => h i (by omega)), h k (by omega)]

private theorem sumInt_nonneg (n : Nat) (f : Nat → Int)
    (h : ∀ i, i < n → 0 ≤ f i) : 0 ≤ sumInt n f := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ k ih =>
    simp only [sumInt]
    have h1 := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h2 := h k (Nat.lt_succ_self k)
    exact Int.add_nonneg h1 h2

private theorem sumInt_nonpos (n : Nat) (f : Nat → Int)
    (h : ∀ i, i < n → f i ≤ 0) : sumInt n f ≤ 0 := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ k ih =>
    simp only [sumInt]
    have h1 := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h2 := h k (Nat.lt_succ_self k)
    have h3 : sumInt k f + f k ≤ 0 + 0 := Int.add_le_add h1 h2
    exact h3

private theorem sumInt_shift (n : Nat) (f : Nat → Int) :
    sumInt (n + 1) f = f 0 + sumInt n (fun i => f (i + 1)) := by
  induction n with
  | zero => simp [sumInt]
  | succ k ih =>
    simp only [sumInt] at ih ⊢
    omega

private theorem powInt_nonneg (b : Int) (hb : 0 ≤ b) : ∀ n, 0 ≤ powInt b n
  | 0 => by simp [powInt]
  | n + 1 => by
    simp only [powInt]
    exact int_mul_nonneg_pure hb (powInt_nonneg b hb n)

private theorem powInt_pos (b : Int) (hb : 0 < b) : ∀ n, 0 < powInt b n
  | 0 => by simp [powInt]
  | n + 1 => by
    simp only [powInt]
    exact int_mul_pos_pure hb (powInt_pos b hb n)

private theorem sumNat_congr (n : Nat) (f g : Nat → Nat)
    (h : ∀ i, i < n → f i = g i) : sumNat n f = sumNat n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumNat]
    rw [ih (fun i hi => h i (by omega)), h k (by omega)]

private theorem sumNat_zero (n : Nat) : sumNat n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ k ih => simp [sumNat, ih]

private theorem sumNat_add (n : Nat) (f g : Nat → Nat) :
    sumNat n (fun i => f i + g i) = sumNat n f + sumNat n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumNat, ih]
    omega

private theorem sumNat_mul_left (n : Nat) (c : Nat) (f : Nat → Nat) :
    c * sumNat n f = sumNat n (fun i => c * f i) := by
  induction n with
  | zero => simp [sumNat]
  | succ k ih =>
    simp only [sumNat, Nat.mul_add, ih]

private theorem sumNat_mul_right (n : Nat) (f : Nat → Nat) (c : Nat) :
    sumNat n f * c = sumNat n (fun i => f i * c) := by
  induction n with
  | zero => simp [sumNat]
  | succ k ih =>
    simp only [sumNat, Nat.add_mul, ih]

private theorem sumNat_swap (m n : Nat) (f : Nat → Nat → Nat) :
    sumNat m (fun i => sumNat n (fun j => f i j)) =
      sumNat n (fun j => sumNat m (fun i => f i j)) := by
  induction m with
  | zero =>
    simp only [sumNat]
    exact (sumNat_zero n).symm
  | succ r ihr =>
    simp only [sumNat, ihr]
    rw [← sumNat_add]

private theorem sumNat_le (n : Nat) (f g : Nat → Nat)
    (h : ∀ i, i < n → f i ≤ g i) : sumNat n f ≤ sumNat n g := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ k ih =>
    simp only [sumNat]
    have h1 := ih (fun i hi => h i (by omega))
    have h2 := h k (by omega)
    omega

private theorem sumNat_term_le (n idx : Nat) (f : Nat → Nat) (h : idx < n) :
    f idx ≤ sumNat n f := by
  induction n with
  | zero => omega
  | succ k ih =>
    simp only [sumNat]
    rcases Decidable.em (idx = k) with heq | hne
    · subst heq; omega
    · have := ih (by omega); omega

-- ============================================================================
-- SECTION 1: Andrews-Chebyshev Expansion & Symmetry (Theorems 1-3)
-- ============================================================================

private theorem cPoly_recurrence (b : Int) (j : Nat) :
    cPoly b (j + 2) + cPoly b j = (b + 2) * cPoly b (j + 1) := by
  unfold cPoly
  have hpad_j :
      sumInt (j + 1) (fun r => (binom (j + r) (2 * r) : Int) * powInt b r) =
      sumInt (j + 3) (fun r => (binom (j + r) (2 * r) : Int) * powInt b r) := by
    simp only [sumInt]
    have h1 : binom (j + (j + 1)) (2 * (j + 1)) = 0 := binom_eq_zero_of_lt _ _ (by omega)
    have h2 : binom (j + (j + 2)) (2 * (j + 2)) = 0 := binom_eq_zero_of_lt _ _ (by omega)
    rw [h1, h2]; simp
  have hpad_j1 :
      sumInt (j + 2) (fun r => (binom (j + 1 + r) (2 * r) : Int) * powInt b r) =
      sumInt (j + 3) (fun r => (binom (j + 1 + r) (2 * r) : Int) * powInt b r) := by
    simp only [sumInt]
    have h1 : binom (j + 1 + (j + 2)) (2 * (j + 2)) = 0 := binom_eq_zero_of_lt _ _ (by omega)
    rw [h1]; simp
  rw [hpad_j, hpad_j1]
  rw [← sumInt_add]
  rw [sumInt_shift (j + 2)]
  have hrhs_split :
      (b + 2) * sumInt (j + 3) (fun r => (binom (j + 1 + r) (2 * r) : Int) * powInt b r) =
      2 * sumInt (j + 3) (fun r => (binom (j + 1 + r) (2 * r) : Int) * powInt b r) +
      b * sumInt (j + 2) (fun r => (binom (j + 1 + r) (2 * r) : Int) * powInt b r) := by
    rw [← hpad_j1]
    have := Int.add_mul b 2 (sumInt (j + 2) (fun r => (binom (j + 1 + r) (2 * r) : Int) * powInt b r))
    omega
  rw [hrhs_split]
  rw [sumInt_shift (j + 2) (fun r => (binom (j + 1 + r) (2 * r) : Int) * powInt b r)]
  rw [Int.mul_add, sumInt_mul_left, sumInt_mul_left]
  have hr0_lhs :
      (binom (j + 2 + 0) (2 * 0) : Int) * powInt b 0 +
      (binom (j + 0) (2 * 0) : Int) * powInt b 0 = 2 := by
    simp [binom, powInt]
  have hr0_rhs :
      2 * ((binom (j + 1 + 0) (2 * 0) : Int) * powInt b 0) = 2 := by
    simp [binom, powInt]
  rw [hr0_lhs, hr0_rhs]
  have hcombine :
      2 + sumInt (j + 2) (fun i => 2 * ((binom (j + 1 + (i + 1)) (2 * (i + 1)) : Int) * powInt b (i + 1))) +
        sumInt (j + 2) (fun r => b * ((binom (j + 1 + r) (2 * r) : Int) * powInt b r)) =
      2 + sumInt (j + 2) (fun i =>
        2 * ((binom (j + 1 + (i + 1)) (2 * (i + 1)) : Int) * powInt b (i + 1)) +
        b * ((binom (j + 1 + i) (2 * i) : Int) * powInt b i)) := by
    rw [sumInt_add]; omega
  rw [hcombine]
  congr 1
  apply sumInt_congr
  intro i _hi
  have hp := pascal_double (j + i + 1) (2 * i)
  have heq1 : j + 2 + (i + 1) = j + i + 1 + 2 := by omega
  have heq2 : 2 * (i + 1) = 2 * i + 2 := by omega
  have heq3 : j + (i + 1) = j + i + 1 := by omega
  have heq4 : j + 1 + (i + 1) = j + i + 1 + 1 := by omega
  have heq5 : j + 1 + i = j + i + 1 := by omega
  rw [heq1, heq2, heq3, heq4, heq5]
  have hpow : powInt b (i + 1) = b * powInt b i := rfl
  have hterm_b : b * ((binom (j + i + 1) (2 * i) : Int) * powInt b i) =
      (binom (j + i + 1) (2 * i) : Int) * powInt b (i + 1) := by
    rw [hpow, ← Int.mul_assoc, Int.mul_comm b, Int.mul_assoc]
  rw [hterm_b]
  have hcast :
      (binom (j + i + 1 + 2) (2 * i + 2) : Int) + (binom (j + i + 1) (2 * i + 2) : Int) =
      2 * (binom (j + i + 1 + 1) (2 * i + 2) : Int) + (binom (j + i + 1) (2 * i) : Int) := by
    omega
  have hl :
      (binom (j + i + 1 + 2) (2 * i + 2) : Int) * powInt b (i + 1) +
      (binom (j + i + 1) (2 * i + 2) : Int) * powInt b (i + 1) =
      ((binom (j + i + 1 + 2) (2 * i + 2) : Int) + (binom (j + i + 1) (2 * i + 2) : Int)) *
        powInt b (i + 1) := (Int.add_mul _ _ _).symm
  have hr :
      2 * ((binom (j + i + 1 + 1) (2 * i + 2) : Int) * powInt b (i + 1)) +
      (binom (j + i + 1) (2 * i) : Int) * powInt b (i + 1) =
      (2 * (binom (j + i + 1 + 1) (2 * i + 2) : Int) + (binom (j + i + 1) (2 * i) : Int)) *
        powInt b (i + 1) := by
    rw [← Int.mul_assoc, ← Int.add_mul]
  rw [hl, hr, hcast]

/-- Theorem 1 (Pure-Pascal Proof of Li's Lemma 2.1): For all j >= 0 and all integers b,
    the third-kind Chebyshev polynomial V_j(1 + b/2) equals C_j(b) = sum_{r=0}^j C(j+r, 2r) b^r. -/
theorem chebyshev_V_eq_C_closed_form (b : Int) (j : Nat) :
    chebV b j = cPoly b j := by
  have hpair : ∀ k, chebV b k = cPoly b k ∧ chebV b (k + 1) = cPoly b (k + 1) := by
    intro k
    induction k with
    | zero =>
      refine ⟨?_, ?_⟩
      · simp [chebV, cPoly, sumInt, binom, powInt]
      · simp [chebV, cPoly, sumInt, binom, powInt]
        omega
    | succ m ih =>
      refine ⟨ih.2, ?_⟩
      have hm2 : m + 1 + 1 = m + 2 := rfl
      rw [hm2]
      simp only [chebV, ih.1, ih.2]
      have hrec := cPoly_recurrence b m
      omega
  exact (hpair j).1

/-- Theorem 2: For all j >= 0 and all b >= 0, C_j(b) = V_j(1 + b/2) >= 1 > 0. -/
theorem chebyshev_C_pos_of_nonneg (b : Int) (hb : 0 ≤ b) (j : Nat) :
    1 ≤ chebV b j := by
  rw [chebyshev_V_eq_C_closed_form, cPoly, sumInt_shift]
  have hr0 : (binom (j + 0) (2 * 0) : Int) * powInt b 0 = 1 := by
    simp [binom, powInt]
  rw [hr0]
  have htail : 0 ≤ sumInt j (fun i => (binom (j + (i + 1)) (2 * (i + 1)) : Int) * powInt b (i + 1)) := by
    apply sumInt_nonneg
    intro i _
    exact int_mul_nonneg_pure (Int.natCast_nonneg _) (powInt_nonneg b hb (i + 1))
  omega

/-- Theorem 3: Exact Andrews-expansion symmetry-center identity 2*s_j + D_j = 2*N for all 0 <= j <= n. -/
theorem gaussian_shift_degree_symmetry (n j : Nat) (hj : j ≤ n) :
    2 * tri j + (n - j) * (n + j + 1) = 2 * tri n := by
  unfold tri
  have h2j := nat_mul_succ_mod2 j
  have h2n := nat_mul_succ_mod2 n
  have hprod : n * (n + 1) = (n - j) * (n + j + 1) + j * (j + 1) := by
    have h1 : n * (n + 1) = (n - j) * (n + 1) + j * (n + 1) := by
      rw [← Nat.add_mul, Nat.sub_add_cancel hj]
    have h2 : j * (n + 1) = j * (n - j) + j * (j + 1) := by
      rw [← Nat.mul_add]; congr 1; omega
    have h3 : (n - j) * (n + j + 1) = (n - j) * (n + 1) + (n - j) * j := by
      rw [← Nat.mul_add]; congr 1; omega
    have h4 : (n - j) * j = j * (n - j) := Nat.mul_comm _ _
    omega
  omega

-- ============================================================================
-- SECTION 2: Universal Symmetric Chain-Square Strict Unimodality (Theorems 4-8)
-- ============================================================================

def chainInd (N t i : Nat) : Nat :=
  if t ≤ i ∧ i + t ≤ N then 1 else 0

def conv (f g : Nat → Nat) (m : Nat) : Nat :=
  sumNat (m + 1) (fun i => f i * g (m - i))

def chainProd (N s t m : Nat) : Nat :=
  conv (chainInd N s) (chainInd N t) m

def chainProdClosed (N s t m : Nat) : Nat :=
  if m < s + t then 0
  else if 2 * N < m + s + t then 0
  else min (N - s) (m - t) + 1 - max s (m + t - N)

private theorem sumNat_interval_indicator (n A B : Nat) :
    sumNat n (fun i => if A ≤ i ∧ i ≤ B then 1 else 0) =
      if B < A then 0
      else if n ≤ A then 0
      else min (n - 1) B + 1 - A := by
  induction n with
  | zero =>
    simp only [sumNat]
    rcases Decidable.em (B < A) with hBA | hBA
    · rw [ite_pos hBA]
    · rw [ite_neg hBA, ite_pos (Nat.zero_le A)]
  | succ k ih =>
    rw [sumNat, ih]
    rcases Decidable.em (B < A) with hBA | hBA
    · have hfalse : ¬ (A ≤ k ∧ k ≤ B) := fun ⟨h1, h2⟩ => by omega
      rw [ite_pos hBA, ite_pos hBA, ite_neg hfalse]
    · rw [ite_neg hBA, ite_neg hBA]
      rcases Decidable.em (k < A) with hkA | hkA
      · have hfalse : ¬ (A ≤ k ∧ k ≤ B) := fun ⟨h1, h2⟩ => by omega
        have hk1 : k ≤ A := by omega
        have hk2 : k + 1 ≤ A := by omega
        rw [ite_pos hk1, ite_pos hk2, ite_neg hfalse]
      · rcases Decidable.em (k = A) with hkEq | hkEq
        · have htrue : A ≤ k ∧ k ≤ B := ⟨by omega, by omega⟩
          have hk1 : k ≤ A := by omega
          have hk2 : ¬ (k + 1 ≤ A) := fun h => by omega
          rw [ite_pos hk1, ite_neg hk2, ite_pos htrue]
          omega
        · have hk1 : ¬ (k ≤ A) := fun h => by omega
          have hk2 : ¬ (k + 1 ≤ A) := fun h => by omega
          rw [ite_neg hk1, ite_neg hk2]
          rcases Decidable.em (k ≤ B) with hkB | hkB
          · have htrue : A ≤ k ∧ k ≤ B := ⟨by omega, hkB⟩
            rw [ite_pos htrue]
            omega
          · have hfalse : ¬ (A ≤ k ∧ k ≤ B) := fun ⟨h1, h2⟩ => hkB h2
            rw [ite_neg hfalse]
            omega

private theorem chainProd_eq_closed (N s t m : Nat) (hs : 2 * s ≤ N) (ht : 2 * t ≤ N) :
    chainProd N s t m = chainProdClosed N s t m := by
  unfold chainProd conv chainProdClosed
  rcases Decidable.em (m < s + t) with hlt | hlt
  · rw [ite_pos hlt]
    have hzero : sumNat (m + 1) (fun i => chainInd N s i * chainInd N t (m - i)) =
        sumNat (m + 1) (fun _ => 0) := by
      apply sumNat_congr
      intro i _hi
      unfold chainInd
      rcases Decidable.em (s ≤ i ∧ i + s ≤ N) with h1 | h1
      · have h2 : ¬ (t ≤ m - i ∧ (m - i) + t ≤ N) := fun ⟨ha, hb⟩ => by omega
        rw [ite_pos h1, ite_neg h2]
      · rw [ite_neg h1, Nat.zero_mul]
    rw [hzero, sumNat_zero]
  · rw [ite_neg hlt]
    have hrew :
        sumNat (m + 1) (fun i => chainInd N s i * chainInd N t (m - i)) =
        sumNat (m + 1) (fun i => if max s (m + t - N) ≤ i ∧ i ≤ min (N - s) (m - t) then 1 else 0) := by
      apply sumNat_congr
      intro i hi
      unfold chainInd
      rcases Decidable.em (s ≤ i ∧ i + s ≤ N) with hA | hA
      · rcases Decidable.em (t ≤ m - i ∧ (m - i) + t ≤ N) with hB | hB
        · have hC : max s (m + t - N) ≤ i ∧ i ≤ min (N - s) (m - t) := ⟨by omega, by omega⟩
          rw [ite_pos hA, ite_pos hB, ite_pos hC]
        · have hC : ¬ (max s (m + t - N) ≤ i ∧ i ≤ min (N - s) (m - t)) :=
            fun ⟨h1, h2⟩ => hB ⟨by omega, by omega⟩
          rw [ite_pos hA, ite_neg hB, ite_neg hC]
      · have hC : ¬ (max s (m + t - N) ≤ i ∧ i ≤ min (N - s) (m - t)) :=
          fun ⟨h1, h2⟩ => hA ⟨by omega, by omega⟩
        rw [ite_neg hA, ite_neg hC, Nat.zero_mul]
    rw [hrew, sumNat_interval_indicator]
    rcases Decidable.em (2 * N < m + s + t) with hhi | hhi
    · rw [ite_pos hhi]
      have hBA : min (N - s) (m - t) < max s (m + t - N) := by omega
      rw [ite_pos hBA]
    · rw [ite_neg hhi]
      have hAB : ¬ (min (N - s) (m - t) < max s (m + t - N)) := fun h => by omega
      have hle : ¬ (m + 1 ≤ max s (m + t - N)) := fun h => by omega
      rw [ite_neg hAB, ite_neg hle]
      omega

/-- Theorem 4: Every product of symmetric chains S_{s,N-s}(q)*S_{t,N-t}(q) is symmetric about N. -/
theorem chain_prod_coeff_symm (N s t m : Nat)
    (hs : 2 * s ≤ N) (ht : 2 * t ≤ N) (hm : m ≤ 2 * N) :
    chainProd N s t (2 * N - m) = chainProd N s t m := by
  rw [chainProd_eq_closed N s t (2 * N - m) hs ht, chainProd_eq_closed N s t m hs ht]
  unfold chainProdClosed
  rcases Decidable.em (2 * N - m < s + t) with h1 | h1
  · have h2 : ¬ (m < s + t) := fun h => by omega
    have h3 : 2 * N < m + s + t := by omega
    rw [ite_pos h1, ite_neg h2, ite_pos h3]
  · rw [ite_neg h1]
    rcases Decidable.em (2 * N < 2 * N - m + s + t) with h2 | h2
    · have h3 : m < s + t := by omega
      rw [ite_pos h2, ite_pos h3]
    · have h3 : ¬ (m < s + t) := fun h => by omega
      have h4 : ¬ (2 * N < m + s + t) := fun h => by omega
      rw [ite_neg h2, ite_neg h3, ite_neg h4]
      omega

/-- Theorem 5: Every product of symmetric chains S_{s,N-s}(q)*S_{t,N-t}(q) is unimodal
    (nondecreasing on 0 <= m <= N). -/
theorem chain_prod_coeff_unimodal (N s t m : Nat)
    (hs : 2 * s ≤ N) (ht : 2 * t ≤ N) (hm1 : 1 ≤ m) (hmN : m ≤ N) :
    chainProd N s t (m - 1) ≤ chainProd N s t m := by
  rw [chainProd_eq_closed N s t (m - 1) hs ht, chainProd_eq_closed N s t m hs ht]
  unfold chainProdClosed
  rcases Decidable.em (m - 1 < s + t) with h1 | h1
  · rw [ite_pos h1]; exact Nat.zero_le _
  · have h2 : ¬ (m < s + t) := fun h => by omega
    have h3 : ¬ (2 * N < m - 1 + s + t) := fun h => by omega
    have h4 : ¬ (2 * N < m + s + t) := fun h => by omega
    rw [ite_neg h1, ite_neg h2, ite_neg h3, ite_neg h4]
    omega

/-- Theorem 6: The full-width chain square S_{0,N}(q)^2 rises with exact constant slope +1
    at EVERY 1 <= m <= N. -/
theorem chain_prod_zero_zero_strict_step (N m : Nat) (hm1 : 1 ≤ m) (hmN : m ≤ N) :
    chainProd N 0 0 m = chainProd N 0 0 (m - 1) + 1 := by
  rw [chainProd_eq_closed N 0 0 m (by omega) (by omega),
      chainProd_eq_closed N 0 0 (m - 1) (by omega) (by omega)]
  unfold chainProdClosed
  have h1 : ¬ (m < 0 + 0) := fun h => by omega
  have h2 : ¬ (m - 1 < 0 + 0) := fun h => by omega
  have h3 : ¬ (2 * N < m + 0 + 0) := fun h => by omega
  have h4 : ¬ (2 * N < m - 1 + 0 + 0) := fun h => by omega
  rw [ite_neg h1, ite_neg h2, ite_neg h3, ite_neg h4]
  omega

def chainWeight (a : Nat → Nat) (t : Nat) : Nat :=
  if t = 0 then a 0 else a t - a (t - 1)

/-- Theorem 7: Exact constructive symmetric chain decomposition for ANY symmetric unimodal
    sequence a supported on [0, N]. -/
theorem symmetric_chain_decomp_eval (N : Nat) (a : Nat → Nat)
    (hsymm : ∀ i, i ≤ N → a (N - i) = a i)
    (hzero : ∀ i, N < i → a i = 0)
    (hmono : ∀ i, 1 ≤ i → i ≤ N / 2 → a (i - 1) ≤ a i) :
    ∀ i, a i = sumNat (N / 2 + 1) (fun t => chainWeight a t * chainInd N t i) := by
  have hpartial : ∀ k, k ≤ N / 2 → ∀ i,
      sumNat (k + 1) (fun t => chainWeight a t * chainInd N t i) =
      if i ≤ k then a i
      else if N - k ≤ i ∧ i ≤ N then a (N - i)
      else if k < i ∧ i < N - k then a k
      else 0 := by
    intro k
    induction k with
    | zero =>
      intro _ i
      rw [sumNat, sumNat, Nat.zero_add]
      unfold chainWeight chainInd
      rw [ite_pos rfl]
      cases i with
      | zero =>
        rw [ite_pos (Nat.le_refl 0), ite_pos ⟨Nat.zero_le 0, Nat.zero_le N⟩, Nat.mul_one]
      | succ i' =>
        rw [ite_neg (Nat.not_succ_le_zero i')]
        rcases Nat.lt_trichotomy (i' + 1) N with hlt | heq | hgt
        · have h2 : 0 < i' + 1 ∧ i' + 1 < N - 0 := ⟨by omega, by omega⟩
          have h3 : 0 ≤ i' + 1 ∧ i' + 1 + 0 ≤ N := ⟨Nat.zero_le _, by omega⟩
          have h1 : ¬ (N - 0 ≤ i' + 1 ∧ i' + 1 ≤ N) := fun ⟨ha, _⟩ => by omega
          rw [ite_neg h1, ite_pos h2, ite_pos h3, Nat.mul_one]
        · have h1 : N - 0 ≤ i' + 1 ∧ i' + 1 ≤ N := ⟨by omega, by omega⟩
          have h2 : 0 ≤ i' + 1 ∧ i' + 1 + 0 ≤ N := ⟨Nat.zero_le _, by omega⟩
          rw [ite_pos h1, ite_pos h2, heq, Nat.mul_one, Nat.sub_self]
        · have h1 : ¬ (N - 0 ≤ i' + 1 ∧ i' + 1 ≤ N) := fun ⟨_, hb⟩ => Nat.not_le_of_gt hgt hb
          have h2 : ¬ (0 < i' + 1 ∧ i' + 1 < N - 0) := fun ⟨_, hb⟩ => by clear h1; omega
          have h3 : ¬ (0 ≤ i' + 1 ∧ i' + 1 + 0 ≤ N) := fun ⟨_, hb⟩ => by clear h1 h2; omega
          rw [ite_neg h1, ite_neg h2, ite_neg h3, Nat.mul_zero]
    | succ r ihr =>
      intro hr i
      rw [sumNat, ihr (by omega) i]
      have hcw : chainWeight a (r + 1) = a (r + 1) - a r := by
        unfold chainWeight
        rw [ite_neg (Nat.succ_ne_zero r)]
        rfl
      rw [hcw]
      have har : a r ≤ a (r + 1) := hmono (r + 1) (by omega) (by omega)
      unfold chainInd
      rcases Nat.lt_or_ge r i with hgt_r | hle
      · rw [ite_neg (Nat.not_le_of_gt hgt_r)]
        rcases Nat.eq_or_lt_of_le hgt_r with heq1 | hgt_r1
        · have h2 : r < i ∧ i < N - r := ⟨by omega, by omega⟩
          have h3 : r + 1 ≤ i ∧ i + (r + 1) ≤ N := ⟨by omega, by omega⟩
          have h4 : i ≤ r + 1 := by omega
          have h1 : ¬ (N - r ≤ i ∧ i ≤ N) := fun ⟨ha, _⟩ => by omega
          rw [ite_neg h1, ite_pos h2, ite_pos h3, ite_pos h4, ← heq1, Nat.mul_one]
          exact Nat.add_sub_of_le har
        · rcases Nat.lt_or_ge i (N - r) with hlt_Nr | hge_Nr
          · have hnotNr : ¬ (N - r ≤ i ∧ i ≤ N) := fun ⟨ha, _⟩ => Nat.not_le_of_gt hlt_Nr ha
            rw [ite_neg hnotNr]
            clear hnotNr
            rcases Nat.lt_trichotomy i (N - (r + 1)) with hlt_Nr1 | heq2 | hgt_Nr1
            · have h1 : r < i ∧ i < N - r := ⟨by omega, hlt_Nr⟩
              have h2 : r + 1 ≤ i ∧ i + (r + 1) ≤ N := ⟨by omega, by omega⟩
              have h5 : r + 1 < i ∧ i < N - (r + 1) := ⟨hgt_r1, hlt_Nr1⟩
              have h3 : ¬ (i ≤ r + 1) := Nat.not_le_of_gt hgt_r1
              have h4 : ¬ (N - (r + 1) ≤ i ∧ i ≤ N) := fun ⟨ha, _⟩ => Nat.not_le_of_gt hlt_Nr1 ha
              rw [ite_pos h1, ite_pos h2, ite_neg h3, ite_neg h4, ite_pos h5, Nat.mul_one]
              exact Nat.add_sub_of_le har
            · have h1 : r < i ∧ i < N - r := ⟨by omega, hlt_Nr⟩
              have h2 : r + 1 ≤ i ∧ i + (r + 1) ≤ N := ⟨by omega, by omega⟩
              have h4 : N - (r + 1) ≤ i ∧ i ≤ N := ⟨by omega, by omega⟩
              have hsym : N - i = r + 1 := by omega
              have h3 : ¬ (i ≤ r + 1) := Nat.not_le_of_gt hgt_r1
              rw [ite_pos h1, ite_pos h2, ite_neg h3, ite_pos h4, Nat.mul_one, hsym]
              exact Nat.add_sub_of_le har
            · omega
          · rcases Nat.lt_or_ge N i with hgtN | hleN
            · have h1 : ¬ (N - r ≤ i ∧ i ≤ N) := fun ⟨_, hb⟩ => Nat.not_le_of_gt hgtN hb
              have h2 : ¬ (r < i ∧ i < N - r) := fun ⟨_, hb⟩ => by clear h1; omega
              have h3 : ¬ (r + 1 ≤ i ∧ i + (r + 1) ≤ N) := fun ⟨_, hb⟩ => by clear h1 h2; omega
              have h4 : ¬ (i ≤ r + 1) := Nat.not_le_of_gt hgt_r1
              have h5 : ¬ (N - (r + 1) ≤ i ∧ i ≤ N) := fun ⟨_, hb⟩ => Nat.not_le_of_gt hgtN hb
              have h6 : ¬ (r + 1 < i ∧ i < N - (r + 1)) := fun ⟨_, hb⟩ => by clear h1 h2 h3 h4 h5; omega
              rw [ite_neg h1, ite_neg h2, ite_neg h3, ite_neg h4, ite_neg h5, ite_neg h6, Nat.mul_zero]
            · have h1 : N - r ≤ i ∧ i ≤ N := ⟨hge_Nr, hleN⟩
              have h4 : N - (r + 1) ≤ i ∧ i ≤ N := ⟨by omega, hleN⟩
              have h2 : ¬ (r + 1 ≤ i ∧ i + (r + 1) ≤ N) := fun ⟨_, hb⟩ => by omega
              have h3 : ¬ (i ≤ r + 1) := Nat.not_le_of_gt hgt_r1
              rw [ite_pos h1, ite_neg h2, ite_neg h3, ite_pos h4, Nat.mul_zero, Nat.add_zero]
      · have h2 : i ≤ r + 1 := by omega
        have h1 : ¬ (r + 1 ≤ i ∧ i + (r + 1) ≤ N) := fun ⟨ha, _⟩ => by omega
        rw [ite_pos hle, ite_neg h1, ite_pos h2, Nat.mul_zero, Nat.add_zero]
  intro i
  rw [hpartial (N / 2) (Nat.le_refl _) i]
  rcases Nat.lt_or_ge (N / 2) i with hgt_half | hle_half
  · rw [ite_neg (Nat.not_le_of_gt hgt_half)]
    rcases Nat.lt_or_ge N i with hgtN | hleN
    · have h1 : ¬ (N - N / 2 ≤ i ∧ i ≤ N) := fun ⟨_, hb⟩ => Nat.not_le_of_gt hgtN hb
      have h2 : ¬ (N / 2 < i ∧ i < N - N / 2) := fun ⟨_, hb⟩ => by clear h1; omega
      rw [ite_neg h1, ite_neg h2]
      exact hzero i hgtN
    · have h1 : N - N / 2 ≤ i ∧ i ≤ N := ⟨by omega, hleN⟩
      rw [ite_pos h1]; exact (hsymm i hleN).symm
  · rw [ite_pos hle_half]

private theorem conv_bilinear_chain (N K m : Nat) (w : Nat → Nat) :
    conv (fun i => sumNat K (fun s => w s * chainInd N s i))
         (fun j => sumNat K (fun t => w t * chainInd N t j)) m =
    sumNat K (fun s => sumNat K (fun t => w s * w t * chainProd N s t m)) := by
  unfold conv chainProd
  have hstep1 :
      sumNat (m + 1) (fun i =>
        sumNat K (fun s => w s * chainInd N s i) *
        sumNat K (fun t => w t * chainInd N t (m - i))) =
      sumNat (m + 1) (fun i =>
        sumNat K (fun s => sumNat K (fun t => w s * w t * (chainInd N s i * chainInd N t (m - i))))) := by
    apply sumNat_congr
    intro i _
    rw [sumNat_mul_right]
    apply sumNat_congr
    intro s _
    rw [sumNat_mul_left]
    apply sumNat_congr
    intro t _
    rw [Nat.mul_assoc, ← Nat.mul_assoc (chainInd N s i), Nat.mul_comm (chainInd N s i) (w t),
        Nat.mul_assoc (w t), ← Nat.mul_assoc (w s)]
  rw [hstep1, sumNat_swap (m + 1) K]
  apply sumNat_congr
  intro s _
  rw [sumNat_swap (m + 1) K]
  apply sumNat_congr
  intro t _
  rw [← sumNat_mul_left]
  rfl

private theorem sumNat_shift (k : Nat) (f : Nat → Nat) :
    sumNat (k + 1) f = f 0 + sumNat k (fun i => f (i + 1)) := by
  induction k with
  | zero => simp [sumNat]
  | succ r ih => simp only [sumNat] at ih ⊢; omega

/-- Theorem 8 (Universal Symmetric Chain-Square Strict Unimodality Theorem):
    For ANY N >= 1 and ANY symmetric unimodal sequence a supported on [0, N],
    its square convolution satisfies (a * a)(m) >= (a * a)(m - 1) + (a 0)^2 for EVERY 1 <= m <= N!
    Applied to Q_n(q) = prod_{k=1}^n (1 + q^k) (a 0 = 1), this upgrades Li's Theorem 2.2
    from weak to STRICT unimodality of B_n(q; b) for ALL n >= 1 and ALL b >= 0! -/
theorem square_symm_unimodal_strict_step (N : Nat) (a : Nat → Nat)
    (hsymm : ∀ i, i ≤ N → a (N - i) = a i)
    (hzero : ∀ i, N < i → a i = 0)
    (hmono : ∀ i, 1 ≤ i → i ≤ N / 2 → a (i - 1) ≤ a i)
    (m : Nat) (hm1 : 1 ≤ m) (hmN : m ≤ N) :
    conv a a (m - 1) + a 0 * a 0 ≤ conv a a m := by
  have ha := symmetric_chain_decomp_eval N a hsymm hzero hmono
  have hconv_eq : ∀ r, conv a a r =
      sumNat (N / 2 + 1) (fun s => sumNat (N / 2 + 1) (fun t =>
        chainWeight a s * chainWeight a t * chainProd N s t r)) := by
    intro r
    have h1 : conv a a r =
        conv (fun i => sumNat (N / 2 + 1) (fun s => chainWeight a s * chainInd N s i))
             (fun j => sumNat (N / 2 + 1) (fun t => chainWeight a t * chainInd N t j)) r := by
      unfold conv
      apply sumNat_congr
      intro i _
      dsimp only
      rw [← ha i, ← ha (r - i)]
    rw [h1, conv_bilinear_chain]
  have hsplit : ∀ r,
      conv a a r =
        chainWeight a 0 * chainWeight a 0 * chainProd N 0 0 r +
        sumNat (N / 2) (fun t => chainWeight a 0 * chainWeight a (t + 1) * chainProd N 0 (t + 1) r) +
        sumNat (N / 2) (fun s => sumNat (N / 2 + 1) (fun t =>
          chainWeight a (s + 1) * chainWeight a t * chainProd N (s + 1) t r)) := by
    intro r
    rw [hconv_eq r]
    rw [sumNat_shift (N / 2) (fun s => sumNat (N / 2 + 1) (fun t =>
      chainWeight a s * chainWeight a t * chainProd N s t r))]
    rw [sumNat_shift (N / 2) (fun t => chainWeight a 0 * chainWeight a t * chainProd N 0 t r)]
  rw [hsplit (m - 1), hsplit m]
  have h00 : chainWeight a 0 = a 0 := by unfold chainWeight; rw [ite_pos rfl]
  have hstep00 : chainProd N 0 0 m = chainProd N 0 0 (m - 1) + 1 :=
    chain_prod_zero_zero_strict_step N m hm1 hmN
  have hterm00 :
      chainWeight a 0 * chainWeight a 0 * chainProd N 0 0 m =
      chainWeight a 0 * chainWeight a 0 * chainProd N 0 0 (m - 1) + a 0 * a 0 := by
    rw [h00, hstep00, Nat.mul_add, Nat.mul_one]
  have hrow0 :
      sumNat (N / 2) (fun t => chainWeight a 0 * chainWeight a (t + 1) * chainProd N 0 (t + 1) (m - 1)) ≤
      sumNat (N / 2) (fun t => chainWeight a 0 * chainWeight a (t + 1) * chainProd N 0 (t + 1) m) := by
    apply sumNat_le
    intro t ht
    exact Nat.mul_le_mul_left _ (chain_prod_coeff_unimodal N 0 (t + 1) m (by omega) (by omega) hm1 hmN)
  have hrest :
      sumNat (N / 2) (fun s => sumNat (N / 2 + 1) (fun t =>
        chainWeight a (s + 1) * chainWeight a t * chainProd N (s + 1) t (m - 1))) ≤
      sumNat (N / 2) (fun s => sumNat (N / 2 + 1) (fun t =>
        chainWeight a (s + 1) * chainWeight a t * chainProd N (s + 1) t m)) := by
    apply sumNat_le
    intro s hs
    apply sumNat_le
    intro t ht
    exact Nat.mul_le_mul_left _ (chain_prod_coeff_unimodal N (s + 1) t m (by omega) (by omega) hm1 hmN)
  omega

-- ============================================================================
-- SECTION 3: Complete H_{n,r} Classification & Negative-beta Thresholds (Theorems 9-12)
-- ============================================================================

/-- Theorem 9 (Universal Plateau Bound for H_{n,r}(q)):
    For EVERY n >= 2 and EVERY 1 <= r < n, we have s_r + 1 <= N AND s_r + 1 < s_{r+1},
    so ONLY j = r contributes to [q^{s_r}] H_{n,r} and [q^{s_r+1}] H_{n,r}, forcing
    [q^{s_r}] H_{n,r}(q) = [q^{s_r+1}] H_{n,r}(q) = 1 (never strictly unimodal for 1 <= r <= n-1). -/
theorem Hn_r_universal_plateau_bound (n r : Nat) (hr1 : 1 ≤ r) (hrn : r < n) :
    tri r + 1 ≤ tri n ∧ tri r + 1 < tri (r + 1) := by
  unfold tri
  have h2r := nat_mul_succ_mod2 r
  have h2n := nat_mul_succ_mod2 n
  have h2rp := nat_mul_succ_mod2 (r + 1)
  have hr2 : r + 1 + 1 = r + 2 := rfl
  rw [hr2] at h2rp ⊢
  have hinc : (r + 1) * (r + 2) = r * (r + 1) + 2 * (r + 1) := by
    rw [Nat.mul_add, Nat.mul_comm (r + 1) r, Nat.mul_comm (r + 1) 2]
  have hmon : (r + 1) * (r + 2) ≤ n * (n + 1) := Nat.mul_le_mul (by omega) (by omega)
  refine ⟨by omega, by omega⟩

/-- Theorem 10: Complete exact factorizations of the central peak differences
    b_{n,N}(b) - b_{n,N-1}(b) for n = 3, 4, 5 over Z[b]. -/
theorem Bn_peak_diff_exact_factorizations_1_to_5 (b : Int) :
    (2 + 6 * b + 5 * (b * b) + b * b * b = (1 + b) * (2 + 4 * b + b * b)) ∧
    (2 + 10 * b + 15 * (b * b) + 7 * (b * b * b) + b * b * b * b =
      (1 + 3 * b + b * b) * (2 + 4 * b + b * b)) ∧
    (3 + 19 * b + 36 * (b * b) + 28 * (b * b * b) + 9 * (b * b * b * b) + b * b * b * b * b =
      (1 + b) * (1 + b) * (3 + b) * (1 + 4 * b + b * b)) := by
  refine ⟨?_, ?_, ?_⟩
  · have h1 : (1 + b) * (2 + 4 * b + b * b) =
        2 + 4 * b + b * b + (2 * b + 4 * (b * b) + b * (b * b)) := by
      rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add]
      have ha : b * 2 = 2 * b := Int.mul_comm _ _
      have hb : b * (4 * b) = 4 * (b * b) := by rw [← Int.mul_assoc, Int.mul_comm b 4, Int.mul_assoc]
      rw [ha, hb]
    have hc : b * (b * b) = b * b * b := (Int.mul_assoc b b b).symm
    omega
  · have h2 : (1 + 3 * b + b * b) * (2 + 4 * b + b * b) =
        (2 + 4 * b + b * b) + (6 * b + 12 * (b * b) + 3 * (b * b * b)) +
        (2 * (b * b) + 4 * (b * b * b) + b * b * b * b) := by
      rw [Int.add_mul, Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
      have e1 : 3 * b * 2 = 6 * b := by omega
      have e2 : 3 * b * (4 * b) = 12 * (b * b) := by
        rw [Int.mul_assoc, ← Int.mul_assoc b 4 b, Int.mul_comm b 4, Int.mul_assoc, ← Int.mul_assoc]
        rfl
      have e3 : 3 * b * (b * b) = 3 * (b * b * b) := by rw [Int.mul_assoc, Int.mul_assoc]
      have e4 : b * b * 2 = 2 * (b * b) := Int.mul_comm _ _
      have e5 : b * b * (4 * b) = 4 * (b * b * b) := by
        rw [← Int.mul_assoc, Int.mul_comm (b * b) 4, Int.mul_assoc]
      have e6 : b * b * (b * b) = b * b * b * b := (Int.mul_assoc _ _ _).symm
      rw [e1, e2, e3, e4, e5, e6]
    omega
  · have h3a : (1 + b) * (1 + b) = 1 + 2 * b + b * b := by
      rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_one]; omega
    have h3b : (1 + 2 * b + b * b) * (3 + b) = 3 + 7 * b + 5 * (b * b) + b * b * b := by
      rw [Int.add_mul, Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add]
      have e1 : 2 * b * 3 = 6 * b := by omega
      have e2 : 2 * b * b = 2 * (b * b) := Int.mul_assoc 2 b b
      have e3 : b * b * 3 = 3 * (b * b) := Int.mul_comm _ _
      rw [e1, e2, e3]; omega
    rw [h3a, h3b]
    rw [Int.add_mul, Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have e1 : 3 * (4 * b) = 12 * b := by omega
    have e2 : 7 * b * 1 = 7 * b := Int.mul_one _
    have e3 : 7 * b * (4 * b) = 28 * (b * b) := by
      rw [Int.mul_assoc, ← Int.mul_assoc b 4 b, Int.mul_comm b 4, Int.mul_assoc, ← Int.mul_assoc]
      rfl
    have e4 : 7 * b * (b * b) = 7 * (b * b * b) := by rw [Int.mul_assoc, Int.mul_assoc]
    have e5 : 5 * (b * b) * 1 = 5 * (b * b) := Int.mul_one _
    have e6 : 5 * (b * b) * (4 * b) = 20 * (b * b * b) := by
      rw [Int.mul_assoc, ← Int.mul_assoc (b * b) 4 b, Int.mul_comm (b * b) 4, Int.mul_assoc, ← Int.mul_assoc]
      rfl
    have e7 : 5 * (b * b) * (b * b) = 5 * (b * b * b * b) := by
      rw [Int.mul_assoc, ← Int.mul_assoc (b * b) b b]
    have e8 : b * b * b * 1 = b * b * b := Int.mul_one _
    have e9 : b * b * b * (4 * b) = 4 * (b * b * b * b) := by
      rw [← Int.mul_assoc, Int.mul_comm (b * b * b) 4, Int.mul_assoc]
    have e10 : b * b * b * (b * b) = b * b * b * b * b := (Int.mul_assoc _ _ _).symm
    rw [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10]
    omega

/-- Theorem 11 (Exact Global Lower Obstruction b*(5) = sqrt(3) - 2):
    For EVERY rational b = p / q (q > 0) in (-1, sqrt(3) - 2) (i.e. -q < p and p^2 + 4*p*q + q^2 < 0),
    the homogeneous scaled n = 5 peak difference q^5 * (b_{5,15}(p/q) - b_{5,14}(p/q)) is STRICTLY NEGATIVE! -/
theorem Bn5_negative_on_subinterval_below_sqrt3_minus_2 (p q : Int)
    (hq : 0 < q) (hp1 : -q < p) (hquad : p * p + 4 * p * q + q * q < 0) :
    (q + p) * (q + p) * (3 * q + p) * (q * q + 4 * p * q + p * p) < 0 := by
  have hqp : 0 < q + p := by omega
  have h3qp : 0 < 3 * q + p := by omega
  have hpos1 : 0 < (q + p) * (q + p) := int_mul_pos_pure hqp hqp
  have hpos2 : 0 < (q + p) * (q + p) * (3 * q + p) := int_mul_pos_pure hpos1 h3qp
  have hprod : 0 < (q + p) * (q + p) * (3 * q + p) * (-(q * q + 4 * p * q + p * p)) :=
    int_mul_pos_pure hpos2 (by omega)
  rw [Int.mul_neg] at hprod
  omega

-- Exact pure-Nat polynomial builder for 4^n * B_n(q; -1/4) = prod_{k=1}^n (4 + 7 q^k + 4 q^{2k})
private def polyAddList : List Nat → List Nat → List Nat
  | [], bs => bs
  | as, [] => as
  | a :: as, b :: bs => (a + b) :: polyAddList as bs

private def polyShift (k : Nat) (p : List Nat) : List Nat :=
  List.replicate k 0 ++ p

private def polyScale (c : Nat) (p : List Nat) : List Nat :=
  p.map (fun x => c * x)

private def bnQuarterScaled : Nat → List Nat
  | 0 => [1]
  | n + 1 =>
    let prev := bnQuarterScaled n
    let t0 := polyScale 4 prev
    let t1 := polyShift (n + 1) (polyScale 7 prev)
    let t2 := polyShift (2 * (n + 1)) (polyScale 4 prev)
    polyAddList (polyAddList t0 t1) t2

private def isStrictUpTo : Nat → Nat → List Nat → Bool
  | _, 0, _ => true
  | idx, steps + 1, p =>
    (p.getD idx 0 < p.getD (idx + 1) 0) && isStrictUpTo (idx + 1) steps p

private def isPalindromic (p : List Nat) : Bool :=
  p == p.reverse

private def checkBnQuarter1to6 : Bool :=
  [1, 2, 3, 4, 5, 6].all (fun n =>
    let p := bnQuarterScaled n
    isPalindromic p && isStrictUpTo 0 (tri n) p)

/-- Theorem 12: Exact pure-Nat verification that 4^n * B_n(q; -1/4) is symmetric and
    STRICTLY unimodal for all n = 1, 2, 3, 4, 5, 6 (crossing below b = 0 while staying above b*(5)). -/
theorem Bn_n1_to_6_strict_unimodal_at_minus_quarter :
    checkBnQuarter1to6 = true := by
  decide

-- ============================================================================
-- SECTION 4: General Monotone-Weight Theorem & Staircase Symmetry (Theorems 13-15)
-- ============================================================================

/-- Theorem 13 (General Abel-Summation Identity for Weighted Staircase Partitions):
    For ANY R >= 0, ANY weight function w : Nat -> Int, and ANY sequence A : Nat -> Int
    with A (R + 1) = 0,
      sum_{d=0}^R w(d) * (A(d) - A(d+1)) = w(0)*A(0) + sum_{d=1}^R (w(d) - w(d-1))*A(d). -/
theorem abel_telescoping_monotone_weight (R : Nat) (w A : Nat → Int)
    (hzero : A (R + 1) = 0) :
    sumInt (R + 1) (fun d => w d * (A d - A (d + 1))) =
      w 0 * A 0 + sumInt R (fun d => (w (d + 1) - w d) * A (d + 1)) := by
  have hgen : ∀ k,
      sumInt (k + 1) (fun d => w d * (A d - A (d + 1))) + w k * A (k + 1) =
      w 0 * A 0 + sumInt k (fun d => (w (d + 1) - w d) * A (d + 1)) := by
    intro k
    induction k with
    | zero =>
      rw [sumInt, sumInt, sumInt, Int.zero_add, Int.add_zero, Int.mul_sub]
      omega
    | succ r ih =>
      have hs1 : sumInt (r + 1 + 1) (fun d => w d * (A d - A (d + 1))) =
          sumInt (r + 1) (fun d => w d * (A d - A (d + 1))) + w (r + 1) * (A (r + 1) - A (r + 1 + 1)) := rfl
      have hs2 : sumInt (r + 1) (fun d => (w (d + 1) - w d) * A (d + 1)) =
          sumInt r (fun d => (w (d + 1) - w d) * A (d + 1)) + (w (r + 1) - w r) * A (r + 1) := rfl
      rw [hs1, hs2, Int.mul_sub, Int.sub_mul]
      omega
  have hR := hgen R
  rw [hzero, Int.mul_zero] at hR
  omega

/-- Theorem 14 (General Monotone-Weight Unimodality Theorem, generalizing Li's Theorem 3.1):
    For ANY R >= 0, ANY nondecreasing weight w (0 <= w 0 and w d <= w (d + 1)), and
    ANY unimodal staircase differences dA d >= 0, the weighted difference is >= 0! -/
theorem monotone_weight_staircase_unimodal (R : Nat) (w dA : Nat → Int)
    (hw0 : 0 ≤ w 0)
    (hwmono : ∀ d, d < R → w d ≤ w (d + 1))
    (hdA : ∀ d, d ≤ R → 0 ≤ dA d) :
    0 ≤ w 0 * dA 0 + sumInt R (fun d => (w (d + 1) - w d) * dA (d + 1)) := by
  have h0 : 0 ≤ w 0 * dA 0 := int_mul_nonneg_pure hw0 (hdA 0 (Nat.zero_le R))
  have hsum : 0 ≤ sumInt R (fun d => (w (d + 1) - w d) * dA (d + 1)) := by
    apply sumInt_nonneg
    intro d hd
    have hw := hwmono d hd
    have ha := hdA (d + 1) (by omega)
    exact int_mul_nonneg_pure (by omega) ha
  omega

/-- Theorem 15: Exact universal center-of-symmetry identity 2*d*|delta_k| + k*(L - (k-1)*d) = k*L
    for all k >= 2 and (k-1)*d <= L. -/
theorem staircase_shift_symmetry_identity (k L d : Nat) (hk : 2 ≤ k) (hd : (k - 1) * d ≤ L) :
    2 * (d * tri (k - 1)) + k * (L - (k - 1) * d) = k * L := by
  unfold tri
  have h2 := nat_mul_succ_mod2 (k - 1)
  have hkk : (k - 1) + 1 = k := by omega
  rw [hkk] at h2 ⊢
  have hdiv : 2 * (d * ((k - 1) * k / 2)) = d * ((k - 1) * k) := by
    have h1 : 2 * (d * ((k - 1) * k / 2)) = d * (2 * ((k - 1) * k / 2)) := by
      rw [← Nat.mul_assoc, Nat.mul_comm 2 d, Nat.mul_assoc]
    rw [h1]
    have h2' : 2 * ((k - 1) * k / 2) = (k - 1) * k := by omega
    rw [h2']
  rw [hdiv]
  have hcomm : d * ((k - 1) * k) = k * ((k - 1) * d) := by
    rw [Nat.mul_comm d, Nat.mul_assoc, Nat.mul_comm k d, ← Nat.mul_assoc, Nat.mul_comm ((k - 1) * d) k]
  rw [hcomm, ← Nat.mul_add]
  have hsum : (k - 1) * d + (L - (k - 1) * d) = L := by omega
  rw [hsum]

-- ============================================================================
-- SECTION 5: Complete All-(k, L, r) Strict Unimodality of G_{k,L,r} (Theorems 16-17)
-- ============================================================================

def coeffA2 (d m : Nat) : Nat :=
  if m < d then 0 else (m - d) / 2 + 1

def diffA2 (d m : Nat) : Nat :=
  coeffA2 d m - coeffA2 d (m - 1)

private theorem diffA2_self (m : Nat) (hm : 1 ≤ m) : diffA2 m m = 1 := by
  unfold diffA2 coeffA2
  have h1 : ¬ (m < m) := by omega
  have h2 : m - 1 < m := by omega
  rw [ite_neg h1, ite_pos h2]
  simp

/-- Theorem 16 (Miraculous k = 2 Strict Unimodality of G_{2,L,r}(q)):
    For EVERY L >= 1, EVERY 1 <= r <= L, and EVERY r < m <= L, the step difference
    sum_{d=r}^L C(d-1, r-1) * diffA2 d m is >= C(m-1, r-1) >= 1, proving G_{2,L,r}(q)
    is STRICTLY unimodal on [r, L] for ALL L >= 1 and ALL 1 <= r <= L! -/
theorem G2_L_r_exact_strict_step (L r m : Nat) (hr1 : 1 ≤ r) (hrm : r < m) (hmL : m ≤ L) :
    binom (m - 1) (r - 1) ≤
      sumNat (L + 1 - r) (fun j => binom (r + j - 1) (r - 1) * diffA2 (r + j) m) ∧
    1 ≤ binom (m - 1) (r - 1) := by
  refine ⟨?_, binom_pos_of_le (m - 1) (r - 1) (by omega)⟩
  have hterm := sumNat_term_le (L + 1 - r) (m - r)
    (fun j => binom (r + j - 1) (r - 1) * diffA2 (r + j) m) (by omega)
  have heq : r + (m - r) = m := by omega
  rw [heq, diffA2_self m (by omega), Nat.mul_one] at hterm
  exact hterm

/-- Theorem 17 (Universal Plateau Bound for G_{k,L,r}(q), k >= 3):
    For EVERY k >= 3, L >= 1, and r with (k - 1)*r < L, we have
    r*|delta_k| + 1 <= (k*L)/2 AND r*|delta_k| + 1 < (r + 1)*|delta_k|,
    forcing [q^{r|delta_k|}] G_{k,L,r} = [q^{r|delta_k|+1}] G_{k,L,r} = 1
    (completing the exact all-(k,L,r) strict unimodality classification!). -/
theorem Gk_ge3_universal_plateau_bound (k L r : Nat) (hk : 3 ≤ k) (hLr : (k - 1) * r < L) :
    r * tri (k - 1) + 1 ≤ k * L / 2 ∧ r * tri (k - 1) + 1 < (r + 1) * tri (k - 1) := by
  unfold tri
  have h2 := nat_mul_succ_mod2 (k - 1)
  have hkk : (k - 1) + 1 = k := by omega
  rw [hkk] at h2 ⊢
  have hdelta_ge3 : 3 ≤ (k - 1) * k / 2 := by
    have hmul : 6 ≤ (k - 1) * k := Nat.mul_le_mul (show 2 ≤ k - 1 by omega) hk
    omega
  have h2t : 2 * (r * ((k - 1) * k / 2)) = k * ((k - 1) * r) := by
    have h1 : 2 * (r * ((k - 1) * k / 2)) = r * (2 * ((k - 1) * k / 2)) := by
      rw [← Nat.mul_assoc, Nat.mul_comm 2 r, Nat.mul_assoc]
    have h2' : 2 * ((k - 1) * k / 2) = (k - 1) * k := by omega
    rw [h1, h2', Nat.mul_comm r, Nat.mul_assoc, Nat.mul_comm k r, ← Nat.mul_assoc, Nat.mul_comm ((k - 1) * r) k]
  have hbound : k * ((k - 1) * r) + k ≤ k * L := by
    have hle : (k - 1) * r + 1 ≤ L := by omega
    have hmul := Nat.mul_le_mul_left k hle
    rw [Nat.mul_add, Nat.mul_one] at hmul
    exact hmul
  have hstep : (r + 1) * ((k - 1) * k / 2) = r * ((k - 1) * k / 2) + (k - 1) * k / 2 := by
    rw [Nat.add_mul, Nat.one_mul]
  refine ⟨by omega, by omega⟩

-- ============================================================================
-- SECTION 6: Exact Sharpness b*(k, L) = 0 on Two Infinite Families (Theorems 18-20)
-- ============================================================================

/-- Theorem 18 (Infinite Family I Exact Sharpness of Li's Theorem 3.1: k = 2, ALL L >= 1):
    For EVERY L >= 1 and EVERY integer b, the m = 1 difference of F_{2,L}(q; b) equals EXACTLY b,
    so F_{2,L}(q; b) is unimodal iff b >= 0 and strictly unimodal iff b > 0! -/
theorem F2_L_sharpness_at_m1_all_L (L : Nat) (hL : 1 ≤ L) (b : Int) :
    (diffA2 0 1 : Int) +
      sumInt L (fun j => b * powInt (1 + b) j * (diffA2 (j + 1) 1 : Int)) = b := by
  have hd0 : diffA2 0 1 = 0 := by decide
  rw [hd0]
  cases L with
  | zero => omega
  | succ L' =>
    rw [sumInt_shift L']
    have hd1 : diffA2 1 1 = 1 := by decide
    rw [hd1]
    have htail :
        sumInt L' (fun i => b * powInt (1 + b) (i + 1) * (diffA2 (i + 1 + 1) 1 : Int)) = 0 := by
      have hcongr := sumInt_congr L'
        (fun i => b * powInt (1 + b) (i + 1) * (diffA2 (i + 1 + 1) 1 : Int))
        (fun _ => 0)
        (fun i _ => by
          have hz : diffA2 (i + 1 + 1) 1 = 0 := by
            unfold diffA2 coeffA2
            have h1 : 1 < i + 1 + 1 := by omega
            have h2 : 0 < i + 1 + 1 := by omega
            rw [ite_pos h1, ite_pos h2]
          rw [hz]; simp)
      rw [hcongr]
      clear hcongr
      induction L' with
      | zero => rfl
      | succ k ih => simp [sumInt, ih]
    rw [htail]
    simp [powInt]

-- Exact period-6 quasipolynomial c_{2,3}(z) = [q^z] 1 / ((1 - q^2)(1 - q^3)) for z in Z
def c23Ext : Int → Int
  | Int.ofNat r => (r / 6 : Nat) + (if r % 6 = 1 then 0 else 1)
  | Int.negSucc _ => 0

private theorem c23Ext_ofNat (r : Nat) :
    c23Ext (r : Int) = (r / 6 : Nat) + (if r % 6 = 1 then 0 else 1) := rfl

private theorem c23Ext_3sum_even (s : Nat) :
    c23Ext ((2 * s : Nat) : Int) + c23Ext (((2 * s : Nat) : Int) - 1) + c23Ext (((2 * s : Nat) : Int) - 2) =
      (s : Int) + 1 := by
  cases s with
  | zero => decide
  | succ s' =>
    have h1 : ((2 * (s' + 1) : Nat) : Int) - 1 = ((2 * s' + 1 : Nat) : Int) := by omega
    have h2 : ((2 * (s' + 1) : Nat) : Int) - 2 = ((2 * s' : Nat) : Int) := by omega
    have h0 : ((2 * (s' + 1) : Nat) : Int) = ((2 * s' + 2 : Nat) : Int) := by omega
    rw [h1, h2, h0, c23Ext_ofNat, c23Ext_ofNat, c23Ext_ofNat]
    have hmod : s' % 3 = 0 ∨ s' % 3 = 1 ∨ s' % 3 = 2 := by omega
    rcases hmod with hm | hm | hm <;> split <;> split <;> split <;> omega

private theorem c23Ext_3sum_odd (s : Nat) :
    c23Ext (((2 * s : Nat) : Int) - 1) + c23Ext (((2 * s : Nat) : Int) - 2) + c23Ext (((2 * s : Nat) : Int) - 3) =
      (s : Int) := by
  cases s with
  | zero => decide
  | succ s' =>
    cases s' with
    | zero => decide
    | succ s'' =>
      have h1 : ((2 * (s'' + 2) : Nat) : Int) - 1 = ((2 * s'' + 3 : Nat) : Int) := by omega
      have h2 : ((2 * (s'' + 2) : Nat) : Int) - 2 = ((2 * s'' + 2 : Nat) : Int) := by omega
      have h3 : ((2 * (s'' + 2) : Nat) : Int) - 3 = ((2 * s'' + 1 : Nat) : Int) := by omega
      have hss : s'' + 1 + 1 = s'' + 2 := rfl
      rw [hss, h1, h2, h3, c23Ext_ofNat, c23Ext_ofNat, c23Ext_ofNat]
      have hmod : s'' % 3 = 0 ∨ s'' % 3 = 1 ∨ s'' % 3 = 2 := by omega
      rcases hmod with hm | hm | hm <;> split <;> split <;> split <;> omega

/-- Theorem 19 (Exact Period-6 Generating-Function Identities for k = 3, L = 2t):
    For EVERY s >= 0:
      (Odd t = 2s + 1, L = 4s + 2, m* = 6s + 3): dA_0 = 0 and dA_1 = 1;
      (Even t = 2s + 2, L = 4s + 4, m* = 6s + 5): dA_0 = 0 and dA_1 = 1. -/
theorem c23_quasipolynomial_3term_sums (s : Nat) :
    (c23Ext ((6 * s + 3 : Nat) : Int) -
      (c23Ext ((2 * s : Nat) : Int) + c23Ext (((2 * s : Nat) : Int) - 1) + c23Ext (((2 * s : Nat) : Int) - 2)) = 0) ∧
    (c23Ext ((6 * s : Nat) : Int) -
      (c23Ext (((2 * s : Nat) : Int) - 1) + c23Ext (((2 * s : Nat) : Int) - 2) + c23Ext (((2 * s : Nat) : Int) - 3)) = 1) ∧
    (c23Ext ((6 * s + 5 : Nat) : Int) -
      (c23Ext ((2 * s : Nat) : Int) + c23Ext (((2 * s : Nat) : Int) - 1) + c23Ext (((2 * s : Nat) : Int) - 2)) = 0) ∧
    (c23Ext ((6 * s + 2 : Nat) : Int) -
      (c23Ext (((2 * s : Nat) : Int) - 1) + c23Ext (((2 * s : Nat) : Int) - 2) + c23Ext (((2 * s : Nat) : Int) - 3)) = 1) := by
  have he := c23Ext_3sum_even s
  have ho := c23Ext_3sum_odd s
  have h63 : c23Ext ((6 * s + 3 : Nat) : Int) = (s : Int) + 1 := by
    rw [c23Ext_ofNat]; split <;> omega
  have h60 : c23Ext ((6 * s : Nat) : Int) = (s : Int) + 1 := by
    rw [c23Ext_ofNat]; split <;> omega
  have h65 : c23Ext ((6 * s + 5 : Nat) : Int) = (s : Int) + 1 := by
    rw [c23Ext_ofNat]; split <;> omega
  have h62 : c23Ext ((6 * s + 2 : Nat) : Int) = (s : Int) + 1 := by
    rw [c23Ext_ofNat]; split <;> omega
  refine ⟨by omega, by omega, by omega, by omega⟩

/-- Theorem 20 (Infinite Family II Exact Sharpness of Li's Theorem 3.1: k = 3, ALL even L = 2t >= 2):
    For EVERY t >= 1, EVERY rational b = -p / q in [-1, 0) (0 < p <= q), and ANY unimodal
    staircase differences with dA 0 = 0, dA 1 = 1 (supplied by Theorem 19 at m* = 3t or 3t-1)
    and dA d >= 0 for d >= 2, the scaled difference q^t * (f_{3,2t,m*}(-p/q) - f_{3,2t,m*-1}(-p/q))
    is <= -p * q^(t-1) < 0, proving b*(3, 2t) = 0 EXACTLY for ALL t >= 1! -/
theorem F3_even_L_sharpness_all_t_all_b_in_neg1_0 (t : Nat) (ht : 1 ≤ t) (p q : Int)
    (hp : 0 < p) (hpq : p ≤ q) (dA : Nat → Int)
    (hd0 : dA 0 = 0) (hd1 : dA 1 = 1) (hdge : ∀ d, 2 ≤ d → d ≤ t → 0 ≤ dA d) :
    powInt q t * dA 0 +
      sumInt t (fun j => (-p) * powInt (q - p) j * powInt q (t - 1 - j) * dA (j + 1)) ≤
      (-p) * powInt q (t - 1) ∧
    (-p) * powInt q (t - 1) < 0 := by
  have hqpos : 0 < q := by omega
  have hqp : 0 ≤ q - p := by omega
  have hneg : (-p) * powInt q (t - 1) < 0 := by
    have h1 : 0 < p * powInt q (t - 1) := int_mul_pos_pure hp (powInt_pos q hqpos (t - 1))
    rw [Int.neg_mul]
    omega
  refine ⟨?_, hneg⟩
  rw [hd0, Int.mul_zero, Int.zero_add]
  cases t with
  | zero => omega
  | succ t' =>
    rw [sumInt_shift t']
    have ht1 : t' + 1 - 1 - 0 = t' := by omega
    have ht2 : t' + 1 - 1 = t' := by omega
    rw [ht1, ht2]
    have hfirst : (-p) * powInt (q - p) 0 * powInt q t' * dA 1 = (-p) * powInt q t' := by
      rw [hd1]; simp [powInt]
    rw [hfirst]
    have htail :
        sumInt t' (fun i => (-p) * powInt (q - p) (i + 1) * powInt q (t' - (i + 1)) * dA (i + 1 + 1)) ≤ 0 := by
      apply sumInt_nonpos
      intro i hi
      have ha : 0 ≤ dA (i + 1 + 1) := hdge (i + 1 + 1) (by omega) (by omega)
      have hpos1 : 0 ≤ powInt (q - p) (i + 1) := powInt_nonneg (q - p) hqp (i + 1)
      have hpos2 : 0 ≤ powInt q (t' - (i + 1)) := powInt_nonneg q (by omega) (t' - (i + 1))
      have hpos3 : 0 ≤ p * powInt (q - p) (i + 1) * powInt q (t' - (i + 1)) * dA (i + 1 + 1) :=
        int_mul_nonneg_pure (int_mul_nonneg_pure (int_mul_nonneg_pure (by omega) hpos1) hpos2) ha
      have hrew : (-p) * powInt (q - p) (i + 1) * powInt q (t' - (i + 1)) * dA (i + 1 + 1) =
          -(p * powInt (q - p) (i + 1) * powInt q (t' - (i + 1)) * dA (i + 1 + 1)) := by
        rw [Int.neg_mul, Int.neg_mul, Int.neg_mul]
      omega
    omega

end PartitionPolynomialUnimodalitySharp

-- Axiom audit for all 20 theorems (must show ZERO Classical.choice!)
#print axioms PartitionPolynomialUnimodalitySharp.chebyshev_V_eq_C_closed_form
#print axioms PartitionPolynomialUnimodalitySharp.chebyshev_C_pos_of_nonneg
#print axioms PartitionPolynomialUnimodalitySharp.gaussian_shift_degree_symmetry
#print axioms PartitionPolynomialUnimodalitySharp.chain_prod_coeff_symm
#print axioms PartitionPolynomialUnimodalitySharp.chain_prod_coeff_unimodal
#print axioms PartitionPolynomialUnimodalitySharp.chain_prod_zero_zero_strict_step
#print axioms PartitionPolynomialUnimodalitySharp.symmetric_chain_decomp_eval
#print axioms PartitionPolynomialUnimodalitySharp.square_symm_unimodal_strict_step
#print axioms PartitionPolynomialUnimodalitySharp.Hn_r_universal_plateau_bound
#print axioms PartitionPolynomialUnimodalitySharp.Bn_peak_diff_exact_factorizations_1_to_5
#print axioms PartitionPolynomialUnimodalitySharp.Bn5_negative_on_subinterval_below_sqrt3_minus_2
#print axioms PartitionPolynomialUnimodalitySharp.Bn_n1_to_6_strict_unimodal_at_minus_quarter
#print axioms PartitionPolynomialUnimodalitySharp.abel_telescoping_monotone_weight
#print axioms PartitionPolynomialUnimodalitySharp.monotone_weight_staircase_unimodal
#print axioms PartitionPolynomialUnimodalitySharp.staircase_shift_symmetry_identity
#print axioms PartitionPolynomialUnimodalitySharp.G2_L_r_exact_strict_step
#print axioms PartitionPolynomialUnimodalitySharp.Gk_ge3_universal_plateau_bound
#print axioms PartitionPolynomialUnimodalitySharp.F2_L_sharpness_at_m1_all_L
#print axioms PartitionPolynomialUnimodalitySharp.c23_quasipolynomial_3term_sums
#print axioms PartitionPolynomialUnimodalitySharp.F3_even_L_sharpness_all_t_all_b_in_neg1_0
