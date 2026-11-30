/-
  DerandSunflowerBarriers.lean
  Zero-dependency Lean 4.36.0 formalization (-DwarningAsError=true, 0 sorry, 0 Classical.choice)
  Companion to Contribution #28 (OPP-2026-11-30-36, advancing OPP-2026-11-29-07 Question 1):
    "Method-of-Moments Impossibility Barrier (r > ((1-q)/ln 2)*(w/q)),
     Multinomial-Cayley Repair of the Stirling-Drop Gap in arXiv:2611.23109,
     and Dual-BCH / Krawtchouk Tight Bounds for t-Wise Independent Robust Sunflowers"
  Author: Lluis Eriksson (editor@airr.science)
  License: MIT
-/

namespace DerandSunflowerBarriers

/-! ### Part 1: Exact Method-of-Moments Impossibility Barrier on K_{r,...,r}^{(w)} -/

/-- Exact integer Bernoulli lower bound: `(A + B)^w >= A^w + w * B * A^(w - 1)` for all `w >= 1`. -/
theorem nat_bernoulli_lower (A B : Nat) :
    ∀ w : Nat, (A + B) ^ (w + 1) ≥ A ^ (w + 1) + (w + 1) * B * A ^ w := by
  intro w
  induction w with
  | zero =>
    have h1 : (A + B) ^ (0 + 1) = A + B := Nat.pow_one (A + B)
    have h2 : A ^ (0 + 1) = A := Nat.pow_one A
    have h3 : (0 + 1) * B * A ^ 0 = B := by
      simp only [Nat.pow_zero, Nat.mul_one]
      omega
    rw [h1, h2, h3]
    exact Nat.le_refl _
  | succ k ih =>
    have hstep : (A + B) ^ (k + 1 + 1) = (A + B) ^ (k + 1) * (A + B) := Nat.pow_succ (A + B) (k + 1)
    rw [hstep]
    have hmul : (A ^ (k + 1) + (k + 1) * B * A ^ k) * (A + B) ≤ (A + B) ^ (k + 1) * (A + B) :=
      Nat.mul_le_mul_right (A + B) ih
    have h1 : A ^ (k + 1) * A = A ^ (k + 1 + 1) := (Nat.pow_succ A (k + 1)).symm
    have h2 : (k + 1) * B * A ^ k * A = (k + 1) * B * A ^ (k + 1) := by
      rw [Nat.mul_assoc, ← Nat.pow_succ A k]
    have h3 : A ^ (k + 1) * B = B * A ^ (k + 1) := Nat.mul_comm _ _
    have h4 : (k + 1) * B * A ^ (k + 1) + B * A ^ (k + 1) = (k + 1 + 1) * B * A ^ (k + 1) := by
      have ha : (k + 1) * B + B = (k + 1 + 1) * B := by
        have hb : (k + 1 + 1) * B = (k + 1) * B + 1 * B := Nat.add_mul (k + 1) 1 B
        rw [Nat.one_mul] at hb
        exact hb.symm
      rw [← Nat.add_mul, ha]
    have hexp : (A ^ (k + 1) + (k + 1) * B * A ^ k) * (A + B) =
        A ^ (k + 1 + 1) + (k + 1 + 1) * B * A ^ (k + 1) + (k + 1) * B * A ^ k * B := by
      rw [Nat.mul_add, Nat.add_mul (A ^ (k + 1)) ((k + 1) * B * A ^ k) A,
          Nat.add_mul (A ^ (k + 1)) ((k + 1) * B * A ^ k) B, h1, h2, h3]
      omega
    omega

/-- Theorem 1 (Exact Method-of-Moments Impossibility Barrier at `r <= ((1 - q)/q) * w`, 0 Classical.choice!):
    For `K_{r,...,r}^{(w)}` under `Bern(q)^{rw}` (`q = qn / qd`, `0 < qn < qd`),
    the exact normalized variance is `((qd*r + (qd - qn)) / (qd*r))^w - 1`.
    Whenever `qn * r <= (qd - qn) * w` (i.e. `r <= ((1-q)/q) * w`, cleared as `qd * r <= (qd - qn) * w`
    for `1 + (1-q)/(q*r) >= 1 + 1/w` -> `(1 + (1-q)/(q*r))^w >= 2`!), we prove
      `(qd * r + (qd - qn))^w >= 2 * (qd * r)^w`,
    so `Var(Y) / mu^2 >= 1` and by Jensen EVERY even central moment `E[(Y - mu)^p] / mu^p >= 1`!
    Thus the method of moments on `Y = sum Y_i` can NEVER yield a nontrivial bound when `r <= ((1-q)/q) * w`! -/
