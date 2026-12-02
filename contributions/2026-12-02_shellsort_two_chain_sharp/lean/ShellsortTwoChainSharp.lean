/-
  ShellsortTwoChainSharp.lean
  Zero-dependency Lean 4.36.0 formalization for Pang Wei (arXiv:2611.40195),
  "Shellsort on Random Interleavings of Sorted Chains: Optimal Divisibility Tables
  and Unrestricted Bounds".

  14 theorems, 0 sorry, 0 warnings (-DwarningAsError=true), 0 Classical.choice.
-/

set_option maxRecDepth 2000
set_option exponentiation.threshold 512

namespace ShellsortTwoChainSharp

-- ============================================================================
-- Part 1: Exact Algebraic Markov Family h_0 = 1, h_1 = 7, h_{k+2} = 7 h_{k+1} - 2 h_k
-- ============================================================================

def markovH : Nat → Nat
  | 0 => 1
  | 1 => 7
  | k + 2 => 7 * markovH (k + 1) - 2 * markovH k

-- Simultaneous 2-step induction proving oddness and 2 * h(k) + 1 <= h(k+1).
private theorem markov_pair_inv :
    ∀ k : Nat, (markovH k % 2 = 1 ∧ markovH (k + 1) % 2 = 1) ∧ 2 * markovH k + 1 ≤ markovH (k + 1) := by
  intro k
  induction k with
  | zero =>
    exact ⟨⟨by decide, by decide⟩, by decide⟩
  | succ n ih =>
    have ho0 : markovH n % 2 = 1 := ih.1.1
    have ho1 : markovH (n + 1) % 2 = 1 := ih.1.2
    have hgr : 2 * markovH n + 1 ≤ markovH (n + 1) := ih.2
    have hdef : markovH (n + 1 + 1) = 7 * markovH (n + 1) - 2 * markovH n := rfl
    exact ⟨⟨ho1, by omega⟩, by omega⟩

-- Theorem 1: Every term of the Markov family is odd.
theorem markov_recurrence_always_odd (k : Nat) : markovH k % 2 = 1 :=
  (markov_pair_inv k).1.1

-- Theorem 2: Exact recurrence without Nat-subtraction truncation.
theorem markov_recurrence_step_eq (k : Nat) :
    markovH (k + 2) + 2 * markovH k = 7 * markovH (k + 1) := by
  have hgr := (markov_pair_inv k).2
  have hdef : markovH (k + 2) = 7 * markovH (k + 1) - 2 * markovH k := rfl
  omega

-- Single-breakpoint integer c_k = (h(k+1) - 2 h(k) - 1) / 2 (representing level k+1 >= 1)
def markovC (k : Nat) : Nat :=
  (markovH (k + 1) - 2 * markovH k - 1) / 2

-- Theorem 3: Exact single-breakpoint self-mapping c_{k+1} = 2 h(k+1) + c_k
-- and half-width identity (h(k+2) - 1)/2 = 3 h(k+1) + c_k.
theorem markov_breakpoint_self_mapping (k : Nat) :
    markovC (k + 1) = 2 * markovH (k + 1) + markovC k ∧
    (markovH (k + 2) - 1) / 2 = 3 * markovH (k + 1) + markovC k := by
  have hstep : markovH (k + 2) + 2 * markovH k = 7 * markovH (k + 1) := markov_recurrence_step_eq k
  have hstep' : markovH (k + 1 + 1) + 2 * markovH k = 7 * markovH (k + 1) := markov_recurrence_step_eq k
  have ho0 := markov_recurrence_always_odd k
  have ho1 := markov_recurrence_always_odd (k + 1)
  have ho2 : markovH (k + 2) % 2 = 1 := markov_recurrence_always_odd (k + 2)
  have ho2' : markovH (k + 1 + 1) % 2 = 1 := markov_recurrence_always_odd (k + 2)
  have hgr0 := (markov_pair_inv k).2
  have hgr1 : 2 * markovH (k + 1) + 1 ≤ markovH (k + 1 + 1) := (markov_pair_inv (k + 1)).2
  unfold markovC
  exact ⟨by omega, by omega⟩

-- Extended sequence h_{-1} = 0, h_0 = 1, h_1 = 7, ...
def markovHExt : Nat → Nat
  | 0 => 0
  | k + 1 => markovH k

