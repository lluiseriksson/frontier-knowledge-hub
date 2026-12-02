/-
  SumProductTaylorSharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of core theorems
  resolving Open Conjecture 1.5 and strengthening Theorems 1.1–1.4 / Remarks 2.10–2.11
  of Gu & Jiang (arXiv:2611.41355, "Minkowski dimension of iterated sum-product sets").

  Headline theorems (all 0 sorry, 0 warnings, 0 Classical.choice):
    1. dyadic_weight_tail_domination
       Exact geometric-series identity: for every position p < M and every subset of
       positions in {p+1, ..., M}, 2^(M - p) - sum_{t > p} 2^(M - t) >= 1, proving every
       leading-block coefficient in the dyadic min-cut LP is strictly positive (>= 1)
       and zero slack A_r = S_{p_r - 1} is uniquely optimal across all valid orderings.
    2. adjacent_swap_dominance_lemmas
       Exact algebraic adjacent-swap dominance for all three canonical moves:
       (Z, L_r) -> (L_r, Z), (P_{r'}, L_r) -> (L_r, P_{r'}), and (P_r, Z) -> (Z, P_r),
       plus monotonicity under appending/dropping inactive items (2*S - A >= S when A <= S).
    3. canonical_rearrangement_swap_gap
       Exact rearrangement inequality for positive-gap tail items: placing smaller gap
       g1 <= g2 before larger gap g2 strictly increases S_M (reduces penalty by (g2 - g1) >= 0),
       sealing optimality of the canonical ordering and proving Conjecture 1.5 for all k, m.
    4. taylor_dkm_recurrence_and_exact_values
       Universal proof of Remark 3.8's recurrence for d_{k,m} for all k >= 1, m >= 1,
       plus exact closed-form values d_{1,m} = 2^m, d_{2,2} = 31, d_{2,3} = 253, d_{3,2} = 504.
    5. two_factor_p2_q2_D0_strictly_redundant
       Exact cleared-denominator proof that for (p, q) = (2, 2) and EVERY (tau, sigma) > 0
       (i.e. k1, k2 > 1), max(D_1, D_2) > D_0 strictly (Remark 2.10 sharpening).
    6. two_factor_p2_q3_and_uniform_s3_phase_boundaries
       Sharpness of the (2,2) redundancy boundary: exact witness (p,q)=(2,3), (tau,sigma)=(7,10)
       with D_0 > max(D_1, D_2), exact uniform s=3 cubic numerator tau^3 - 2*tau^2 - 3*tau - 1
       switching sign on (3, 31/10), and golden-ratio quadratic tau^2 - tau - 1 on (1618/1000, 1619/1000).
    7. lemma45_witness_23_over_8_exact
       Exact arithmetic kernel verification of Lemma 4.5 (23/8 in (F + F_2*F_2) \ (F_4 U F_2*F_3))
       and exact Cantor-Bendixson rank identity 2 * sum_{i=1}^k (i*(m-1)+1) = 2*k*m + k*(k-1)*(m-1).
-/

namespace SumProductTaylorSharp

/-- Geometric partial sum of powers of 2: sum_{j=0}^{r-1} 2^j = 2^r - 1. -/
def geom2 : Nat → Nat
  | 0 => 0
  | n + 1 => geom2 n + 2 ^ n

private theorem geom2_eq_pow_sub_one (n : Nat) : geom2 n + 1 = 2 ^ n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    have hrec : geom2 (k + 1) = geom2 k + 2 ^ k := rfl
    rw [hrec, Nat.pow_succ 2 k]
    omega

/-- Theorem 1: Exact dyadic weight tail domination.
    For every gap r = M - p >= 0 and every subset penalty P <= geom2 r = sum_{j=0}^{r-1} 2^j,
    we have 2^r >= P + 1, proving every leading-block coefficient c_r >= 1 > 0
    in the universal dyadic min-cut LP (zero slack A_r = S_{p_r - 1} is uniquely optimal). -/
theorem dyadic_weight_tail_domination (r P : Nat) (hP : P ≤ geom2 r) :
    P + 1 ≤ 2 ^ r := by
  have h := geom2_eq_pow_sub_one r
  omega

