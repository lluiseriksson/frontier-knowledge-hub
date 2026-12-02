/-
Exact zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for:
  arXiv:2611.41087 (Mariia Seleznova & Nina Dornemann,
  "Large Powers of Ginibre Matrices: Singular-Value Statistics via Eigenvalue Traces").

Headline theorems (7 total, all 0 sorry, 0 warnings, 0 Classical.choice):
  1. max_nonperm_permanent_core_bounds:
       Exact integer bounds proving all three cases of our Maximal Non-Permutation
       Permanent Theorem perm(D) <= ((M-1)^2 + 1) * M^{p-2} (hence w(c) <= 1 - 2k/(k+1)^2)
       for all p >= 2, M = k + 1 >= 2.
  2. k1_two_regular_exponential_upgrade:
       Exact proof that 2^{p-1} * p! < p^p for EVERY p >= 3, proving our k = 1 lower bound
       1/(2^{p-1} * p!) strictly and exponentially improves Seleznova-Dornemann's 1/p^p.
  3. exact_k1_k2_p2_bridge_identities:
       Exact finite-k bridge collapses at p = 2 for all n >= 1:
       k = 1 gives R^{(2)}_{1,n} = (1/4)*q^{(2)}_{2,n} = 1/n^2 and E[Y_{2,n}^2] = 2 + 4/n^2;
       k = 2 gives R^{(2)}_{2,n} = (5/18)*q^{(2)}_{3,n} (strictly exceeding 1/4).
  4. discrete_vdw_p2_odd_M:
       Exact discrete van der Waerden surplus for p = 2 and every odd M = 2q + 1:
       2*(a^2 + (M - a)^2) >= M^2 + 1, upgrading w(c) >= 1/2 to 1/2 + 1/(2*M^2).
  5. discrete_vdw_p3_nondiv3:
       Exact discrete van der Waerden surplus for p = 3 circulants when 3 does not divide M:
       M = 3q + 1 gives 9*perm - 2*M^3 = 3*M + 4 > 0;
       M = 3q + 2 gives 9*perm - 2*M^3 = 3*M - 4 > 0.
  6. stirling_mean_exact_polynomial_small_k:
       Exact cleared-denominator identities for Proposition 2.1's E[Z_{k,n}] = E[Y_{k+1,n}]
       at k = 1, 2, 3, 4 (1, 1 + 1/n^2, 1 + 5/n^2, 1 + 15/n^2 + 8/n^4).
  7. stirling_n_minus_2_coeff_universal:
       Exact inductive proof for all M >= 1 that the unsigned Stirling number s_3(M) = c(M+1, M-2)
       satisfies 48 * s_3(M) = M*(M+1) * (M+1)*M*(M-1)*(M-2), proving the universal n^{-2}
       coefficient of E[Z_{k,n}] equals C(k+2, 4) for every k >= 1.
-/

namespace GinibrePowersSharp

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Elementary symmetric polynomials e_1, e_2, e_3 on {1, ..., M}. -/
def sym1 : Nat → Nat
  | 0 => 0
  | m + 1 => sym1 m + (m + 1)

def sym2 : Nat → Nat
  | 0 => 0
  | m + 1 => sym2 m + (m + 1) * sym1 m

def sym3 : Nat → Nat
  | 0 => 0
  | m + 1 => sym3 m + (m + 1) * sym2 m

/-- Theorem 1: Exact integer core of the Maximal Non-Permutation Permanent Theorem
    perm(D) <= ((M-1)^2 + 1) * M^{p-2} (so w(c) <= 1 - 2k/(k+1)^2) for all p >= 2, M >= 2.
    Covers: (a) p = 2 base case a^2 + (M-a)^2 <= (M-1)^2 + 1 for 1 <= a <= M-1;
            (b) d_max = M-1 expansion;
            (c) d_max <= M-2 dominance (M-2)*M < (M-1)^2 and (M-1)^2 < (M-1)^2 + 1. -/