-- Theorem 4: Exact 2x2 integer Markov density evolution (w1, w2) = (h_j, h_j - h_{j-1}).
theorem markov_matrix_eigenvector_recurrence (j : Nat) :
    let w1 := markovH j
    let w2 := markovH j - markovHExt j
    5 * w1 + 2 * w2 = markovH (j + 1) ∧
    4 * w1 + 2 * w2 = markovH (j + 1) - markovHExt (j + 1) := by
  cases j with
  | zero =>
    exact ⟨by decide, by decide⟩
  | succ m =>
    have hstep : markovH (m + 1 + 1) + 2 * markovH m = 7 * markovH (m + 1) := markov_recurrence_step_eq m
    have hgr := (markov_pair_inv m).2
    have hgr2 : 2 * markovH (m + 1) + 1 ≤ markovH (m + 1 + 1) := (markov_pair_inv (m + 1)).2
    dsimp [markovHExt]
    exact ⟨by omega, by omega⟩

-- Theorem 5: Exact step-by-step total mass preservation under the 2x2 Markov transfer matrix.
theorem markov_mass_conservation (w1 w2 k : Nat) :
    w1 * (markovH (k + 2) - 2 * markovH (k + 1)) + w2 * (2 * markovH (k + 1)) =
    (5 * w1 + 2 * w2) * (markovH (k + 1) - 2 * markovH k) +
    (4 * w1 + 2 * w2) * (2 * markovH k) := by
  have hstep := markov_recurrence_step_eq k
  have hgr0 := (markov_pair_inv k).2
  have hgr1 := (markov_pair_inv (k + 1)).2
  have h1 : markovH (k + 2) - 2 * markovH (k + 1) =
            5 * (markovH (k + 1) - 2 * markovH k) + 4 * (2 * markovH k) := by omega
  have h2 : 2 * markovH (k + 1) =
            2 * (markovH (k + 1) - 2 * markovH k) + 2 * (2 * markovH k) := by omega
  rw [h1, h2]
  generalize markovH (k + 1) - 2 * markovH k = a
  generalize 2 * markovH k = b
  simp only [Nat.mul_add, Nat.add_mul]
  have t1 : w1 * (5 * a) = 5 * w1 * a := by rw [← Nat.mul_assoc, Nat.mul_comm w1 5]
  have t2 : w1 * (4 * b) = 4 * w1 * b := by rw [← Nat.mul_assoc, Nat.mul_comm w1 4]
  have t3 : w2 * (2 * a) = 2 * w2 * a := by rw [← Nat.mul_assoc, Nat.mul_comm w2 2]
  have t4 : w2 * (2 * b) = 2 * w2 * b := by rw [← Nat.mul_assoc, Nat.mul_comm w2 2]
  rw [t1, t2, t3, t4]
  omega

-- Exact shift sum S_p from the 2x2 Markov matrix formula
def markovShiftSumAux : Nat → Nat → Nat → Nat → Nat
  | 0, _, _, acc => acc
  | k + 1, w1, w2, acc =>
    let hk := markovHExt (k + 1)
    let hkm := markovHExt k
    let term := (3 * hk - 2 * hkm) * w1 + (3 * hk - hkm) * w2
    markovShiftSumAux k (5 * w1 + 2 * w2) (4 * w1 + 2 * w2) (acc + term)

def markovShiftSum (p : Nat) : Nat :=
  markovShiftSumAux p 1 1 0

-- Direct brute-force centered-remainder block evaluator using Nat only (0 Classical.choice)
-- Represent signed remainder as (isNeg : Bool, mag : Nat)
def stepCenteredNat (isNeg : Bool) (mag : Nat) (h : Nat) : Nat × Bool × Nat :=
  let half := (h - 1) / 2
  let b := (mag + half) / h
  let bh := b * h
  if Nat.ble bh mag then
    (b, isNeg, mag - bh)
  else
    (b, !isNeg, bh - mag)

def evalSingleD : Bool → Nat → List Nat → Nat → Nat
  | _, _, [], acc => acc
  | isNeg, mag, h :: hs, acc =>
    let res := stepCenteredNat isNeg mag h
    evalSingleD res.2.1 res.2.2 hs (acc + res.1)