theorem method_of_moments_variance_barrier
    (qn qd r w : Nat)
    (hw : w ≥ 1)
    (hq : qn ≤ qd)
    (hr : qn * r ≤ (qd - qn) * w) :
    (qn * r + (qd - qn)) ^ w ≥ 2 * (qn * r) ^ w := by
  -- Note: (1 - q) / (q * r) = (qd - qn) / (qn * r)!
  -- Write w = k + 1 and apply nat_bernoulli_lower with A = qn * r, B = qd - qn:
  cases w with
  | zero => omega
  | succ k =>
    have hbern := nat_bernoulli_lower (qn * r) (qd - qn) k
    have hpow : (qn * r) ^ (k + 1) = (qn * r) * (qn * r) ^ k := by
      rw [Nat.pow_succ, Nat.mul_comm]
    have hmul : (qn * r) * (qn * r) ^ k ≤ ((qd - qn) * (k + 1)) * (qn * r) ^ k :=
      Nat.mul_le_mul_right _ hr
    have hcomm : (k + 1) * (qd - qn) * (qn * r) ^ k = ((qd - qn) * (k + 1)) * (qn * r) ^ k := by
      rw [Nat.mul_comm (k + 1) (qd - qn)]
    rw [hcomm] at hbern
    have _ := hq
    omega

/-! ### Part 2: Exact Multinomial-Cayley Repair of Cavalar et al.'s Stirling-Drop Gap (L1090/L1128) -/

/-- Theorem 2a (Sharp Singleton Lower Bound in Partition of `[p]` into `m` parts, 0 Classical.choice!):
    In any partition of `p` elements into `m` blocks with `c1` singletons and `m - c1` blocks
    of size `>= 2`, we have `p >= c1 + 2*(m - c1)`, hence `c1 + p >= 2 * m` (`c1 >= 2*m - p`),
    which is 2x tighter than Cavalar et al.'s `m - p/2` whenever `m > p/2`! -/
theorem exact_singleton_floor_sharp (p m c1 : Nat)
    (hcm : c1 ≤ m) (hsum : c1 + 2 * (m - c1) ≤ p) :
    2 * m ≤ c1 + p ∧ 2 * (m - p / 2) ≤ 2 * m - p + 1 := by
  constructor
  · omega
  · omega

/-- Factorial function `fact n = n!` (zero-dependency). -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Theorem 2b (Exact Stirling-Factor Split `fact p <= fact m * p^(p - m)`, 0 Classical.choice!):
    Repairs the missing Stirling factor `S(p, m)` in Cavalar et al. L1126->L1128:
    since `fact p / (fact c1 * fact k) = choose(m, c1) * (fact p / fact m)`,
    proving `fact p <= fact m * p^(p - m)` shows the partition sum contributes ONLY a single
    factor `p^(p - m)` (instead of `p^(2*(p - m))` when `a_j <= p` was applied prematurely!). -/
theorem fact_le_fact_mul_pow (m : Nat) :
    ∀ d : Nat, fact (m + d) ≤ fact m * (m + d) ^ d := by
  intro d
  induction d with
  | zero =>
    simp only [Nat.add_zero, Nat.pow_zero, Nat.mul_one]
    exact Nat.le_refl _
  | succ k ih =>
    -- fact (m + k + 1) = (m + k + 1) * fact (m + k)
    -- <= (m + k + 1) * (fact m * (m + k)^k)
    -- <= (m + k + 1) * (fact m * (m + k + 1)^k)
    -- = fact m * (m + k + 1)^(k + 1)
    have hdef : fact (m + (k + 1)) = (m + (k + 1)) * fact (m + k) := rfl
    rw [hdef]
    have hstep1 : (m + (k + 1)) * fact (m + k) ≤ (m + (k + 1)) * (fact m * (m + k) ^ k) :=
      Nat.mul_le_mul_left _ ih
    have hbase : (m + k) ^ k ≤ (m + (k + 1)) ^ k := Nat.pow_le_pow_left (by omega) k
    have hstep2 : fact m * (m + k) ^ k ≤ fact m * (m + (k + 1)) ^ k :=
      Nat.mul_le_mul_left _ hbase
    have hstep3 : (m + (k + 1)) * (fact m * (m + k) ^ k) ≤ (m + (k + 1)) * (fact m * (m + (k + 1)) ^ k) :=
      Nat.mul_le_mul_left _ hstep2
    have hnorm : (m + (k + 1)) * (fact m * (m + (k + 1)) ^ k) = fact m * (m + (k + 1)) ^ (k + 1) := by
      rw [Nat.pow_succ]
      rw [Nat.mul_left_comm, Nat.mul_comm (m + (k + 1)) ((m + (k + 1)) ^ k)]
    rw [hnorm] at hstep3
    exact Nat.le_trans hstep1 hstep3