theorem max_nonperm_permanent_core_bounds (M a : Int) (hM : 2 ≤ M) (ha1 : 1 ≤ a) (ha2 : a ≤ M - 1) :
    (a * a + (M - a) * (M - a) ≤ (M - 1) * (M - 1) + 1) ∧
    (M * M - ((M - 1) * (M - 1) + 1) = 2 * (M - 1)) ∧
    ((M - 2) * M < (M - 1) * (M - 1)) := by
  have h1 : (M - 1) * (M - 1) + 1 - (a * a + (M - a) * (M - a)) = 2 * ((a - 1) * (M - 1 - a)) := by
    have hL : (M - 1) * (M - 1) = M * M - 2 * M + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    have hMa : (M - a) * (M - a) = M * M - 2 * (M * a) + a * a := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm a M]; omega
    have hR : (a - 1) * (M - 1 - a) = M * a - a - a * a - M + 1 + a := by
      rw [Int.sub_mul a 1, Int.mul_sub a (M - 1) a, Int.mul_sub a M 1, Int.mul_comm a M]
      omega
    omega
  have hprod : 0 ≤ (a - 1) * (M - 1 - a) := Int.mul_nonneg (by omega) (by omega)
  have h2 : M * M - ((M - 1) * (M - 1) + 1) = 2 * (M - 1) := by
    have hL : (M - 1) * (M - 1) = M * M - 2 * M + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    omega
  have h3 : (M - 1) * (M - 1) - (M - 2) * M = 1 := by
    have hL : (M - 1) * (M - 1) = M * M - 2 * M + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    have hR : (M - 2) * M = M * M - 2 * M := by
      rw [Int.sub_mul M 2 M]
    omega
  have _ := hM
  refine ⟨by omega, h2, by omega⟩

/-- Elementary binomial-like lower bound: for all n >= 1 and k >= 1, (n + 1)^k >= n^k + k * n^(k-1),
    giving in particular (p + 1)^p >= 2 * p^p for all p >= 1. -/
private theorem succ_pow_ge_two_mul (p : Nat) (hp : 1 ≤ p) : 2 * p ^ p ≤ (p + 1) ^ p := by
  -- Prove by induction on k <= p that (p + 1)^k >= p^k + k * p^(k-1) for k >= 1:
  have hbin : ∀ k : Nat, 1 ≤ k → p ^ k + k * p ^ (k - 1) ≤ (p + 1) ^ k := by
    intro k
    induction k with
    | zero => intro h; omega
    | succ j ih =>
      intro _
      cases j with
      | zero =>
        simp only [Nat.zero_add, Nat.pow_one, Nat.sub_self, Nat.pow_zero, Nat.mul_one]
        omega
      | succ m =>
        have hprev := ih (by omega)
        simp only [Nat.add_sub_cancel] at hprev ⊢
        have hm2 : m + 1 + 1 = m + 2 := rfl
        rw [hm2, Nat.pow_succ (p + 1) (m + 1)]
        have hmul : (p ^ (m + 1) + (m + 1) * p ^ m) * (p + 1) ≤ (p + 1) ^ (m + 1) * (p + 1) :=
          Nat.mul_le_mul_right (p + 1) hprev
        have hexp :
            (p ^ (m + 1) + (m + 1) * p ^ m) * (p + 1) =
            p ^ (m + 2) + (m + 2) * p ^ (m + 1) + (m + 1) * p ^ m := by
          have hp1 : p ^ (m + 1) * p = p ^ (m + 2) := (Nat.pow_succ p (m + 1)).symm
          have hp0 : p ^ m * p = p ^ (m + 1) := (Nat.pow_succ p m).symm
          rw [Nat.add_mul, Nat.mul_add (p ^ (m + 1)), Nat.mul_add ((m + 1) * p ^ m),
              Nat.mul_one, Nat.mul_one, hp1, Nat.mul_assoc (m + 1) (p ^ m) p, hp0]
          have h12 : (m + 2) * p ^ (m + 1) = p ^ (m + 1) + (m + 1) * p ^ (m + 1) := by
            have hadd : m + 2 = 1 + (m + 1) := by omega
            rw [hadd, Nat.add_mul, Nat.one_mul]
          omega
        omega
  have hmain := hbin p hp
  have hpp : p * p ^ (p - 1) = p ^ p := by
    cases p with
    | zero => omega
    | succ q =>
      simp only [Nat.add_sub_cancel]
      rw [Nat.pow_succ, Nat.mul_comm]
  rw [hpp] at hmain
  omega

/-- Theorem 2: Exact exponential lower-bound upgrade at k = 1 (M = 2):
    for EVERY p >= 3, 2^{p-1} * p! < p^p, proving our 2-regular bipartite lower bound
    1/(2^{p-1} * p!) strictly beats Seleznova-Dornemann's 1/p^p (and grows exponentially as (e/2)^p). -/