def directBlockShiftSumAux (H : List Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | d + 1, acc => directBlockShiftSumAux H d (acc + evalSingleD false (d + 1) H 0)

def directBlockShiftSum (B : Nat) (H : List Nat) : Nat :=
  directBlockShiftSumAux H ((B - 1) / 2) 0

-- Theorem 6: Exact shift counts S_1..S_8 + direct brute-force cross-check on p=1,2,3 & paper's 387.
theorem markov_exact_shift_counts_p1_to_p8 :
    markovShiftSum 1 = 6 ∧
    markovShiftSum 2 = 78 ∧
    markovShiftSum 3 = 775 ∧
    markovShiftSum 4 = 6884 ∧
    markovShiftSum 5 = 57461 ∧
    markovShiftSum 6 = 460990 ∧
    markovShiftSum 7 = 3598079 ∧
    markovShiftSum 8 = 27522008 ∧
    directBlockShiftSum 7 [1] = 6 ∧
    directBlockShiftSum 47 [7, 1] = 78 ∧
    directBlockShiftSum 315 [47, 7, 1] = 775 ∧
    directBlockShiftSum 387 [59, 7, 1] = 1027 := by
  decide

-- Theorem 7: Exact integer bridge proving (47; 7, 1) strictly beats divisibility optimum (7; 1).
-- 86 / (47 ln 47) < 13 / (14 ln 7)  <=>  (86*14)/(13*47) < ln(47)/ln(7), bridged by 69/35!
theorem block_47_beats_7_exact_int :
    (86 * 14 * 35 < 13 * 47 * 69) ∧ ((7 : Nat) ^ 69 < 47 ^ 35) := by
  decide

-- Theorem 8: Exact integer bridge proving our 4-step Markov block (2111; 315, 47, 7, 1)
-- strictly beats the paper's 3-step record (387; 59, 7, 1), bridged by 271/211!
theorem block_2111_beats_387_bridge :
    (4 * markovH 4 + markovShiftSum 4 = 15328) ∧
    (7664 * 387 * 211 < 2111 * 1094 * 271) ∧
    ((387 : Nat) ^ 271 < 2111 ^ 211) := by
  decide

-- ============================================================================
-- Part 2: Lasota-Yorke & IBP Core Algebraic Identities
-- ============================================================================

-- Theorem 9: Exact polynomial slack identity proving mu_min(t) >= (t - 1/t) / 8 for all t >= 1.
theorem mu_min_quadratic_slack_identity (K p q : Int)
    (hlo : (2 * K + 1) * q ≤ p) (hhi : p ≤ (2 * K + 3) * q) :
    p * p - q * q ≤ 4 * (K + 1) * q * (p - (K + 1) * q) := by
  have h1 : 0 ≤ p - (2 * K + 1) * q := by omega
  have h2 : 0 ≤ (2 * K + 3) * q - p := by omega
  have hprod : 0 ≤ (p - (2 * K + 1) * q) * ((2 * K + 3) * q - p) :=
    Int.mul_nonneg h1 h2
  have e1 : (p - (2 * K + 1) * q) * ((2 * K + 3) * q - p)
      = p * ((2 * K + 3) * q) - p * p - (2 * K + 1) * q * ((2 * K + 3) * q) + (2 * K + 1) * q * p := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have e2 : p * ((2 * K + 3) * q) + (2 * K + 1) * q * p = 4 * (K + 1) * q * p := by
    have c1 : p * ((2 * K + 3) * q) = (2 * K + 3) * q * p := Int.mul_comm p ((2 * K + 3) * q)
    rw [c1, ← Int.add_mul]
    have c2 : (2 * K + 3) * q + (2 * K + 1) * q = 4 * (K + 1) * q := by
      rw [← Int.add_mul]
      have c3 : (2 * K + 3) + (2 * K + 1) = 4 * (K + 1) := by omega
      rw [c3]
    rw [c2]
  have e3 : (2 * K + 1) * q * ((2 * K + 3) * q) = 4 * (K + 1) * q * ((K + 1) * q) - q * q := by
    have a1 : (2 * K + 1) * q * ((2 * K + 3) * q) = ((2 * K + 1) * (2 * K + 3)) * (q * q) := by
      calc (2 * K + 1) * q * ((2 * K + 3) * q)
          = (2 * K + 1) * (q * ((2 * K + 3) * q)) := Int.mul_assoc _ _ _
        _ = (2 * K + 1) * ((2 * K + 3) * (q * q)) := by
              rw [← Int.mul_assoc q, Int.mul_comm q (2 * K + 3), Int.mul_assoc]
        _ = ((2 * K + 1) * (2 * K + 3)) * (q * q) := (Int.mul_assoc _ _ _).symm
    have a2 : 4 * (K + 1) * q * ((K + 1) * q) = (4 * (K + 1) * (K + 1)) * (q * q) := by
      calc 4 * (K + 1) * q * ((K + 1) * q)
          = 4 * (K + 1) * (q * ((K + 1) * q)) := Int.mul_assoc _ _ _
        _ = 4 * (K + 1) * ((K + 1) * (q * q)) := by
              rw [← Int.mul_assoc q (K + 1) q, Int.mul_comm q (K + 1), Int.mul_assoc (K + 1) q q]
        _ = (4 * (K + 1) * (K + 1)) * (q * q) := (Int.mul_assoc _ _ _).symm
    have a3 : (2 * K + 1) * (2 * K + 3) + 1 = 4 * (K + 1) * (K + 1) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have s1 : 2 * K * (2 * K) = 4 * (K * K) := by
        calc 2 * K * (2 * K) = 2 * (K * (2 * K)) := Int.mul_assoc _ _ _
          _ = 2 * (2 * (K * K)) := by rw [← Int.mul_assoc K 2 K, Int.mul_comm K 2, Int.mul_assoc]
          _ = (2 * 2) * (K * K) := (Int.mul_assoc _ _ _).symm
      have s2 : 4 * (K + 1) * (K + 1) = 4 * (K * K) + 8 * K + 4 := by
        rw [Int.mul_add 4 K 1, Int.add_mul, Int.mul_add, Int.mul_add]
        have s2a : 4 * K * K = 4 * (K * K) := Int.mul_assoc 4 K K
        omega
      omega
    rw [a1, a2]
    have a4 : ((2 * K + 1) * (2 * K + 3) + 1) * (q * q) =
              (2 * K + 1) * (2 * K + 3) * (q * q) + q * q := by
      rw [Int.add_mul, Int.one_mul]
    rw [← a3, a4]
    omega
  have e4 : 4 * (K + 1) * q * (p - (K + 1) * q) =
            4 * (K + 1) * q * p - 4 * (K + 1) * q * ((K + 1) * q) := Int.mul_sub _ _ _
  omega

-- Theorem 10: Exact quadratic bound for IBP sawtooth proof:
-- For 0 <= m1 <= q/8 (scaled: 8*m1 <= q, m1 >= 0), for every x:
-- 64 * q * m1 * x - 16 * q^2 * x^2 <= q^2.
theorem ibp_sawtooth_quadratic_bound (q m1 x : Int) (_hq : 0 ≤ q) (hm0 : 0 ≤ m1) (hm : 8 * m1 ≤ q) :
    64 * q * m1 * x - 16 * q * q * x * x ≤ q * q := by
  have hsq : 0 ≤ (4 * q * x - 8 * m1) * (4 * q * x - 8 * m1) := by
    cases Decidable.em (0 ≤ 4 * q * x - 8 * m1) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hneg : 0 ≤ -(4 * q * x - 8 * m1) := by omega
      have hprod := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at hprod
      exact hprod
  have hsq_exp :
      (4 * q * x - 8 * m1) * (4 * q * x - 8 * m1) =
      16 * q * q * x * x - 64 * q * m1 * x + 64 * m1 * m1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have t1 : 4 * q * x * (4 * q * x) = 16 * q * q * x * x := by
      calc 4 * q * x * (4 * q * x)
          = (4 * q) * (x * ((4 * q) * x)) := Int.mul_assoc (4 * q) x (4 * q * x)
        _ = (4 * q) * ((4 * q) * (x * x)) := by
              rw [← Int.mul_assoc x (4 * q) x, Int.mul_comm x (4 * q), Int.mul_assoc (4 * q) x x]
        _ = ((4 * q) * (4 * q)) * (x * x) := (Int.mul_assoc (4 * q) (4 * q) (x * x)).symm
        _ = (16 * q * q) * (x * x) := by
              have k : (4 * q) * (4 * q) = 16 * q * q := by
                calc (4 * q) * (4 * q) = 4 * (q * (4 * q)) := Int.mul_assoc 4 q (4 * q)
                  _ = 4 * (4 * (q * q)) := by rw [← Int.mul_assoc q 4 q, Int.mul_comm q 4, Int.mul_assoc 4 q q]
                  _ = (4 * 4) * (q * q) := (Int.mul_assoc 4 4 (q * q)).symm
                  _ = 16 * q * q := (Int.mul_assoc 16 q q).symm
              rw [k]
        _ = 16 * q * q * x * x := (Int.mul_assoc (16 * q * q) x x).symm
    have t2 : 4 * q * x * (8 * m1) = 32 * (q * m1 * x) := by
      calc 4 * q * x * (8 * m1)
          = (4 * q) * (x * (8 * m1)) := Int.mul_assoc (4 * q) x (8 * m1)
        _ = (4 * q) * ((8 * m1) * x) := by rw [Int.mul_comm x (8 * m1)]
        _ = ((4 * q) * (8 * m1)) * x := (Int.mul_assoc (4 * q) (8 * m1) x).symm
        _ = (32 * (q * m1)) * x := by
              have k : (4 * q) * (8 * m1) = 32 * (q * m1) := by
                calc (4 * q) * (8 * m1) = 4 * (q * (8 * m1)) := Int.mul_assoc 4 q (8 * m1)
                  _ = 4 * (8 * (q * m1)) := by rw [← Int.mul_assoc q 8 m1, Int.mul_comm q 8, Int.mul_assoc 8 q m1]
                  _ = (4 * 8) * (q * m1) := (Int.mul_assoc 4 8 (q * m1)).symm
              rw [k]
        _ = 32 * (q * m1 * x) := Int.mul_assoc 32 (q * m1) x
    have t3 : 8 * m1 * (4 * q * x) = 32 * (q * m1 * x) := by
      rw [Int.mul_comm (8 * m1) (4 * q * x), t2]
    have t5 : 64 * q * m1 * x = 64 * (q * m1 * x) := by
      rw [Int.mul_assoc 64 q m1, Int.mul_assoc 64 (q * m1) x]
    have t4 : 8 * m1 * (8 * m1) = 64 * m1 * m1 := by
      calc 8 * m1 * (8 * m1) = 8 * (m1 * (8 * m1)) := Int.mul_assoc 8 m1 (8 * m1)
        _ = 8 * (8 * (m1 * m1)) := by rw [← Int.mul_assoc m1 8 m1, Int.mul_comm m1 8, Int.mul_assoc 8 m1 m1]
        _ = (8 * 8) * (m1 * m1) := (Int.mul_assoc 8 8 (m1 * m1)).symm
        _ = 64 * m1 * m1 := (Int.mul_assoc 64 m1 m1).symm
    omega
  have hm_sq : 64 * m1 * m1 ≤ q * q := by
    have hdiff1 : 0 ≤ q - 8 * m1 := by omega
    have hdiff2 : 0 ≤ q + 8 * m1 := by omega
    have hmul := Int.mul_nonneg hdiff1 hdiff2
    have hexp : (q - 8 * m1) * (q + 8 * m1) = q * q - 64 * m1 * m1 := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add]
      have a : q * (8 * m1) = 8 * m1 * q := Int.mul_comm q (8 * m1)
      have b : 8 * m1 * (8 * m1) = 64 * m1 * m1 := by
        calc 8 * m1 * (8 * m1) = 8 * (m1 * (8 * m1)) := Int.mul_assoc 8 m1 (8 * m1)
          _ = 8 * (8 * (m1 * m1)) := by rw [← Int.mul_assoc m1 8 m1, Int.mul_comm m1 8, Int.mul_assoc 8 m1 m1]
          _ = (8 * 8) * (m1 * m1) := (Int.mul_assoc 8 8 (m1 * m1)).symm
          _ = 64 * m1 * m1 := (Int.mul_assoc 64 m1 m1).symm
      rw [a, b]
      omega
    omega
  omega