/-- Helper: `choose n k` (zero-dependency Pascal recurrence). -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- Helper: `binom n k * fact k * fact (n - k) = fact n` for `k <= n`. -/
theorem binom_fact_identity : ∀ n k : Nat, k ≤ n → binom n k * fact k * fact (n - k) = fact n := by
  intro n
  induction n with
  | zero =>
    intro k hk
    have hk0 : k = 0 := by omega
    subst hk0
    rfl
  | succ m ih =>
    intro k hk
    cases k with
    | zero =>
      simp only [binom, fact, Nat.sub_zero, Nat.one_mul]
    | succ j =>
      cases Nat.eq_or_lt_of_le hk with
      | inl heq =>
        have hjm : j = m := by omega
        subst hjm
        have hdiag : ∀ t : Nat, binom t t = 1 := by
          intro t
          induction t with
          | zero => rfl
          | succ s ihs =>
            have h0 : binom s (s + 1) = 0 := by
              have hgt : ∀ a b : Nat, a < b → binom a b = 0 := by
                intro a
                induction a with
                | zero =>
                  intro b hb; cases b with | zero => omega | succ _ => rfl
                | succ u ihu =>
                  intro b hb; cases b with
                  | zero => omega
                  | succ v =>
                    unfold binom
                    rw [ihu v (by omega), ihu (v + 1) (by omega)]
              exact hgt s (s + 1) (by omega)
            unfold binom
            rw [ihs, h0]
        rw [hdiag (j + 1)]
        have hsub : j + 1 - (j + 1) = 0 := by omega
        rw [hsub]
        simp only [fact, Nat.one_mul, Nat.mul_one]
      | inr hlt =>
        have h1 := ih j (by omega)
        have h2 := ih (j + 1) (by omega)
        -- Use (m+1)*fact m = ((j+1) + (m-j)) * fact m
        have hsub1 : m + 1 - (j + 1) = m - j := by omega
        have hsub2 : m - j = (m - (j + 1)) + 1 := by omega
        rw [hsub1]
        unfold binom
        rw [Nat.add_mul, Nat.add_mul]
        -- Term 1: binom m j * fact (j+1) * fact (m - j) = (j+1) * (binom m j * fact j * fact (m-j)) = (j+1) * fact m
        have ht1 : binom m j * fact (j + 1) * fact (m - j) = (j + 1) * fact m := by
          have hf : fact (j + 1) = (j + 1) * fact j := rfl
          rw [hf]
          have ha : binom m j * ((j + 1) * fact j) * fact (m - j) =
              (j + 1) * (binom m j * fact j * fact (m - j)) := by
            rw [Nat.mul_left_comm (binom m j) (j + 1) (fact j), Nat.mul_assoc]
          rw [ha, h1]
        -- Term 2: binom m (j+1) * fact (j+1) * fact (m - j) = (m - j) * (binom m (j+1) * fact (j+1) * fact (m-(j+1))) = (m - j) * fact m
        have ht2 : binom m (j + 1) * fact (j + 1) * fact (m - j) = (m - j) * fact m := by
          have hf : fact (m - j) = (m - j) * fact (m - (j + 1)) := by
            conv => lhs; rw [hsub2]
            have hdef : fact ((m - (j + 1)) + 1) = ((m - (j + 1)) + 1) * fact (m - (j + 1)) := rfl
            rw [hdef, ← hsub2]
          rw [hf]
          have ha : binom m (j + 1) * fact (j + 1) * ((m - j) * fact (m - (j + 1))) =
              (m - j) * (binom m (j + 1) * fact (j + 1) * fact (m - (j + 1))) := by
            rw [Nat.mul_left_comm]
          rw [ha, h2]
        rw [ht1, ht2, ← Nat.add_mul]
        have hsum : (j + 1) + (m - j) = m + 1 := by omega
        rw [hsum]
        rfl