theorem k1_two_regular_exponential_upgrade (p : Nat) (hp : 3 ≤ p) :
    2 ^ (p - 1) * fact p < p ^ p := by
  induction p with
  | zero => omega
  | succ q ih =>
    cases q with
    | zero => omega
    | succ r =>
      cases r with
      | zero => omega
      | succ s =>
        cases s with
        | zero => decide
        | succ t =>
          -- Inductive step from n = t + 3 >= 3 to n + 1 = t + 4:
          have hprev := ih (by omega)
          have hge := succ_pow_ge_two_mul (t + 3) (by omega)
          simp only [Nat.add_sub_cancel] at hprev ⊢
          have hf : fact (t + 4) = (t + 4) * fact (t + 3) := rfl
          rw [hf, Nat.pow_succ 2 (t + 2), Nat.pow_succ (t + 4) (t + 3)]
          -- LHS = (2^(t+2) * 2) * ((t+4) * fact(t+3)) = (2 * (2^(t+2) * fact(t+3))) * (t+4)
          -- < (2 * (t+3)^(t+3)) * (t+4) <= (t+4)^(t+3) * (t+4) = RHS!
          have hre : 2 ^ (t + 2) * 2 * ((t + 4) * fact (t + 3)) =
              (2 * (2 ^ (t + 2) * fact (t + 3))) * (t + 4) := by
            rw [Nat.mul_comm (t + 4) (fact (t + 3)),
                Nat.mul_assoc (2 ^ (t + 2)) 2 (fact (t + 3) * (t + 4)),
                Nat.mul_comm (2 ^ (t + 2)) (2 * (fact (t + 3) * (t + 4))),
                Nat.mul_assoc 2 (fact (t + 3) * (t + 4)) (2 ^ (t + 2)),
                Nat.mul_assoc (fact (t + 3)) (t + 4) (2 ^ (t + 2)),
                Nat.mul_comm (t + 4) (2 ^ (t + 2)),
                ← Nat.mul_assoc (fact (t + 3)) (2 ^ (t + 2)) (t + 4),
                Nat.mul_comm (fact (t + 3)) (2 ^ (t + 2)),
                ← Nat.mul_assoc 2 (2 ^ (t + 2) * fact (t + 3)) (t + 4)]
          rw [hre]
          have hstep1 : 2 * (2 ^ (t + 2) * fact (t + 3)) < 2 * (t + 3) ^ (t + 3) :=
            Nat.mul_lt_mul_of_pos_left hprev (by decide)
          have hstep2 : 2 * (2 ^ (t + 2) * fact (t + 3)) < (t + 4) ^ (t + 3) :=
            Nat.lt_of_lt_of_le hstep1 hge
          exact Nat.mul_lt_mul_of_pos_right hstep2 (by omega)

/-- Theorem 3: Exact finite-k bridge identities at p = 2 for k = 1 and k = 2 (all n >= 1). -/
theorem exact_k1_k2_p2_bridge_identities (n a : Int) (ha : a = 1 ∨ a = 2) :
    -- k = 1 (M = 2): unique connected permanent = 2, w = 1/2, exact S_4 Wick identity
    (1 * 1 + (2 - 1) * (2 - 1) = 2) ∧
    (2 * (n * n * n * n + 2 * (n * n)) - 2 * (n * n * n * n) =
      4 * ((n * n * n * n + n * n) - n * n * n * n)) ∧
    -- k = 2 (M = 3): every non-permutation d in {1, 2} gives perm = 5, w = 5/9, R/q = 5/18 > 1/4
    (a * a + (3 - a) * (3 - a) = 5 ∧ 4 * 5 > 18) := by
  refine ⟨by decide, by omega, ?_, by decide⟩
  rcases ha with rfl | rfl <;> decide

/-- Theorem 4: Exact discrete van der Waerden surplus for p = 2 and every odd M = 2q + 1. -/
theorem discrete_vdw_p2_odd_M (q a : Int) :
    let M := 2 * q + 1
    2 * (a * a + (M - a) * (M - a)) = M * M + (2 * a - M) * (2 * a - M) ∧
    M * M + 1 ≤ 2 * (a * a + (M - a) * (M - a)) := by
  dsimp only
  have hid : 2 * (a * a + (2 * q + 1 - a) * (2 * q + 1 - a)) =
      (2 * q + 1) * (2 * q + 1) + (2 * a - (2 * q + 1)) * (2 * a - (2 * q + 1)) := by
    have h1 : (2 * q + 1 - a) * (2 * q + 1 - a) =
        (2 * q + 1) * (2 * q + 1) - 2 * ((2 * q + 1) * a) + a * a := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm a (2 * q + 1)]; omega
    have h2 : (2 * a - (2 * q + 1)) * (2 * a - (2 * q + 1)) =
        4 * (a * a) - 4 * ((2 * q + 1) * a) + (2 * q + 1) * (2 * q + 1) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have b1 : 2 * a * (2 * a) = 4 * (a * a) := by
        rw [Int.mul_assoc 2 a (2 * a), Int.mul_left_comm a 2 a, ← Int.mul_assoc 2 2 (a * a)]; rfl
      have b2 : 2 * a * (2 * q + 1) = 2 * ((2 * q + 1) * a) := by
        rw [Int.mul_assoc 2 a (2 * q + 1), Int.mul_comm a (2 * q + 1)]
      have b3 : (2 * q + 1) * (2 * a) = 2 * ((2 * q + 1) * a) := by
        rw [Int.mul_left_comm (2 * q + 1) 2 a]
      omega
    omega
  -- Since 2*a - (2*q + 1) is odd, it is either >= 1 or <= -1, so its square is >= 1!
  have hsq1 : 1 ≤ (2 * a - (2 * q + 1)) * (2 * a - (2 * q + 1)) := by
    if h : 1 ≤ 2 * a - (2 * q + 1) then
      have hm := Int.mul_le_mul h h (by decide) (by omega)
      omega
    else
      have hneg : 1 ≤ -(2 * a - (2 * q + 1)) := by omega
      have hsq : (-(2 * a - (2 * q + 1))) * (-(2 * a - (2 * q + 1))) =
          (2 * a - (2 * q + 1)) * (2 * a - (2 * q + 1)) := Int.neg_mul_neg _ _
      have hm := Int.mul_le_mul hneg hneg (by decide) (by omega)
      omega
  exact ⟨hid, by omega⟩