-- ============================================================================
-- Part 3: Sharp Potential Phi(V) = (7/5) ln(1 + 3V/10) - V/(10V + 3)
-- ============================================================================

-- Theorem 11: Exact Nat polynomial certificate proving Phi'(V) > 0 for all V = p/q >= 0 (q > 0).
theorem phi_derivative_strictly_positive (p q : Nat) (hq : 0 < q) :
    30 * (10 * q + 3 * p) * q < 42 * (10 * p + 3 * q) * (10 * p + 3 * q) := by
  have h1 : 42 * (10 * p + 3 * q) * (10 * p + 3 * q) =
            4200 * (p * p) + 2520 * (p * q) + 378 * (q * q) := by
    simp only [Nat.mul_add, Nat.add_mul]
    have e1 : 42 * (10 * p) * (10 * p) = 4200 * (p * p) := by
      calc 42 * (10 * p) * (10 * p)
          = (42 * 10) * p * (10 * p) := by rw [Nat.mul_assoc 42 10 p]
        _ = 420 * (p * (10 * p)) := Nat.mul_assoc 420 p (10 * p)
        _ = 420 * (10 * (p * p)) := by rw [← Nat.mul_assoc p 10 p, Nat.mul_comm p 10, Nat.mul_assoc]
        _ = 4200 * (p * p) := by rw [← Nat.mul_assoc]
    have e2 : 42 * (10 * p) * (3 * q) = 1260 * (p * q) := by
      calc 42 * (10 * p) * (3 * q)
          = 420 * p * (3 * q) := by rw [← Nat.mul_assoc 42 10 p]
        _ = 420 * (p * (3 * q)) := Nat.mul_assoc _ _ _
        _ = 420 * (3 * (p * q)) := by rw [← Nat.mul_assoc p 3 q, Nat.mul_comm p 3, Nat.mul_assoc]
        _ = 1260 * (p * q) := by rw [← Nat.mul_assoc]
    have e3 : 42 * (3 * q) * (10 * p) = 1260 * (p * q) := by
      calc 42 * (3 * q) * (10 * p)
          = 126 * q * (10 * p) := by rw [← Nat.mul_assoc 42 3 q]
        _ = 126 * (q * (10 * p)) := Nat.mul_assoc _ _ _
        _ = 126 * (10 * (p * q)) := by rw [← Nat.mul_assoc q 10 p, Nat.mul_comm q 10, Nat.mul_assoc, Nat.mul_comm q p]
        _ = 1260 * (p * q) := by rw [← Nat.mul_assoc]
    have e4 : 42 * (3 * q) * (3 * q) = 378 * (q * q) := by
      calc 42 * (3 * q) * (3 * q)
          = 126 * q * (3 * q) := by rw [← Nat.mul_assoc 42 3 q]
        _ = 126 * (q * (3 * q)) := Nat.mul_assoc _ _ _
        _ = 126 * (3 * (q * q)) := by rw [← Nat.mul_assoc q 3 q, Nat.mul_comm q 3, Nat.mul_assoc]
        _ = 378 * (q * q) := by rw [← Nat.mul_assoc]
    omega
  have h2 : 30 * (10 * q + 3 * p) * q = 300 * (q * q) + 90 * (p * q) := by
    simp only [Nat.mul_add, Nat.add_mul]
    have e1 : 30 * (10 * q) * q = 300 * (q * q) := by
      rw [← Nat.mul_assoc 30 10 q, Nat.mul_assoc 300 q q]
    have e2 : 30 * (3 * p) * q = 90 * (p * q) := by
      rw [← Nat.mul_assoc 30 3 p, Nat.mul_assoc 90 p q]
    omega
  have hqq : 0 < q * q := Nat.mul_pos hq hq
  omega