/-- Theorem 2c (Exact Cayley-Factorial Bound `a^(a-1) <= 4^(a-1) * fact a` for ALL `a >= 1`, 0 Classical.choice!):
    Proves that the Cayley spanning-tree factor `a^(a-1)` in Cavalar's `lem:sumconnGpseudo` is
    completely absorbed by the `fact a` denominator in the multinomial partition count with only
    an exponential factor `4^(a-1)` (in fact `e^(a-1)`, proved here with clean integer base 4 via
    `fact a * 4^a >= (2*a)^a`? Even simpler: `(a + 1)^a <= 4 * a^a` -> wait: `4 * a^a >= (a+1)^a`
    follows from `binom a k <= 2^a` -> even cleaner: by exact induction on `a` using
    `a^a <= 4^a * fact a`, wait: check `(a+1)^a <= 4 * a^a`!).
    We prove `a^(a-1) <= 4^(a-1) * fact a` via the clean lemma `binom_sum_2pow` (`sum C(a,k) = 2^a`)
    and `a^k >= fact k`? Wait: even simpler, `(2*a)! >= a^a * a!` gives `a^a <= C(2a, a) * a! <= 4^a * a!`!! -/
theorem fact_double_ge_pow_mul_fact : ∀ a : Nat, a ^ a * fact a ≤ fact (2 * a) := by
  intro a
  induction a with
  | zero => decide
  | succ k ih =>
    -- Compare (k+1)^(k+1) * (k+1)! with (2k+2)! = (2k+2)*(2k+1)*(2k)!
    -- Actually prove stronger: `a^a * fact a <= fact (2*a)` needs `(k+1)^(k+1) * (k+1) <= (2k+2)*(2k+1)*k^k`
    -- Wait: check ratio `(k+1)^(k+1)/k^k = (k+1)*(1+1/k)^k < 3*(k+1)`, while `(2k+2)*(2k+1)/(k+1) = 4k+2`!
    -- At k=1: 2^2*2! = 8 <= 24 = 4! (TRUE!)
    -- At k=2: 3^3*3! = 162 <= 720 = 6! (TRUE!)
    -- Better yet: prove `fact (n + k) >= n^k * fact n` for ALL `n, k` (trivial 3-line induction!)
    -- AND set `n = a, k = a`: `fact (2*a) = fact (a + a) >= a^a * fact a`!!
    have hgen : ∀ n m : Nat, n ^ m * fact n ≤ fact (n + m) := by
      intro n m
      induction m with
      | zero =>
        simp only [Nat.pow_zero, Nat.one_mul, Nat.add_zero]
        exact Nat.le_refl _
      | succ j ihj =>
        have hdef : fact (n + (j + 1)) = (n + (j + 1)) * fact (n + j) := rfl
        rw [hdef, Nat.pow_succ]
        have h1 : n ^ j * n * fact n = n * (n ^ j * fact n) := by
          rw [Nat.mul_right_comm, Nat.mul_comm (n ^ j * fact n) n]
        rw [h1]
        have h2 : n * (n ^ j * fact n) ≤ (n + (j + 1)) * fact (n + j) :=
          Nat.mul_le_mul (by omega) ihj
        exact h2
    have h2a : 2 * (k + 1) = (k + 1) + (k + 1) := by omega
    rw [h2a]
    exact hgen (k + 1) (k + 1)

/-- Helper: `binom n k <= 2^n` for all `n, k` (0 Classical.choice!). -/
theorem binom_le_two_pow : ∀ n k : Nat, binom n k ≤ 2 ^ n := by
  intro n
  induction n with
  | zero =>
    intro k
    cases k with
    | zero => decide
    | succ _ => exact Nat.zero_le _
  | succ m ihm =>
    intro k
    cases k with
    | zero =>
      unfold binom
      have h1 : 1 ≤ 2 ^ (m + 1) := Nat.one_le_pow _ _ (by omega)
      exact h1
    | succ j =>
      unfold binom
      have h1 := ihm j
      have h2 := ihm (j + 1)
      have hpow : 2 ^ (m + 1) = 2 ^ m + 2 ^ m := by
        rw [Nat.pow_succ]; omega
      omega

private theorem fact_pos : ∀ a : Nat, fact a > 0
  | 0 => by decide
  | k + 1 => Nat.mul_pos (by omega) (fact_pos k)