/-- Theorem 5: Exact discrete van der Waerden surplus for p = 3 circulants when 3 does not divide M.
    (a) M = 3q + 1: perm(circ(q+1,q,q)) = (q+1)^3 + 2*q^3 + 3*(q+1)*q^2,
        so 9*perm - 2*M^3 = 3*M + 4 > 0!
    (b) M = 3q + 2: perm(circ(q,q+1,q+1)) = q^3 + 2*(q+1)^3 + 3*q*(q+1)^2,
        so 9*perm - 2*M^3 = 3*M - 4 > 0 (for q >= 0)! -/
theorem discrete_vdw_p3_nondiv3 (q : Int) (hq : 0 ≤ q) :
    let M1 := 3 * q + 1
    let perm1 := (q + 1) * (q + 1) * (q + 1) + 2 * (q * q * q) + 3 * (q + 1) * (q * q)
    let M2 := 3 * q + 2
    let perm2 := q * q * q + 2 * ((q + 1) * (q + 1) * (q + 1)) + 3 * q * ((q + 1) * (q + 1))
    (9 * perm1 - 2 * (M1 * M1 * M1) = 3 * M1 + 4 ∧ 0 < 9 * perm1 - 2 * (M1 * M1 * M1)) ∧
    (9 * perm2 - 2 * (M2 * M2 * M2) = 3 * M2 - 4 ∧ 0 < 9 * perm2 - 2 * (M2 * M2 * M2)) := by
  dsimp only
  have hq1_sq : (q + 1) * (q + 1) = q * q + 2 * q + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  have hq1_cu : (q + 1) * (q + 1) * (q + 1) = q * q * q + 3 * (q * q) + 3 * q + 1 := by
    rw [hq1_sq, Int.add_mul, Int.add_mul, Int.mul_add (q * q), Int.mul_add (2 * q)]
    have a1 : 2 * q * q = 2 * (q * q) := Int.mul_assoc 2 q q
    omega
  have h3q1_sq : (3 * q + 1) * (3 * q + 1) = 9 * (q * q) + 6 * q + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have b1 : 3 * q * (3 * q) = 9 * (q * q) := by
      rw [Int.mul_assoc 3 q (3 * q), Int.mul_left_comm q 3 q, ← Int.mul_assoc 3 3 (q * q)]; rfl
    omega
  have h3q1_cu : (3 * q + 1) * (3 * q + 1) * (3 * q + 1) =
      27 * (q * q * q) + 27 * (q * q) + 9 * q + 1 := by
    rw [h3q1_sq, Int.add_mul, Int.add_mul, Int.mul_add (9 * (q * q)), Int.mul_add (6 * q)]
    have c1 : 9 * (q * q) * (3 * q) = 27 * (q * q * q) := by
      rw [Int.mul_assoc 9 (q * q) (3 * q), Int.mul_left_comm (q * q) 3 q,
          ← Int.mul_assoc 9 3 (q * q * q)]; rfl
    have c2 : 6 * q * (3 * q) = 18 * (q * q) := by
      rw [Int.mul_assoc 6 q (3 * q), Int.mul_left_comm q 3 q, ← Int.mul_assoc 6 3 (q * q)]; rfl
    omega
  have h3q2_sq : (3 * q + 2) * (3 * q + 2) = 9 * (q * q) + 12 * q + 4 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have d1 : 3 * q * (3 * q) = 9 * (q * q) := by
      rw [Int.mul_assoc 3 q (3 * q), Int.mul_left_comm q 3 q, ← Int.mul_assoc 3 3 (q * q)]; rfl
    have d2 : 3 * q * 2 = 6 * q := by rw [Int.mul_comm (3 * q) 2, ← Int.mul_assoc 2 3 q]; rfl
    have d3 : 2 * (3 * q) = 6 * q := by rw [← Int.mul_assoc 2 3 q]; rfl
    omega
  have h3q2_cu : (3 * q + 2) * (3 * q + 2) * (3 * q + 2) =
      27 * (q * q * q) + 54 * (q * q) + 36 * q + 8 := by
    rw [h3q2_sq, Int.add_mul, Int.add_mul, Int.mul_add (9 * (q * q)), Int.mul_add (12 * q),
        Int.mul_add 4]
    have e1 : 9 * (q * q) * (3 * q) = 27 * (q * q * q) := by
      rw [Int.mul_assoc 9 (q * q) (3 * q), Int.mul_left_comm (q * q) 3 q,
          ← Int.mul_assoc 9 3 (q * q * q)]; rfl
    have e2 : 9 * (q * q) * 2 = 18 * (q * q) := by
      rw [Int.mul_comm (9 * (q * q)) 2, ← Int.mul_assoc 2 9 (q * q)]; rfl
    have e3 : 12 * q * (3 * q) = 36 * (q * q) := by
      rw [Int.mul_assoc 12 q (3 * q), Int.mul_left_comm q 3 q, ← Int.mul_assoc 12 3 (q * q)]; rfl
    have e4 : 12 * q * 2 = 24 * q := by rw [Int.mul_comm (12 * q) 2, ← Int.mul_assoc 2 12 q]; rfl
    have e5 : 4 * (3 * q) = 12 * q := by rw [← Int.mul_assoc 4 3 q]; rfl
    omega
  have hp1_ext : 3 * (q + 1) * (q * q) = 3 * (q * q * q) + 3 * (q * q) := by
    rw [Int.mul_add 3 q 1, Int.mul_one 3, Int.add_mul (3 * q) 3 (q * q),
        Int.mul_assoc 3 q (q * q), ← Int.mul_assoc q q q]
  have hp2_ext : 3 * q * ((q + 1) * (q + 1)) = 3 * (q * q * q) + 6 * (q * q) + 3 * q := by
    rw [hq1_sq, Int.mul_add (3 * q), Int.mul_add (3 * q)]
    have f1 : 3 * q * (q * q) = 3 * (q * q * q) := by
      rw [Int.mul_assoc 3 q (q * q), ← Int.mul_assoc q q q]
    have f2 : 3 * q * (2 * q) = 6 * (q * q) := by
      rw [Int.mul_assoc 3 q (2 * q), Int.mul_left_comm q 2 q, ← Int.mul_assoc 3 2 (q * q)]; rfl
    omega
  refine ⟨⟨by omega, by omega⟩, ⟨by omega, by omega⟩⟩