-- Theorem 12: Exact homogeneous Nat cubic certificate proving H'(V) > 0 for all V = 2 + p/q >= 2.
theorem region_a_H_derivative_positive (p q : Nat) (hq : 0 < q) :
    229 * (16 * q + 3 * p) * ((23 * q + 10 * p) * (23 * q + 10 * p)) +
    750 * (16 * q + 3 * p) * (4 * q + p) * q <
    1050 * (4 * q + p) * ((23 * q + 10 * p) * (23 * q + 10 * p)) := by
  have hlin : 1050 * (4 * q + p) = 229 * (16 * q + 3 * p) + (536 * q + 363 * p) := by omega
  have hlhs :
      750 * (16 * q + 3 * p) * (4 * q + p) * q =
      2250 * (p * p * q) + 21000 * (p * q * q) + 48000 * (q * q * q) := by
    have e0 : (16 * q + 3 * p) * (4 * q + p) = 64 * (q * q) + 28 * (p * q) + 3 * (p * p) := by
      simp only [Nat.mul_add, Nat.add_mul]
      have a1 : 16 * q * (4 * q) = 64 * (q * q) := by
        calc 16 * q * (4 * q) = 16 * (q * (4 * q)) := Nat.mul_assoc _ _ _
          _ = 16 * (4 * (q * q)) := by rw [← Nat.mul_assoc q 4 q, Nat.mul_comm q 4, Nat.mul_assoc]
          _ = 64 * (q * q) := by rw [← Nat.mul_assoc]
      have a2 : 16 * q * p = 16 * (p * q) := by rw [Nat.mul_assoc, Nat.mul_comm q p]
      have a3 : 3 * p * (4 * q) = 12 * (p * q) := by
        calc 3 * p * (4 * q) = 3 * (p * (4 * q)) := Nat.mul_assoc _ _ _
          _ = 3 * (4 * (p * q)) := by rw [← Nat.mul_assoc p 4 q, Nat.mul_comm p 4, Nat.mul_assoc]
          _ = 12 * (p * q) := by rw [← Nat.mul_assoc]
      have a4 : 3 * p * p = 3 * (p * p) := Nat.mul_assoc 3 p p
      omega
    rw [Nat.mul_assoc 750, e0]
    simp only [Nat.mul_add, Nat.add_mul]
    have b1 : 750 * (64 * (q * q)) * q = 48000 * (q * q * q) := by
      rw [← Nat.mul_assoc 750 64, Nat.mul_assoc 48000 (q * q) q]
    have b2 : 750 * (28 * (p * q)) * q = 21000 * (p * q * q) := by
      rw [← Nat.mul_assoc 750 28, Nat.mul_assoc 21000 (p * q) q]
    have b3 : 750 * (3 * (p * p)) * q = 2250 * (p * p * q) := by
      rw [← Nat.mul_assoc 750 3, Nat.mul_assoc 2250 (p * p) q]
    omega
  have hrhs :
      (536 * q + 363 * p) * ((23 * q + 10 * p) * (23 * q + 10 * p)) =
      36300 * (p * p * p) + 220580 * (p * p * q) + 438587 * (p * q * q) + 283544 * (q * q * q) := by
    have sq : (23 * q + 10 * p) * (23 * q + 10 * p) = 529 * (q * q) + 460 * (p * q) + 100 * (p * p) := by
      simp only [Nat.mul_add, Nat.add_mul]
      have a1 : 23 * q * (23 * q) = 529 * (q * q) := by
        calc 23 * q * (23 * q) = 23 * (q * (23 * q)) := Nat.mul_assoc _ _ _
          _ = 23 * (23 * (q * q)) := by rw [← Nat.mul_assoc q 23 q, Nat.mul_comm q 23, Nat.mul_assoc]
          _ = 529 * (q * q) := by rw [← Nat.mul_assoc]
      have a2 : 23 * q * (10 * p) = 230 * (p * q) := by
        calc 23 * q * (10 * p) = 23 * (q * (10 * p)) := Nat.mul_assoc _ _ _
          _ = 23 * (10 * (p * q)) := by rw [← Nat.mul_assoc q 10 p, Nat.mul_comm q 10, Nat.mul_assoc, Nat.mul_comm q p]
          _ = 230 * (p * q) := by rw [← Nat.mul_assoc]
      have a3 : 10 * p * (23 * q) = 230 * (p * q) := by
        calc 10 * p * (23 * q) = 10 * (p * (23 * q)) := Nat.mul_assoc _ _ _
          _ = 10 * (23 * (p * q)) := by rw [← Nat.mul_assoc p 23 q, Nat.mul_comm p 23, Nat.mul_assoc]
          _ = 230 * (p * q) := by rw [← Nat.mul_assoc]
      have a4 : 10 * p * (10 * p) = 100 * (p * p) := by
        calc 10 * p * (10 * p) = 10 * (p * (10 * p)) := Nat.mul_assoc _ _ _
          _ = 10 * (10 * (p * p)) := by rw [← Nat.mul_assoc p 10 p, Nat.mul_comm p 10, Nat.mul_assoc]
          _ = 100 * (p * p) := by rw [← Nat.mul_assoc]
      omega
    rw [sq]
    simp only [Nat.mul_add, Nat.add_mul]
    have c1 : 536 * q * (529 * (q * q)) = 283544 * (q * q * q) := by
      calc 536 * q * (529 * (q * q)) = 536 * (q * (529 * (q * q))) := Nat.mul_assoc _ _ _
        _ = 536 * (529 * (q * (q * q))) := by rw [← Nat.mul_assoc q 529, Nat.mul_comm q 529, Nat.mul_assoc]
        _ = 283544 * (q * q * q) := by rw [← Nat.mul_assoc 536 529, ← Nat.mul_assoc q q q]
    have c2 : 536 * q * (460 * (p * q)) = 246560 * (p * q * q) := by
      calc 536 * q * (460 * (p * q)) = 536 * (q * (460 * (p * q))) := Nat.mul_assoc _ _ _
        _ = 536 * (460 * (q * (p * q))) := by rw [← Nat.mul_assoc q 460, Nat.mul_comm q 460, Nat.mul_assoc]
        _ = 246560 * (p * q * q) := by
            rw [← Nat.mul_assoc 536 460, ← Nat.mul_assoc q p q, Nat.mul_comm q p]
    have c3 : 536 * q * (100 * (p * p)) = 53600 * (p * p * q) := by
      calc 536 * q * (100 * (p * p)) = 536 * (q * (100 * (p * p))) := Nat.mul_assoc _ _ _
        _ = 536 * (100 * (q * (p * p))) := by rw [← Nat.mul_assoc q 100, Nat.mul_comm q 100, Nat.mul_assoc]
        _ = 53600 * (p * p * q) := by rw [← Nat.mul_assoc 536 100, Nat.mul_comm q (p * p)]
    have c4 : 363 * p * (529 * (q * q)) = 192027 * (p * q * q) := by
      calc 363 * p * (529 * (q * q)) = 363 * (p * (529 * (q * q))) := Nat.mul_assoc _ _ _
        _ = 363 * (529 * (p * (q * q))) := by rw [← Nat.mul_assoc p 529, Nat.mul_comm p 529, Nat.mul_assoc]
        _ = 192027 * (p * q * q) := by rw [← Nat.mul_assoc 363 529, ← Nat.mul_assoc p q q]
    have c5 : 363 * p * (460 * (p * q)) = 166980 * (p * p * q) := by
      calc 363 * p * (460 * (p * q)) = 363 * (p * (460 * (p * q))) := Nat.mul_assoc _ _ _
        _ = 363 * (460 * (p * (p * q))) := by rw [← Nat.mul_assoc p 460, Nat.mul_comm p 460, Nat.mul_assoc]
        _ = 166980 * (p * p * q) := by rw [← Nat.mul_assoc 363 460, ← Nat.mul_assoc p p q]
    have c6 : 363 * p * (100 * (p * p)) = 36300 * (p * p * p) := by
      calc 363 * p * (100 * (p * p)) = 363 * (p * (100 * (p * p))) := Nat.mul_assoc _ _ _
        _ = 363 * (100 * (p * (p * p))) := by rw [← Nat.mul_assoc p 100, Nat.mul_comm p 100, Nat.mul_assoc]
        _ = 36300 * (p * p * p) := by rw [← Nat.mul_assoc 363 100, ← Nat.mul_assoc p p p]
    omega
  have hq3 : 0 < q * q * q := Nat.mul_pos (Nat.mul_pos hq hq) hq
  rw [hlin, Nat.add_mul (229 * (16 * q + 3 * p)), hlhs, hrhs]
  omega