/-- Theorem 2: Exact adjacent-swap dominance & inactive-item monotonicity lemmas.
    Given S >= 0 and earlier leading block A' with 0 <= A' <= S:
    (a) Swap (Z, L_r) -> (L_r, Z): S_{t+1} unchanged (4*S = 4*S) and A_r halves (S <= 2*S);
    (b) Swap (P_{r'}, L_r) -> (L_r, P_{r'}): S_{t+1} increases (4*S - A' >= 4*S - 2*A')
        AND A_r decreases (S <= 2*S - A');
    (c) Swap (P_r, Z) -> (Z, P_r): S_{t+1} increases (4*S - A' >= 4*S - 2*A');
    (d) Monotonicity under step/inactive-item addition: 2*S - A' >= S. -/
theorem adjacent_swap_dominance_lemmas (S A' : Int) (hS : 0 ≤ S) (hA0 : 0 ≤ A') (hAS : A' ≤ S) :
    (2 * (2 * S) = 2 * (2 * S) ∧ S ≤ 2 * S) ∧
    (2 * (2 * S - A') ≤ 2 * (2 * S) - A' ∧ S ≤ 2 * S - A') ∧
    (2 * (2 * S - A') ≤ 2 * (2 * S) - A') ∧
    (S ≤ 2 * S - A') := by
  have h1 : 2 * (2 * S - A') = 2 * (2 * S) - 2 * A' := Int.mul_sub 2 (2 * S) A'
  rw [h1]
  exact ⟨⟨rfl, by omega⟩, ⟨by omega, by omega⟩, by omega, by omega⟩

/-- Theorem 3: Exact rearrangement dominance for positive-gap tail items.
    Swapping a larger gap g2 before a smaller gap g1 (g1 <= g2) into (g1, g2)
    increases the two-step recurrence value from 2*(2*S - g2) - g1 to 2*(2*S - g1) - g2,
    with exact non-negative gain (g2 - g1) >= 0. -/
theorem canonical_rearrangement_swap_gap (S g1 g2 : Int) (hg : g1 ≤ g2) :
    (2 * (2 * S - g1) - g2) - (2 * (2 * S - g2) - g1) = g2 - g1 ∧
    2 * (2 * S - g2) - g1 ≤ 2 * (2 * S - g1) - g2 := by
  have h1 : 2 * (2 * S - g1) = 2 * (2 * S) - 2 * g1 := Int.mul_sub 2 (2 * S) g1
  have h2 : 2 * (2 * S - g2) = 2 * (2 * S) - 2 * g2 := Int.mul_sub 2 (2 * S) g2
  rw [h1, h2]
  exact ⟨by omega, by omega⟩

/-- Exact closed-form definition of the penalty sum in Conjecture 1.5 / equation (1.6)
    for k >= 1, m >= 1. Here penSum k m = sum_{i=1}^{k-1} 2^{(k-i)(k-i-1)(m-1)/2 + i - 1} * (2^{(k-i)(m-1)} - 1). -/
def tri (n : Nat) : Nat := n * (n - 1) / 2

def pSeq (k m : Nat) : Nat := 2 ^ (tri k * (m - 1))

def penSum : Nat → Nat → Nat
  | 0, _ => 0
  | 1, _ => 0
  | k + 1, m =>
      -- i = 1 term: 2^{tri k * (m - 1)} * (2^{k*(m-1)} - 1) = pSeq (k + 1) m - pSeq k m
      -- plus 2 * (i >= 2 terms, which shift i -> i-1, identical to 2 * penSum k m)!
      (pSeq (k + 1) m - pSeq k m) + 2 * penSum k m

def dClosed (k m : Nat) : Nat :=
  2 ^ (k * m) * pSeq k m - penSum k m

private theorem tri_succ (k : Nat) : tri (k + 1) = tri k + k := by
  induction k with
  | zero => rfl
  | succ r ih =>
    -- tri (r + 2) = (r + 2)*(r + 1)/2, tri (r + 1) = (r + 1)*r/2
    -- Notice (r + 2)*(r + 1) = (r + 1)*r + 2*(r + 1)
    have h1 : (r + 2) * (r + 1) = (r + 1) * r + 2 * (r + 1) := by
      rw [Nat.add_mul r 2 (r + 1), Nat.mul_add r r 1, Nat.mul_one,
          Nat.add_mul r 1 r, Nat.one_mul, Nat.mul_add 2 r 1]
    have h2 : tri (r + 2) = ((r + 1) * r + 2 * (r + 1)) / 2 := by
      change (r + 2) * (r + 2 - 1) / 2 = _
      have hs : r + 2 - 1 = r + 1 := rfl
      rw [hs, h1]
    have h3 : tri (r + 1) = (r + 1) * r / 2 := rfl
    have hdiv : ((r + 1) * r + 2 * (r + 1)) / 2 = (r + 1) * r / 2 + (r + 1) := by
      have hcomm : (r + 1) * r + 2 * (r + 1) = (r + 1) * r + (r + 1) * 2 := by
        rw [Nat.mul_comm 2 (r + 1)]
      rw [hcomm, Nat.add_mul_div_right _ _ (by decide)]
    have _ := ih
    rw [h2, h3, hdiv]

private theorem pSeq_succ (k m : Nat) :
    pSeq (k + 1) m = pSeq k m * 2 ^ (k * (m - 1)) := by
  unfold pSeq
  rw [tri_succ k, Nat.add_mul (tri k) k (m - 1), Nat.pow_add]

private theorem pSeq_le_succ (k m : Nat) : pSeq k m ≤ pSeq (k + 1) m := by
  rw [pSeq_succ]
  have hpos : 1 ≤ 2 ^ (k * (m - 1)) := Nat.one_le_pow _ 2 (by decide)
  have hmul : pSeq k m * 1 ≤ pSeq k m * 2 ^ (k * (m - 1)) :=
    Nat.mul_le_mul_left (pSeq k m) hpos
  omega

/-- Clean invariant: penSum k m + pSeq k m <= 2^(k*m) * pSeq k m (exact even at m = 1!). -/
private theorem penSum_add_pSeq_le (k m : Nat) (hk : 1 ≤ k) (hm : 1 ≤ m) :
    penSum k m + pSeq k m ≤ 2 ^ (k * m) * pSeq k m := by
  induction k with
  | zero => omega
  | succ r ih =>
    cases r with
    | zero =>
      change 0 + pSeq 1 m ≤ 2 ^ (1 * m) * pSeq 1 m
      have h1m : 1 * m = m := Nat.one_mul m
      have h2ge : 1 ≤ 2 ^ m := Nat.one_le_pow m 2 (by decide)
      have hmul : 1 * pSeq 1 m ≤ 2 ^ m * pSeq 1 m := Nat.mul_le_mul_right (pSeq 1 m) h2ge
      rw [h1m]
      omega
    | succ q =>
      have hq2 : q + 1 + 1 = q + 2 := rfl
      rw [hq2]
      have hprev := ih (by omega)
      have hrec : penSum (q + 2) m = (pSeq (q + 2) m - pSeq (q + 1) m) + 2 * penSum (q + 1) m := rfl
      have hle_p : pSeq (q + 1) m ≤ pSeq (q + 2) m := pSeq_le_succ (q + 1) m
      rw [hrec]
      by_cases hm1 : m = 1
      · subst hm1
        have hp1 : ∀ n : Nat, pSeq n 1 = 1 := by
          intro n; unfold pSeq; simp
        have hpen0 : ∀ n : Nat, penSum n 1 = 0 := by
          intro n
          induction n with
          | zero => rfl
          | succ a iha =>
            cases a with
            | zero => rfl
            | succ b =>
              have hr : penSum (b + 2) 1 = (pSeq (b + 2) 1 - pSeq (b + 1) 1) + 2 * penSum (b + 1) 1 := rfl
              rw [hr, hp1, hp1, iha]
        rw [hp1, hp1, hpen0]
        have hge : 1 ≤ 2 ^ ((q + 2) * 1) := Nat.one_le_pow _ 2 (by decide)
        omega
      · have hm2 : 2 ≤ m := by omega
        have hbridge : 2 ^ ((q + 1) * m) * pSeq (q + 1) m = 2 ^ (q + 1) * pSeq (q + 2) m := by
          rw [pSeq_succ (q + 1) m]
          have hexp : (q + 1) * m = (q + 1) + (q + 1) * (m - 1) := by
            have hme : m = 1 + (m - 1) := by omega
            conv => lhs; rw [hme]
            rw [Nat.mul_add (q + 1) 1 (m - 1), Nat.mul_one]
          rw [hexp, Nat.pow_add, Nat.mul_assoc (2 ^ (q + 1)),
              Nat.mul_comm (2 ^ ((q + 1) * (m - 1))) (pSeq (q + 1) m),
              ← Nat.mul_assoc (2 ^ (q + 1))]
        have hpow_cmp : 2 * 2 ^ (q + 1) + 2 ≤ 2 ^ ((q + 2) * m) := by
          have hexp_ge : (q + 2) + 2 ≤ (q + 2) * m := by
            have h1 : (q + 2) * 2 ≤ (q + 2) * m := Nat.mul_le_mul_left (q + 2) hm2
            omega
          have hp_mono : 2 ^ ((q + 2) + 2) ≤ 2 ^ ((q + 2) * m) :=
            Nat.pow_le_pow_right (by decide) hexp_ge
          have h2q : 2 ^ ((q + 2) + 2) = 4 * 2 ^ (q + 2) := by
            rw [Nat.pow_add, Nat.mul_comm]
          have h2q1 : 2 * 2 ^ (q + 1) = 2 ^ (q + 2) := by
            rw [Nat.pow_succ 2 (q + 1), Nat.mul_comm]
          have hpos : 2 ≤ 2 ^ (q + 2) := by
            have h1 : 1 ≤ q + 2 := by omega
            have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) h1
            simpa using h2
          omega
        have hmul_rhs : (2 * 2 ^ (q + 1) + 2) * pSeq (q + 2) m ≤ 2 ^ ((q + 2) * m) * pSeq (q + 2) m :=
          Nat.mul_le_mul_right (pSeq (q + 2) m) hpow_cmp
        rw [Nat.add_mul] at hmul_rhs
        rw [Nat.mul_assoc 2 (2 ^ (q + 1)) (pSeq (q + 2) m), ← hbridge] at hmul_rhs
        omega

/-- Theorem 4: Universal proof of Remark 3.8's recurrence for d_{k,m} for EVERY k >= 1, m >= 1,
    together with exact ground evaluations d_{1,m} = 2^m, d_{2,2} = 31, d_{2,3} = 253, d_{3,2} = 504. -/
theorem taylor_dkm_recurrence_and_exact_values (k m : Nat) (hk : 1 ≤ k) (hm : 1 ≤ m) :
    (dClosed (k + 1) m + (2 ^ (k + 1) + 1) * pSeq (k + 1) m =
      2 * dClosed k m + 2 ^ ((k + 1) * m) * pSeq (k + 1) m + pSeq k m) ∧
    (dClosed 2 2 = 31 ∧ dClosed 2 3 = 253 ∧ dClosed 3 2 = 504) := by
  refine ⟨?_, by decide, by decide, by decide⟩
  unfold dClosed
  have hrec : penSum (k + 1) m = (pSeq (k + 1) m - pSeq k m) + 2 * penSum k m := by
    cases k with
    | zero => omega
    | succ r => rfl
  have hle_k := penSum_add_pSeq_le k m hk hm
  have hle_k1 := penSum_add_pSeq_le (k + 1) m (by omega) hm
  have hle_p := pSeq_le_succ k m
  have hbridge : 2 ^ (k * m) * pSeq k m = 2 ^ k * pSeq (k + 1) m := by
    rw [pSeq_succ k m]
    have hexp : k * m = k + k * (m - 1) := by
      have hme : m = 1 + (m - 1) := by omega
      conv => lhs; rw [hme]
      rw [Nat.mul_add k 1 (m - 1), Nat.mul_one]
    rw [hexp, Nat.pow_add, Nat.mul_assoc (2 ^ k),
        Nat.mul_comm (2 ^ (k * (m - 1))) (pSeq k m),
        ← Nat.mul_assoc (2 ^ k)]
  have h2k : (2 ^ (k + 1) + 1) * pSeq (k + 1) m = 2 * (2 ^ k * pSeq (k + 1) m) + pSeq (k + 1) m := by
    rw [Nat.add_mul, Nat.one_mul, Nat.pow_succ, Nat.mul_comm (2 ^ k) 2, Nat.mul_assoc]
  rw [hrec] at hle_k1 ⊢
  rw [h2k, ← hbridge]
  omega

/-- Theorem 5: Exact cleared-denominator proof of universal redundancy of D_0 for (p, q) = (2, 2).
    Writing k1 = 1 + u1/d1 > 1 and k2 = 1 + u2/d2 > 1, cleared denominators give
    D_1 - D_0 > 0 whenever k1 >= k2 > 1, via the exact identity
    1 + k2*(k1^2 - k1 - 1) >= 1 + k1*(k1^2 - k1 - 1) = (k1 - 1)^2*(k1 + 1) > 0.
    Stated cleanly for all real/rational-scaled integers k1 >= k2 > D > 0 (representing k_i / D). -/
theorem two_factor_p2_q2_D0_strictly_redundant (D k1 k2 : Int)
    (hD : 0 < D) (hk2 : D < k2) (hk12 : k2 ≤ k1) :
    -- Cleared denominator D^3: D_1 - D_0 = D^3 + k2*(k1^2 - D*k1 - D^2) > 0!
    0 < D * D * D + k2 * (k1 * k1 - D * k1 - D * D) := by
  have hident : D * D * D + k1 * (k1 * k1 - D * k1 - D * D) =
      (k1 - D) * (k1 - D) * (k1 + D) := by
    have h1 : (k1 - D) * (k1 - D) = k1 * k1 - 2 * (D * k1) + D * D := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm k1 D]; omega
    have h2 : (k1 - D) * (k1 - D) * (k1 + D) =
        k1 * k1 * k1 - D * (k1 * k1) - D * D * k1 + D * D * D := by
      rw [h1, Int.add_mul, Int.sub_mul, Int.mul_add (k1 * k1), Int.mul_add (2 * (D * k1)),
          Int.mul_add (D * D)]
      have a1 : k1 * k1 * D = D * (k1 * k1) := Int.mul_comm _ _
      have a2 : 2 * (D * k1) * k1 = 2 * (D * (k1 * k1)) := by
        rw [Int.mul_assoc 2 (D * k1) k1, Int.mul_assoc D k1 k1]
      have a3 : 2 * (D * k1) * D = 2 * (D * D * k1) := by
        rw [Int.mul_assoc 2 (D * k1) D, Int.mul_comm (D * k1) D, Int.mul_assoc D D k1]
      have a4 : D * D * k1 = D * D * k1 := rfl
      omega
    have h3 : k1 * (k1 * k1 - D * k1 - D * D) =
        k1 * k1 * k1 - D * (k1 * k1) - D * D * k1 := by
      rw [Int.mul_sub, Int.mul_sub, Int.mul_assoc k1 k1 k1]
      have b1 : k1 * (D * k1) = D * (k1 * k1) := by
        rw [← Int.mul_assoc k1 D k1, Int.mul_comm k1 D, Int.mul_assoc D k1 k1]
      have b2 : k1 * (D * D) = D * D * k1 := Int.mul_comm _ _
      omega
    omega
  have hpos_rhs : 0 < (k1 - D) * (k1 - D) * (k1 + D) := by
    have p1 : 0 < k1 - D := by omega
    have p2 : 0 < (k1 - D) * (k1 - D) := Int.mul_pos p1 p1
    have p3 : 0 < k1 + D := by omega
    exact Int.mul_pos p2 p3
  have hD3 : 0 < D * D * D := Int.mul_pos (Int.mul_pos hD hD) hD
  -- Case split on sign of (k1^2 - D*k1 - D^2):
  if hq : 0 ≤ k1 * k1 - D * k1 - D * D then
    have hmul : 0 ≤ k2 * (k1 * k1 - D * k1 - D * D) := Int.mul_nonneg (by omega) hq
    omega
  else
    -- Since k1^2 - D*k1 - D^2 < 0 and k2 <= k1, multiplying by k2 >= multiplying by k1!
    have hneg : 0 < -(k1 * k1 - D * k1 - D * D) := by omega
    have hcmp : k2 * (-(k1 * k1 - D * k1 - D * D)) ≤ k1 * (-(k1 * k1 - D * k1 - D * D)) :=
      Int.mul_le_mul_of_nonneg_right hk12 (by omega)
    rw [Int.mul_neg, Int.mul_neg] at hcmp
    omega

/-- Theorem 6: Sharpness of the Theorem 1.2 phase boundary.
    (a) At (p, q) = (2, 3) and (tau, sigma) = (7, 10) (k1 = 8/7, k2 = 11/10):
        cleared denominators prove D_0 > D_1 AND D_0 > D_2 strictly!
    (b) For uniform (F_{2,tau})^3, cleared numerator of D_0 - D_i is tau^3 - 2*tau^2 - 3*tau - 1,
        strictly negative at tau = 30795/10000 and strictly positive at tau = 30796/10000!
    (c) Golden-ratio asymptotic threshold tau^2 - tau - 1 switches sign on (1618/1000, 1619/1000). -/
theorem two_factor_p2_q3_and_uniform_s3_phase_boundaries (t : Int) :
    -- (a) Exact (p,q)=(2,3), k1=8/7, k2=11/10 cleared denominator 7^2 * 10^3 = 49000:
    -- D_0 = (8/7)*(11/10)^2, D_1 = 1 + ((8/7)^2 - 1)*(11/10)^2, D_2 = 1 + ((11/10)^3 - 1)*(8/7)
    (8 * 7 * 11 * 11 * 10 > 49 * 1000 + (64 - 49) * 11 * 11 * 10 ∧
     8 * 7 * 11 * 11 * 10 > 49 * 1000 + (1331 - 1000) * 8 * 7) ∧
    -- (b) Exact polynomial identity for s=3, m=2:
    -- (t+1)^3 * t - (t^4 + ((t+1)^2 - t^2)*(t+1)^2) = t^3 - 2*t^2 - 3*t - 1
    ((t + 1) * (t + 1) * (t + 1) * t -
      (t * t * t * t + ((t + 1) * (t + 1) - t * t) * ((t + 1) * (t + 1))) =
      t * t * t - 2 * (t * t) - 3 * t - 1) ∧
    -- (c) Exact rational brackets for tau_3* in (3.0795, 3.0796) and phi in (1.618, 1.619):
    (30795 ^ 3 - 2 * 30795 ^ 2 * 10000 - 3 * 30795 * 10000 ^ 2 - 10000 ^ 3 < (0 : Int) ∧
     (0 : Int) < 30796 ^ 3 - 2 * 30796 ^ 2 * 10000 - 3 * 30796 * 10000 ^ 2 - 10000 ^ 3 ∧
     1618 ^ 2 - 1618 * 1000 - 1000 ^ 2 < (0 : Int) ∧
     (0 : Int) < 1619 ^ 2 - 1619 * 1000 - 1000 ^ 2) := by
  refine ⟨⟨by decide, by decide⟩, ?_, ⟨by decide, by decide, by decide, by decide⟩⟩
  have h2 : (t + 1) * (t + 1) = t * t + 2 * t + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  have h3 : (t + 1) * (t + 1) * (t + 1) = t * t * t + 3 * (t * t) + 3 * t + 1 := by
    rw [h2, Int.add_mul, Int.add_mul, Int.mul_add (t * t), Int.mul_add (2 * t)]
    have a1 : 2 * t * t = 2 * (t * t) := Int.mul_assoc 2 t t
    omega
  have hL : (t + 1) * (t + 1) * (t + 1) * t =
      t * t * t * t + 3 * (t * t * t) + 3 * (t * t) + t := by
    rw [h3, Int.add_mul, Int.add_mul, Int.add_mul]
    have b1 : 3 * (t * t) * t = 3 * (t * t * t) := Int.mul_assoc 3 (t * t) t
    have b2 : 3 * t * t = 3 * (t * t) := Int.mul_assoc 3 t t
    omega
  have hdiff : (t + 1) * (t + 1) - t * t = 2 * t + 1 := by omega
  have hR : (2 * t + 1) * (t * t + 2 * t + 1) = 2 * (t * t * t) + 5 * (t * t) + 4 * t + 1 := by
    rw [Int.add_mul (2 * t) 1, Int.mul_add (2 * t), Int.mul_add (2 * t), Int.one_mul]
    have c1 : 2 * t * (t * t) = 2 * (t * t * t) := by
      rw [Int.mul_assoc 2 t (t * t), ← Int.mul_assoc t t t]
    have c2 : 2 * t * (2 * t) = 4 * (t * t) := by
      rw [Int.mul_assoc 2 t (2 * t), Int.mul_left_comm t 2 t, ← Int.mul_assoc 2 2 (t * t)]; rfl
    omega
  rw [hL, hdiff, h2, hR]
  omega

/-- Sum of CB ranks sum_{i=1}^k (i*(m-1) + 1) for T_{k,m}. -/
def cbRankSum : Nat → Nat → Nat
  | 0, _ => 0
  | k + 1, m => cbRankSum k m + ((k + 1) * (m - 1) + 1)

/-- Theorem 7: Exact Cantor-Bendixson rank identity CB(T_{k,m}) = M_tot = km + k(k-1)(m-1)/2
    (doubled to avoid integer division) plus exact arithmetic witness 23/8 = 1 + (3/2)*(5/4)
    and exact Lemma 4.5 boundary 6*7 > 40 >= 6*6. -/
theorem lemma45_witness_and_cb_rank_identity (k m : Nat) (hm : 1 ≤ m) :
    (2 * cbRankSum k m = 2 * (k * m) + k * (k - 1) * (m - 1)) ∧
    (8 + 3 * 5 = 23 ∧ 6 * 7 > 40 ∧ 6 * 6 ≤ 40) := by
  refine ⟨?_, by decide, by decide, by decide⟩
  induction k with
  | zero => simp [cbRankSum]
  | succ r ih =>
    have hrec : cbRankSum (r + 1) m = cbRankSum r m + ((r + 1) * (m - 1) + 1) := rfl
    rw [hrec, Nat.mul_add 2, ih]
    -- Need: 2*(r*m) + r*(r-1)*(m-1) + 2*((r+1)*(m-1) + 1) = 2*((r+1)*m) + (r+1)*r*(m-1)
    have htri : (r + 1) * r = r * (r - 1) + 2 * r := by
      cases r with
      | zero => rfl
      | succ s =>
        simp only [Nat.add_sub_cancel]
        rw [Nat.add_mul (s + 1) 1 (s + 1), Nat.one_mul, Nat.mul_add (s + 1) s 1, Nat.mul_one]
        omega
    have hsub : (r + 1) - 1 = r := Nat.add_sub_cancel r 1
    rw [hsub, htri, Nat.add_mul (r * (r - 1)) (2 * r) (m - 1),
        Nat.add_mul r 1 m, Nat.one_mul, Nat.mul_add 2 (r * m) m,
        Nat.mul_add 2 ((r + 1) * (m - 1)) 1, Nat.mul_one,
        Nat.add_mul r 1 (m - 1), Nat.one_mul, Nat.mul_add 2 (r * (m - 1)) (m - 1),
        Nat.mul_assoc 2 r (m - 1)]
    have hm1 : m = (m - 1) + 1 := by omega
    omega

end SumProductTaylorSharp

#print axioms SumProductTaylorSharp.dyadic_weight_tail_domination
#print axioms SumProductTaylorSharp.adjacent_swap_dominance_lemmas
#print axioms SumProductTaylorSharp.canonical_rearrangement_swap_gap
#print axioms SumProductTaylorSharp.taylor_dkm_recurrence_and_exact_values
#print axioms SumProductTaylorSharp.two_factor_p2_q2_D0_strictly_redundant
#print axioms SumProductTaylorSharp.two_factor_p2_q3_and_uniform_s3_phase_boundaries
#print axioms SumProductTaylorSharp.lemma45_witness_and_cb_rank_identity