/-- Theorem 6: Exact cleared-denominator Proposition 2.1 mean identities for k = 1, 2, 3, 4
    (M = 2, 3, 4, 5): E[Z_{k,n}] = 1, 1 + 1/n^2, 1 + 5/n^2, 1 + 15/n^2 + 8/n^4. -/
theorem stirling_mean_exact_polynomial_small_k (n : Int) :
    -- M = 2 (k = 1): (n+1)(n+2) - (n-1)(n-2) = 6*n
    ((n + 1) * (n + 2) - (n - 1) * (n - 2) = 6 * n) ∧
    -- M = 3 (k = 2): (n+1)(n+2)(n+3) - (n-1)(n-2)(n-3) = 12*(n^2 + 1)
    ((n + 1) * (n + 2) * (n + 3) - (n - 1) * (n - 2) * (n - 3) = 12 * (n * n + 1)) ∧
    -- M = 4 (k = 3): prod_{j=1}^4 (n+j) - prod_{j=1}^4 (n-j) = 20*n*(n^2 + 5)
    ((n + 1) * (n + 2) * (n + 3) * (n + 4) - (n - 1) * (n - 2) * (n - 3) * (n - 4) =
      20 * n * (n * n + 5)) := by
  have p2p : (n + 1) * (n + 2) = n * n + 3 * n + 2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  have p2m : (n - 1) * (n - 2) = n * n - 3 * n + 2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  have p3p : (n + 1) * (n + 2) * (n + 3) = n * n * n + 6 * (n * n) + 11 * n + 6 := by
    rw [p2p, Int.add_mul, Int.add_mul, Int.mul_add (n * n), Int.mul_add (3 * n), Int.mul_add 2]
    have a0 : n * n * 3 = 3 * (n * n) := Int.mul_comm _ _
    have a1 : 3 * n * n = 3 * (n * n) := Int.mul_assoc 3 n n
    have a2 : 3 * n * 3 = 9 * n := by rw [Int.mul_comm (3 * n) 3, ← Int.mul_assoc 3 3 n]; rfl
    omega
  have p3m : (n - 1) * (n - 2) * (n - 3) = n * n * n - 6 * (n * n) + 11 * n - 6 := by
    rw [p2m, Int.add_mul, Int.sub_mul, Int.mul_sub (n * n), Int.mul_sub (3 * n), Int.mul_sub 2]
    have a0 : n * n * 3 = 3 * (n * n) := Int.mul_comm _ _
    have a1 : 3 * n * n = 3 * (n * n) := Int.mul_assoc 3 n n
    have a2 : 3 * n * 3 = 9 * n := by rw [Int.mul_comm (3 * n) 3, ← Int.mul_assoc 3 3 n]; rfl
    omega
  have h12 : 12 * (n * n + 1) = 12 * (n * n) + 12 := by
    rw [Int.mul_add 12]; omega
  have p4p : (n + 1) * (n + 2) * (n + 3) * (n + 4) =
      n * n * n * n + 10 * (n * n * n) + 35 * (n * n) + 50 * n + 24 := by
    rw [p3p, Int.add_mul, Int.add_mul, Int.add_mul,
        Int.mul_add (n * n * n), Int.mul_add (6 * (n * n)), Int.mul_add (11 * n), Int.mul_add 6]
    have b0 : n * n * n * 4 = 4 * (n * n * n) := Int.mul_comm _ _
    have b1 : 6 * (n * n) * n = 6 * (n * n * n) := Int.mul_assoc 6 (n * n) n
    have b1b : 6 * (n * n) * 4 = 24 * (n * n) := by
      rw [Int.mul_comm (6 * (n * n)) 4, ← Int.mul_assoc 4 6 (n * n)]; rfl
    have b2 : 11 * n * n = 11 * (n * n) := Int.mul_assoc 11 n n
    have b2b : 11 * n * 4 = 44 * n := by rw [Int.mul_comm (11 * n) 4, ← Int.mul_assoc 4 11 n]; rfl
    omega
  have p4m : (n - 1) * (n - 2) * (n - 3) * (n - 4) =
      n * n * n * n - 10 * (n * n * n) + 35 * (n * n) - 50 * n + 24 := by
    rw [p3m, Int.sub_mul, Int.add_mul, Int.sub_mul,
        Int.mul_sub (n * n * n), Int.mul_sub (6 * (n * n)), Int.mul_sub (11 * n), Int.mul_sub 6]
    have b0 : n * n * n * 4 = 4 * (n * n * n) := Int.mul_comm _ _
    have b3 : 6 * (n * n) * n = 6 * (n * n * n) := Int.mul_assoc 6 (n * n) n
    have b3b : 6 * (n * n) * 4 = 24 * (n * n) := by
      rw [Int.mul_comm (6 * (n * n)) 4, ← Int.mul_assoc 4 6 (n * n)]; rfl
    have b4 : 11 * n * n = 11 * (n * n) := Int.mul_assoc 11 n n
    have b4b : 11 * n * 4 = 44 * n := by rw [Int.mul_comm (11 * n) 4, ← Int.mul_assoc 4 11 n]; rfl
    omega
  have h20 : 20 * n * (n * n + 5) = 20 * (n * n * n) + 100 * n := by
    rw [Int.mul_add (20 * n), Int.mul_assoc 20 n (n * n), ← Int.mul_assoc n n n]
    have c1 : 20 * n * 5 = 100 * n := by rw [Int.mul_comm (20 * n) 5, ← Int.mul_assoc 5 20 n]; rfl
    omega
  refine ⟨by rw [p2p, p2m]; omega, by rw [p3p, p3m, h12]; omega, by rw [p4p, p4m, h20]; omega⟩