-- Theorem 13: Exact Region B endpoint ratio bounds for a = 3/10.
theorem region_b_unimodal_endpoint_bounds (p q : Nat) :
    (16 * q + 6 * p ≤ 2 * (10 * q + 3 * p)) ∧
    (10 * q ≤ p → 40 * (13 * q + 3 * p) ≤ 43 * (10 * q + 3 * p)) := by
  exact ⟨by omega, by intro h; omega⟩

-- ============================================================================
-- Part 4: Exact Composite Optimal Quotient Boundary Switch (q=4 vs q=2)
-- ============================================================================

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def absDiff (x y : Nat) : Nat :=
  if x ≤ y then y - x else x - y

def psiNumLoop (a q j : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | k + 1, acc =>
    let t := (a * j) / q
    let term := binom (a - 1) k * (j ^ k) * ((q - j) ^ (a - 1 - k)) * absDiff k t
    psiNumLoop a q j k (acc + term)

def psiNumJLoop (a q : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | j + 1, acc =>
    let s := psiNumLoop a q (j + 1) a 0
    psiNumJLoop a q j (acc + s)

def psiNum (a q : Nat) : Nat :=
  psiNumJLoop a q (q - 1) 0

-- Theorem 14: Exact rational switch between a=45 (q=4 beats q=2) and a=47 (q=2 beats q=4).
theorem composite_q4_vs_q2_boundary_switch :
    (psiNum 45 4 < 2 * (4 ^ 44) + 2 * (2 ^ 44) * psiNum 45 2) ∧
    (2 * (4 ^ 46) + 2 * (2 ^ 46) * psiNum 47 2 < psiNum 47 4) := by
  decide

end ShellsortTwoChainSharp

#print axioms ShellsortTwoChainSharp.markov_recurrence_always_odd
#print axioms ShellsortTwoChainSharp.markov_recurrence_step_eq
#print axioms ShellsortTwoChainSharp.markov_breakpoint_self_mapping
#print axioms ShellsortTwoChainSharp.markov_matrix_eigenvector_recurrence
#print axioms ShellsortTwoChainSharp.markov_mass_conservation
#print axioms ShellsortTwoChainSharp.markov_exact_shift_counts_p1_to_p8
#print axioms ShellsortTwoChainSharp.block_47_beats_7_exact_int
#print axioms ShellsortTwoChainSharp.block_2111_beats_387_bridge
#print axioms ShellsortTwoChainSharp.mu_min_quadratic_slack_identity
#print axioms ShellsortTwoChainSharp.ibp_sawtooth_quadratic_bound
#print axioms ShellsortTwoChainSharp.phi_derivative_strictly_positive
#print axioms ShellsortTwoChainSharp.region_a_H_derivative_positive
#print axioms ShellsortTwoChainSharp.region_b_unimodal_endpoint_bounds
#print axioms ShellsortTwoChainSharp.composite_q4_vs_q2_boundary_switch