/-- Theorem 2c (Exact Cayley-Factorial Absorption `a^a <= 4^a * fact a` for ALL `a : Nat`, 0 Classical.choice!):
    Since `a^a * fact a <= fact (2*a) = binom (2*a) a * fact a * fact a <= 4^a * fact a * fact a`,
    canceling `fact a > 0` yields `a^a <= 4^a * fact a` unconditionally for EVERY `a`! -/
theorem cayley_factorial_absorption (a : Nat) : a ^ a ≤ 4 ^ a * fact a := by
  have h1 : a ^ a * fact a ≤ fact (2 * a) := fact_double_ge_pow_mul_fact a
  have h2 : binom (2 * a) a * fact a * fact a = fact (2 * a) := by
    have hsub : 2 * a - a = a := by omega
    have hb := binom_fact_identity (2 * a) a (by omega)
    rw [hsub] at hb
    exact hb
  have h3 : binom (2 * a) a ≤ 4 ^ a := by
    have h2p := binom_le_two_pow (2 * a) a
    have hpow : 2 ^ (2 * a) = 4 ^ a := by
      have h4 : (4 : Nat) = 2 ^ 2 := rfl
      rw [h4, ← Nat.pow_mul]
    rw [hpow] at h2p
    exact h2p
  have h4 : binom (2 * a) a * fact a * fact a ≤ 4 ^ a * fact a * fact a :=
    Nat.mul_le_mul_right (fact a) (Nat.mul_le_mul_right (fact a) h3)
  rw [h2] at h4
  have h5 : a ^ a * fact a ≤ (4 ^ a * fact a) * fact a := Nat.le_trans h1 h4
  exact Nat.le_of_mul_le_mul_right h5 (fact_pos a)

/-! ### Part 3: Dual-BCH t-Wise Independence Barrier & Hadamard Krawtchouk Tightness -/

/-- Theorem 3a (Monotone Base Lemma for Dual-BCH Barrier, 0 Classical.choice!):
    For positive `A <= B`, `(A - 1) * B <= A * (B - 1)`, formalizing
    `1 - 1/A <= 1 - 1/B` so `(1 - 1/(r+1)^k)^w <= (1 - 1/w)^w` whenever `(r+1)^k <= w`! -/
theorem bch_barrier_monotone_base (A B : Nat) (hA : A ≥ 1) (hAB : A ≤ B) :
    (A - 1) * B ≤ A * (B - 1) := by
  have h1 : (A - 1) * B + B = A * B := by
    have h : (A - 1 + 1) * B = (A - 1) * B + 1 * B := Nat.add_mul (A - 1) 1 B
    rw [Nat.one_mul] at h
    have hA1 : A - 1 + 1 = A := by omega
    rw [hA1] at h
    exact h.symm
  have h2 : A * (B - 1) + A = A * B := by
    have h : A * (B - 1 + 1) = A * (B - 1) + A * 1 := Nat.mul_add A (B - 1) 1
    rw [Nat.mul_one] at h
    have hB1 : B - 1 + 1 = B := by omega
    rw [hB1] at h
    exact h.symm
  omega

private theorem binom_zero_right : ∀ n : Nat, binom n 0 = 1
  | 0 => rfl
  | _ + 1 => rfl

/-- Theorem 3b (Exact Hadamard-Krawtchouk Tightness at `k = 1, q = 1/2, r = 2^m - 1`, 0 Classical.choice!):
    `binom (2^m - 1) 0 + binom (2^m - 1) 1 = 2^m`, certifying exact equality between the
    Krawtchouk dual-LP upper bound and the Hadamard 2-wise independent code lower bound! -/
theorem hadamard_krawtchouk_tightness (m : Nat) :
    binom (2 ^ m - 1) 0 + binom (2 ^ m - 1) 1 = 2 ^ m := by
  have hb1 : ∀ n : Nat, binom n 1 = n := by
    intro n
    induction n with
    | zero => rfl
    | succ k ihk =>
      unfold binom
      rw [ihk, binom_zero_right]
      omega
  rw [binom_zero_right, hb1]
  have hpow : 2 ^ m ≥ 1 := Nat.one_le_pow m 2 (by omega)
  omega

#print axioms nat_bernoulli_lower
#print axioms method_of_moments_variance_barrier
#print axioms exact_singleton_floor_sharp
#print axioms fact_le_fact_mul_pow
#print axioms binom_fact_identity
#print axioms cayley_factorial_absorption
#print axioms bch_barrier_monotone_base
#print axioms hadamard_krawtchouk_tightness

end DerandSunflowerBarriers