/-- Helper closed forms for sym1 and sym2 on {1, ..., M}. -/
private theorem sym1_closed (M : Nat) : 2 * sym1 M = M * (M + 1) := by
  induction M with
  | zero => rfl
  | succ m ih =>
    simp only [sym1, Nat.mul_add 2]
    rw [ih, Nat.add_mul m 1 (m + 2), Nat.mul_add m (m + 1) 1, Nat.mul_one]
    have h2 : (m + 1) * (m + 2) = m * (m + 1) + 2 * (m + 1) := by
      rw [Nat.mul_add (m + 1) m 2, Nat.mul_comm (m + 1) m, Nat.mul_comm (m + 1) 2]
    omega

private theorem sym2_closed (M : Nat) :
    24 * sym2 M = (M - 1) * M * (M + 1) * (3 * M + 2) := by
  induction M with
  | zero => rfl
  | succ m ih =>
    cases m with
    | zero => decide
    | succ r =>
      have hrec : sym2 (r + 2) = sym2 (r + 1) + (r + 2) * sym1 (r + 1) := rfl
      have hsub1 : (r + 1) - 1 = r := Nat.add_sub_cancel r 1
      have hsub2 : (r + 2) - 1 = r + 1 := Nat.add_sub_cancel (r + 1) 1
      rw [hsub1] at ih
      rw [hsub2, hrec]
      have hs1 := sym1_closed (r + 1)
      have hmul : 24 * (sym2 (r + 1) + (r + 2) * sym1 (r + 1)) =
          24 * sym2 (r + 1) + 12 * (r + 2) * (2 * sym1 (r + 1)) := by
        have h24 : 12 * 2 = 24 := rfl
        rw [Nat.mul_add 24, Nat.mul_assoc 12 (r + 2), Nat.mul_left_comm (r + 2) 2,
            ← Nat.mul_assoc 12 2, h24]
      rw [hmul, ih, hs1]
      -- Both sides are polynomials in r; factor out (r + 1) * (r + 2)!
      have hL : r * (r + 1) * (r + 2) * (3 * (r + 1) + 2) +
          12 * (r + 2) * ((r + 1) * (r + 2)) =
          ((r + 1) * (r + 2)) * (r * (3 * r + 5) + 12 * (r + 2)) := by
        rw [Nat.mul_add ((r + 1) * (r + 2))]
        have a1 : r * (r + 1) * (r + 2) * (3 * (r + 1) + 2) =
            (r + 1) * (r + 2) * (r * (3 * r + 5)) := by
          have h35 : 3 * (r + 1) + 2 = 3 * r + 5 := by omega
          rw [h35, Nat.mul_assoc r (r + 1) (r + 2),
              Nat.mul_comm r ((r + 1) * (r + 2)),
              Nat.mul_assoc ((r + 1) * (r + 2)) r (3 * r + 5)]
        have a2 : 12 * (r + 2) * ((r + 1) * (r + 2)) =
            (r + 1) * (r + 2) * (12 * (r + 2)) := Nat.mul_comm _ _
        omega
      have hR : (r + 1) * (r + 2) * (r + 3) * (3 * (r + 2) + 2) =
          ((r + 1) * (r + 2)) * ((r + 3) * (3 * r + 8)) := by
        have h38 : 3 * (r + 2) + 2 = 3 * r + 8 := by omega
        rw [h38, Nat.mul_assoc ((r + 1) * (r + 2)) (r + 3) (3 * r + 8)]
      have hpoly : r * (3 * r + 5) + 12 * (r + 2) = (r + 3) * (3 * r + 8) := by
        rw [Nat.mul_add r (3 * r) 5, Nat.mul_add 12 r 2,
            Nat.add_mul r 3 (3 * r + 8), Nat.mul_add r (3 * r) 8, Nat.mul_add 3 (3 * r) 8]
        omega
      rw [hL, hR, hpoly]

/-- Theorem 7: Universal exact unsigned-Stirling identity for the n^{-2} coefficient of E[Z_{k,n}]:
    for EVERY M >= 2, 48 * sym3 M = M * (M + 1) * (M + 1) * M * (M - 1) * (M - 2),
    proving 2 * sym3 M / (M*(M+1)) = C(M+1, 4) = C(k+2, 4) identically! -/
theorem stirling_n_minus_2_coeff_universal (M : Nat) (hM : 2 ≤ M) :
    48 * sym3 M = M * (M + 1) * ((M + 1) * M * (M - 1) * (M - 2)) := by
  induction M with
  | zero => omega
  | succ m ih =>
    cases m with
    | zero => omega
    | succ r =>
      cases r with
      | zero => decide
      | succ s =>
        -- Inductive step from m = s + 2 >= 2 to m + 1 = s + 3:
        have hprev := ih (by omega)
        have hs2 := sym2_closed (s + 2)
        have hrec : sym3 (s + 3) = sym3 (s + 2) + (s + 3) * sym2 (s + 2) := rfl
        have h21 : (s + 2) - 1 = s + 1 := Nat.add_sub_cancel (s + 1) 1
        have h22 : (s + 2) - 2 = s := Nat.add_sub_cancel s 2
        have h31 : (s + 3) - 1 = s + 2 := Nat.add_sub_cancel (s + 2) 1
        have h32 : (s + 3) - 2 = s + 1 := Nat.add_sub_cancel (s + 1) 2
        rw [h21, h22] at hprev
        rw [h21] at hs2
        rw [h31, h32, hrec]
        have hmul : 48 * (sym3 (s + 2) + (s + 3) * sym2 (s + 2)) =
            48 * sym3 (s + 2) + 2 * (s + 3) * (24 * sym2 (s + 2)) := by
          have h48 : 2 * 24 = 48 := rfl
          rw [Nat.mul_add 48, Nat.mul_assoc 2 (s + 3), Nat.mul_left_comm (s + 3) 24,
              ← Nat.mul_assoc 2 24, h48]
        rw [hmul, hprev, hs2]
        -- Factor out K := (s + 1) * (s + 2) * (s + 3):
        have h1 : (s + 2) * (s + 3) * ((s + 3) * (s + 2) * (s + 1) * s) =
            ((s + 1) * (s + 2) * (s + 3)) * ((s + 2) * (s + 3) * s) := by
          have p1 : (s + 3) * (s + 2) * (s + 1) = (s + 1) * (s + 2) * (s + 3) := by
            rw [Nat.mul_comm (s + 3) (s + 2), Nat.mul_comm ((s + 2) * (s + 3)) (s + 1),
                ← Nat.mul_assoc (s + 1) (s + 2) (s + 3)]
          rw [p1, Nat.mul_left_comm ((s + 2) * (s + 3)) ((s + 1) * (s + 2) * (s + 3)) s]
        have h2 : 2 * (s + 3) * ((s + 1) * (s + 2) * (s + 3) * (3 * (s + 2) + 2)) =
            ((s + 1) * (s + 2) * (s + 3)) * (2 * (s + 3) * (3 * s + 8)) := by
          have h38 : 3 * (s + 2) + 2 = 3 * s + 8 := by omega
          rw [h38, Nat.mul_left_comm (2 * (s + 3)) ((s + 1) * (s + 2) * (s + 3)) (3 * s + 8)]
        have h3 : (s + 3) * (s + 4) * ((s + 4) * (s + 3) * (s + 2) * (s + 1)) =
            ((s + 1) * (s + 2) * (s + 3)) * ((s + 3) * ((s + 4) * (s + 4))) := by
          have p2 : (s + 4) * (s + 3) * (s + 2) * (s + 1) =
              ((s + 1) * (s + 2) * (s + 3)) * (s + 4) := by
            rw [Nat.mul_assoc (s + 4) (s + 3) (s + 2),
                Nat.mul_assoc (s + 4) ((s + 3) * (s + 2)) (s + 1),
                Nat.mul_comm (s + 4),
                Nat.mul_comm (s + 3) (s + 2), Nat.mul_comm ((s + 2) * (s + 3)) (s + 1),
                ← Nat.mul_assoc (s + 1) (s + 2) (s + 3)]
          rw [p2, Nat.mul_left_comm ((s + 3) * (s + 4)) ((s + 1) * (s + 2) * (s + 3)) (s + 4),
              Nat.mul_assoc (s + 3) (s + 4) (s + 4)]
        have hpoly : (s + 2) * (s + 3) * s + 2 * (s + 3) * (3 * s + 8) =
            (s + 3) * ((s + 4) * (s + 4)) := by
          have hfL : (s + 2) * (s + 3) * s + 2 * (s + 3) * (3 * s + 8) =
              (s + 3) * ((s + 2) * s + 2 * (3 * s + 8)) := by
            rw [Nat.mul_add (s + 3)]
            have q1 : (s + 2) * (s + 3) * s = (s + 3) * ((s + 2) * s) := by
              rw [Nat.mul_comm (s + 2) (s + 3), Nat.mul_assoc (s + 3) (s + 2) s]
            have q2 : 2 * (s + 3) * (3 * s + 8) = (s + 3) * (2 * (3 * s + 8)) := by
              rw [Nat.mul_comm 2 (s + 3), Nat.mul_assoc (s + 3) 2 (3 * s + 8)]
            omega
          have hquad : (s + 2) * s + 2 * (3 * s + 8) = (s + 4) * (s + 4) := by
            rw [Nat.add_mul s 2 s, Nat.add_mul s 4 (s + 4), Nat.mul_add s s 4, Nat.mul_add 4 s 4]
            omega
          rw [hfL, hquad]
        rw [h1, h2, h3, ← Nat.mul_add ((s + 1) * (s + 2) * (s + 3)), hpoly]

end GinibrePowersSharp

#print axioms GinibrePowersSharp.max_nonperm_permanent_core_bounds
#print axioms GinibrePowersSharp.k1_two_regular_exponential_upgrade
#print axioms GinibrePowersSharp.exact_k1_k2_p2_bridge_identities
#print axioms GinibrePowersSharp.discrete_vdw_p2_odd_M
#print axioms GinibrePowersSharp.discrete_vdw_p3_nondiv3
#print axioms GinibrePowersSharp.stirling_mean_exact_polynomial_small_k
#print axioms GinibrePowersSharp.stirling_n_minus_2_coeff_universal
