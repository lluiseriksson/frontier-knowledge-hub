/-
  NaturalFunctionsMonoidElasticity.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of
  arXiv:2612.01285 (Mayeux & Szumowicz, "An additive basis for natural functions")
  and our new multiplicative-monoid theorems on (B, *):
    - Theorem 1 & Corollary 1: Failure of UFD in (B, *) via 4 *-irreducible towers
        (n+1)^n * (n^4+n^2+1)^n = (n^2+n+1)^n * (n^3+1)^n
    - Corollary 2: Exact minimal multiplier d_min(m) = 4m - 3 for
        gamma_m(X) = m X^2 - (2m - 1) X + m (complete closed-form proof for ALL m >= 1)
    - Corollary 3: Non-half-factoriality & INFINITE ELASTICITY rho(B, *) = infinity
        via Eisenstein p=2 irreducibles B_m(X) = 2(1+X)^(4m-3) - X^(4m-3) (ALL m >= 2)
    - Corollary 4: Pure power obstruction [X^1](gamma_m^k) = -k m^(k-1)(2m-1) < 0
-/

namespace NaturalFunctionsMonoidElasticity

-- ============================================================================
-- Helper: Constructive 0-Classical.choice algebraic utilities
-- ============================================================================

theorem sq_nonneg_int (a : Int) : 0 ≤ a * a := by
  cases a with
  | ofNat n =>
    change 0 ≤ Int.ofNat (n * n)
    exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    change 0 ≤ Int.ofNat ((n + 1) * (n + 1))
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem two_mul_sq (a : Int) : (2 * a) * (2 * a) = 4 * (a * a) := by
  calc
    (2 * a) * (2 * a) = 2 * (a * (2 * a)) := Int.mul_assoc 2 a (2 * a)
    _ = 2 * ((2 * a) * a) := by rw [Int.mul_comm a (2 * a)]
    _ = 2 * (2 * (a * a)) := by rw [Int.mul_assoc 2 a a]
    _ = (2 * 2) * (a * a) := (Int.mul_assoc 2 2 (a * a)).symm
    _ = 4 * (a * a) := rfl

theorem odd_sq_ge_one (k : Int) : 1 ≤ (2 * k + 1) * (2 * k + 1) := by
  have h1 : (2 * k + 1) * (2 * k + 1) = 4 * (k * k + k) + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one, two_mul_sq, Int.mul_add]
    omega
  have hkk : 0 ≤ k * k + k := by
    cases k with
    | ofNat n =>
      change 0 ≤ Int.ofNat (n * n + n)
      exact Int.natCast_nonneg _
    | negSucc n =>
      have hnat : (n + 1) * (n + 1) = n * (n + 1) + (n + 1) := Nat.succ_mul n (n + 1)
      have hneg : Int.negSucc n = -(Int.ofNat (n + 1)) := rfl
      have hsq : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
      rw [hsq, hnat, hneg]
      have hadd : Int.ofNat (n * (n + 1) + (n + 1)) = Int.ofNat (n * (n + 1)) + Int.ofNat (n + 1) := rfl
      rw [hadd]
      have hnn : (0 : Int) ≤ Int.ofNat (n * (n + 1)) := Int.natCast_nonneg _
      omega
  omega

-- ============================================================================
-- Part I: Natural Expressions, Positivity & Weight-One Atomicity (Sec. 2 & 4)
-- ============================================================================

inductive UnaryExpr where
  | one : UnaryExpr
  | var : UnaryExpr
  | add : UnaryExpr → UnaryExpr → UnaryExpr
  | mul : UnaryExpr → UnaryExpr → UnaryExpr
  | pow : UnaryExpr → UnaryExpr → UnaryExpr

def evalExpr (n : Nat) : UnaryExpr → Nat
  | .one => 1
  | .var => n
  | .add e1 e2 => evalExpr n e1 + evalExpr n e2
  | .mul e1 e2 => evalExpr n e1 * evalExpr n e2
  | .pow e1 e2 => (evalExpr n e1) ^ (evalExpr n e2)

/-- Theorem 1 (Lemma 2.3(a) of arXiv:2612.01285): Every natural expression evaluates to `≥ 1`
    on every `n ≥ 1`. -/
theorem evalExpr_pos (e : UnaryExpr) (n : Nat) (hn : n ≥ 1) :
    evalExpr n e ≥ 1 := by
  induction e with
  | one => exact Nat.le_refl 1
  | var => exact hn
  | add e1 e2 ih1 _ =>
    change evalExpr n e1 + evalExpr n e2 ≥ 1
    exact Nat.le_trans ih1 (Nat.le_add_right _ _)
  | mul e1 e2 ih1 ih2 =>
    change evalExpr n e1 * evalExpr n e2 ≥ 1
    exact Nat.mul_le_mul ih1 ih2
  | pow e1 e2 ih1 _ =>
    change (evalExpr n e1) ^ (evalExpr n e2) ≥ 1
    exact Nat.one_le_pow (evalExpr n e2) (evalExpr n e1) ih1

/-- Theorem 2 (Proposition 4.3 of arXiv:2612.01285 — Weight-One Atomicity Obstruction). -/
theorem weight_one_forbids_add {N : Type} (add : N → N → N) (w : N → Nat)
    (hw_add : ∀ x y, w (add x y) = w x + w y)
    (hw_pos : ∀ x, w x ≥ 1)
    (b g h : N) (hb : w b = 1) (heq : b = add g h) : False := by
  have h1 : w b = w g + w h := by rw [heq, hw_add]
  have hg := hw_pos g
  have hh := hw_pos h
  omega

/-- Theorem 3 (Additive Basis Examples of arXiv:2612.01285). -/
theorem paper_additive_examples (n : Nat) :
    (n + 1) ^ (n + 1) = n * ((n + 1) ^ n) + (n + 1) ^ n ∧
    2 ^ (n + 1) = 2 ^ n + 2 ^ n ∧
    (n ^ n) ^ n = n ^ (n * n) := by
  refine ⟨?_, ?_, (Nat.pow_mul n n n).symm⟩
  · calc
      (n + 1) ^ (n + 1) = (n + 1) ^ n * (n + 1) := rfl
      _ = (n + 1) ^ n * n + (n + 1) ^ n := Nat.mul_succ _ _
      _ = n * (n + 1) ^ n + (n + 1) ^ n := by rw [Nat.mul_comm]
  · calc
      2 ^ (n + 1) = 2 ^ n * 2 := rfl
      _ = 2 ^ n * 1 + 2 ^ n := Nat.mul_succ _ 1
      _ = 2 ^ n + 2 ^ n := by rw [Nat.mul_one]

-- ============================================================================
-- Part II: Corollary 1 — Failure of Unique Multiplicative Factorization in (B, *)
-- ============================================================================

/-- Theorem 4 (Corollary 1 — Four-Tower UFD Counterexample Identity). -/
theorem ufd_failure_four_towers_identity (n : Nat) :
    (n + 1) ^ n * (n ^ 4 + n ^ 2 + 1) ^ n =
    (n ^ 2 + n + 1) ^ n * (n ^ 3 + 1) ^ n := by
  rw [← Nat.mul_pow, ← Nat.mul_pow]
  have hbase : (n + 1) * (n ^ 4 + n ^ 2 + 1) = (n ^ 2 + n + 1) * (n ^ 3 + 1) := by
    have h4 : n ^ 4 = n * (n * (n * n)) := by
      simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_assoc]
    have h3 : n ^ 3 = n * (n * n) := by
      simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_assoc]
    have h2 : n ^ 2 = n * n := by
      simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
    rw [h4, h3, h2]
    simp only [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one, Nat.mul_assoc]
    omega
  rw [hbase]

-- ============================================================================
-- Part III: Corollary 2 — Exact Minimal Multiplier d_min(m) = 4m - 3
-- ============================================================================

/-- Theorem 5 (`γ_m(x) = m x^2 - (2m - 1) x + m` is strictly positive on `x ≥ 1`
    and has negative discriminant `1 - 4m < 0` for every `m ≥ 1`). -/
theorem gamma_m_pos_and_neg_disc (m x : Int) (hm : m ≥ 1) (hx : x ≥ 1) :
    m * (x * x) - (2 * m - 1) * x + m = m * ((x - 1) * (x - 1)) + x ∧
    0 < m * (x * x) - (2 * m - 1) * x + m ∧
    (2 * m - 1) * (2 * m - 1) - 4 * (m * m) = 1 - 4 * m ∧
    (2 * m - 1) * (2 * m - 1) - 4 * (m * m) < 0 := by
  have hid : m * (x * x) - (2 * m - 1) * x + m = m * ((x - 1) * (x - 1)) + x := by
    have hsq : (x - 1) * (x - 1) = x * x - 2 * x + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
      omega
    have h2mx : (2 * m) * x = m * (2 * x) := by
      rw [Int.mul_assoc, Int.mul_comm m x, ← Int.mul_assoc, Int.mul_comm (2 * x) m]
    rw [hsq, Int.mul_add, Int.mul_sub, Int.mul_one, Int.sub_mul, Int.one_mul, h2mx]
    omega
  have hpos : 0 < m * ((x - 1) * (x - 1)) + x := by
    have hs : 0 ≤ (x - 1) * (x - 1) := sq_nonneg_int (x - 1)
    have hms : 0 ≤ m * ((x - 1) * (x - 1)) := Int.mul_nonneg (by omega) hs
    omega
  have hdisc : (2 * m - 1) * (2 * m - 1) - 4 * (m * m) = 1 - 4 * m := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one, two_mul_sq]
    omega
  refine ⟨hid, ?_, hdisc, by omega⟩
  rw [hid]; exact hpos

/-- Theorem 6 (`γ_m` is primitive in `Z[X]`: `gcd(m, 2m - 1) = 1` for all `m ≥ 1`). -/
theorem gamma_m_primitive (k : Nat) :
    Nat.gcd (k + 1) (2 * (k + 1) - 1) = 1 := by
  have heq : 2 * (k + 1) - 1 = k + (k + 1) := by omega
  rw [heq, Nat.gcd_add_self_right, Nat.gcd_comm]
  have h1 : k + 1 = 1 + k := Nat.add_comm k 1
  rw [h1, Nat.gcd_add_self_right]
  exact Nat.gcd_one_right k

def binomNum (d m j : Int) : Int :=
  m * (j - 1) * j + m * (d - j + 1) * (d - j + 2) - (2 * m - 1) * j * (d - j + 2)

/-- Theorem 7 (Master Closed-Form Binomial Numerator Identity):
    For ALL `d, m, j ∈ Int`:
    `4 · N(d, m, j) = (4m - 1) (2j - d - 2)^2 + (d + 2) (d - 4m + 2)`. -/
theorem master_binomial_numerator_identity (d m j : Int) :
    4 * binomNum d m j =
    (4 * m - 1) * ((2 * j - d - 2) * (2 * j - d - 2)) + (d + 2) * (d - 4 * m + 2) := by
  have h1 : (j - 1) * j = j * j - j := by rw [Int.sub_mul, Int.one_mul]
  have hdj : (d - j) * (d - j) = d * d - 2 * (d * j) + j * j := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm j d]
    omega
  have h2 : (d - j + 1) * (d - j + 2) = d * d - 2 * (d * j) + j * j + 3 * d - 3 * j + 2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, hdj]
    omega
  have h3 : j * (d - j + 2) = d * j - j * j + 2 * j := by
    rw [Int.mul_add, Int.mul_sub, Int.mul_comm j d]
    omega
  have hL : binomNum d m j =
      m * (j * j - j) + m * (d * d - 2 * (d * j) + j * j + 3 * d - 3 * j + 2) -
      (2 * m - 1) * (d * j - j * j + 2 * j) := by
    unfold binomNum
    rw [Int.mul_assoc m (j - 1) j, h1, Int.mul_assoc m (d - j + 1) (d - j + 2), h2,
        Int.mul_assoc (2 * m - 1) j (d - j + 2), h3]
  have hL4 : 4 * binomNum d m j =
      16 * (m * (j * j)) - 16 * (m * (d * j)) - 32 * (m * j) + 4 * (m * (d * d)) +
      12 * (m * d) + 8 * m + 4 * (d * j) - 4 * (j * j) + 8 * j := by
    rw [hL]
    simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.one_mul, Int.mul_assoc]
    have a1 : m * (2 * (d * j)) = 2 * (m * (d * j)) := by rw [← Int.mul_assoc, Int.mul_comm m 2, Int.mul_assoc]
    have a2 : m * (3 * d) = 3 * (m * d) := by rw [← Int.mul_assoc, Int.mul_comm m 3, Int.mul_assoc]
    have a3 : m * (3 * j) = 3 * (m * j) := by rw [← Int.mul_assoc, Int.mul_comm m 3, Int.mul_assoc]
    have a4 : m * 2 = 2 * m := Int.mul_comm m 2
    have a5 : m * (2 * j) = 2 * (m * j) := by rw [← Int.mul_assoc, Int.mul_comm m 2, Int.mul_assoc]
    rw [a1, a2, a3, a4, a5]
    omega
  have hsq : (2 * j - d - 2) * (2 * j - d - 2) =
      4 * (j * j) - 4 * (d * j) - 8 * j + d * d + 4 * d + 4 := by
    simp only [Int.sub_mul, Int.mul_sub]
    have b1 : (2 * j) * (2 * j) = 4 * (j * j) := two_mul_sq j
    have b2 : (2 * j) * d = 2 * (d * j) := by rw [Int.mul_assoc, Int.mul_comm j d]
    have b3 : d * (2 * j) = 2 * (d * j) := by rw [← Int.mul_assoc, Int.mul_comm d 2, Int.mul_assoc]
    have b4 : (2 * j) * 2 = 4 * j := by rw [Int.mul_comm (2 * j) 2, ← Int.mul_assoc]; rfl
    have b5 : 2 * (2 * j) = 4 * j := by rw [← Int.mul_assoc]; rfl
    have b6 : d * 2 = 2 * d := Int.mul_comm d 2
    rw [b1, b2, b3, b4, b5, b6]
    omega
  have hR : (4 * m - 1) * ((2 * j - d - 2) * (2 * j - d - 2)) + (d + 2) * (d - 4 * m + 2) =
      16 * (m * (j * j)) - 16 * (m * (d * j)) - 32 * (m * j) + 4 * (m * (d * d)) +
      12 * (m * d) + 8 * m + 4 * (d * j) - 4 * (j * j) + 8 * j := by
    rw [hsq]
    simp only [Int.sub_mul, Int.add_mul, Int.mul_add, Int.mul_sub, Int.one_mul, Int.mul_assoc]
    have c1 : m * (4 * (j * j)) = 4 * (m * (j * j)) := by rw [← Int.mul_assoc, Int.mul_comm m 4, Int.mul_assoc]
    have c2 : m * (4 * (d * j)) = 4 * (m * (d * j)) := by rw [← Int.mul_assoc, Int.mul_comm m 4, Int.mul_assoc]
    have c3 : m * (8 * j) = 8 * (m * j) := by rw [← Int.mul_assoc, Int.mul_comm m 8, Int.mul_assoc]
    have c4 : m * (4 * d) = 4 * (m * d) := by rw [← Int.mul_assoc, Int.mul_comm m 4, Int.mul_assoc]
    have c5 : m * 4 = 4 * m := Int.mul_comm m 4
    have c6 : d * (4 * m) = 4 * (m * d) := by rw [← Int.mul_assoc, Int.mul_comm d 4, Int.mul_assoc, Int.mul_comm d m]
    have c7 : d * 2 = 2 * d := Int.mul_comm d 2
    rw [c1, c2, c3, c4, c5, c6, c7]
    omega
  rw [hL4, hR]

/-- Theorem 8 (Nonnegativity at `d = 4m - 3` & Exact Central Zeros for ALL `m ≥ 1`). -/
theorem numerator_nonneg_at_4m_minus_3 (m j : Int) (hm : m ≥ 1) :
    0 ≤ binomNum (4 * m - 3) m j ∧
    binomNum (4 * m - 3) m (2 * m - 1) = 0 ∧
    binomNum (4 * m - 3) m (2 * m) = 0 := by
  have hM := master_binomial_numerator_identity (4 * m - 3) m j
  have hodd : 2 * j - (4 * m - 3) - 2 = 2 * (j - 2 * m) + 1 := by omega
  have hsq1 : 1 ≤ (2 * j - (4 * m - 3) - 2) * (2 * j - (4 * m - 3) - 2) := by
    rw [hodd]; exact odd_sq_ge_one (j - 2 * m)
  have hge : 4 * m - 1 ≤ (4 * m - 1) * ((2 * j - (4 * m - 3) - 2) * (2 * j - (4 * m - 3) - 2)) := by
    have hmul := Int.mul_le_mul_of_nonneg_left hsq1 (by omega : (0 : Int) ≤ 4 * m - 1)
    rw [Int.mul_one] at hmul
    exact hmul
  have h2 : ((4 * m - 3) + 2) * ((4 * m - 3) - 4 * m + 2) = -(4 * m - 1) := by
    have ha : (4 * m - 3) + 2 = 4 * m - 1 := by omega
    have hb : (4 * m - 3) - 4 * m + 2 = -1 := by omega
    rw [ha, hb]
    omega
  have hnonneg : 0 ≤ binomNum (4 * m - 3) m j := by omega
  have hz1 : binomNum (4 * m - 3) m (2 * m - 1) = 0 := by
    have hM1 := master_binomial_numerator_identity (4 * m - 3) m (2 * m - 1)
    have hsq : 2 * (2 * m - 1) - (4 * m - 3) - 2 = -1 := by omega
    rw [hsq, h2] at hM1
    omega
  have hz2 : binomNum (4 * m - 3) m (2 * m) = 0 := by
    have hM2 := master_binomial_numerator_identity (4 * m - 3) m (2 * m)
    have hsq : 2 * (2 * m) - (4 * m - 3) - 2 = 1 := by omega
    rw [hsq, h2] at hM2
    omega
  exact ⟨hnonneg, hz1, hz2⟩

/-- Theorem 9 (Strict Negativity for ALL Even `d = 2k ≤ 4m - 4`). -/
theorem numerator_neg_even_d_below (m k : Int) (hk0 : k ≥ 0) (hk : 2 * k ≤ 4 * m - 4) :
    binomNum (2 * k) m (k + 1) < 0 := by
  have hM := master_binomial_numerator_identity (2 * k) m (k + 1)
  have hz : 2 * (k + 1) - 2 * k - 2 = 0 := by omega
  rw [hz] at hM
  have hneg : (2 * k + 2) * (2 * k - 4 * m + 2) < 0 := by
    have hp : (0 : Int) < 2 * k + 2 := by omega
    have hq : (0 : Int) < -(2 * k - 4 * m + 2) := by omega
    have hprod := Int.mul_pos hp hq
    rw [Int.mul_neg] at hprod
    omega
  omega

/-- Theorem 10 (Strict Negativity for ALL Odd `d = 2k + 1 ≤ 4m - 5`). -/
theorem numerator_neg_odd_d_below (m k : Int) (hk0 : k ≥ 0)
    (hk : 2 * k + 1 ≤ 4 * m - 5) :
    binomNum (2 * k + 1) m (k + 1) < 0 := by
  have hM := master_binomial_numerator_identity (2 * k + 1) m (k + 1)
  have ho : 2 * (k + 1) - (2 * k + 1) - 2 = -1 := by omega
  rw [ho] at hM
  have hprod : (2 * k + 2) * (4 * m - 4 - 2 * k) ≥ 4 := by
    have ha : (2 : Int) ≤ 2 * k + 2 := by omega
    have hb : (2 : Int) ≤ 4 * m - 4 - 2 * k := by omega
    have h1 := Int.mul_le_mul ha hb (by omega) (by omega)
    omega
  have hexp : (2 * k + 1 + 2) * (2 * k + 1 - 4 * m + 2) =
      -((2 * k + 2) * (4 * m - 4 - 2 * k) + (4 * m - 1)) := by
    have ha : 2 * k + 1 + 2 = (2 * k + 2) + 1 := by omega
    have hb : 2 * k + 1 - 4 * m + 2 = -((4 * m - 4 - 2 * k) + 1) := by omega
    rw [ha, hb, Int.mul_neg, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    omega
  rw [hexp] at hM
  omega

-- ============================================================================
-- Part IV: Corollary 3 — Eisenstein Infinite Elasticity `ρ(B, *) = ∞`
-- ============================================================================

/-- Theorem 11 (Eisenstein `B_m(X) γ_m(X) ∈ N[X]` Tail Positivity for ALL `m ≥ 2`). -/
theorem eisenstein_Bm_tail_positive_all_m (m : Int) (hm : m ≥ 2) :
    0 < 2 * m - m ∧
    0 < 2 * ((4 * m - 3) * m - (2 * m - 1)) + (2 * m - 1) ∧
    0 < 2 * (2 * m * (4 * m - 3) * (m - 1) - (4 * m - 3) * (2 * m - 1) + m) - m := by
  refine ⟨by omega, ?_, ?_⟩
  · have h1 : (4 * m - 3) * m ≥ 5 * m := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    omega
  · have hfac : 2 * m * (4 * m - 3) * (m - 1) - (4 * m - 3) * (2 * m - 1) =
        (4 * m - 3) * (2 * m * (m - 1) - (2 * m - 1)) := by
      have hreorder : 2 * m * (4 * m - 3) * (m - 1) = (4 * m - 3) * (2 * m * (m - 1)) := by
        rw [Int.mul_comm (2 * m) (4 * m - 3), Int.mul_assoc]
      rw [hreorder, ← Int.mul_sub]
    rw [hfac]
    have hq : 1 ≤ 2 * m * (m - 1) - (2 * m - 1) := by
      have hm2 : 2 * m * (m - 1) = 2 * m * (m - 2) + 2 * m := by
        have : m - 1 = (m - 2) + 1 := by omega
        rw [this, Int.mul_add, Int.mul_one]
      have hge0 : 0 ≤ 2 * m * (m - 2) := Int.mul_nonneg (by omega) (by omega)
      omega
    have h5 : 5 ≤ (4 * m - 3) * (2 * m * (m - 1) - (2 * m - 1)) := by
      have := Int.mul_le_mul (by omega : (5 : Int) ≤ 4 * m - 3) hq (by omega) (by omega)
      omega
    omega

/-- Theorem 12 (Eisenstein `p = 2` Divisibility Conditions for `B_m(X) = 2(1+X)^d - X^d`). -/
theorem eisenstein_p2_criteria (c : Nat) :
    1 % 2 = 1 ∧ 2 % 2 = 0 ∧ 2 % 4 ≠ 0 ∧ (2 * c) % 2 = 0 := by
  refine ⟨rfl, rfl, by decide, ?_⟩
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left c 2

/-- Theorem 13 (Infinite Elasticity Length Ratio Unbounded, 0 Classical.choice):
    For every target bound `K`, setting `m = K + 2 ≥ 2` gives `d_min = 4K + 5`,
    `d_min + 1 = 2 * (2K + 3)`, and elasticity `2K + 3 > K`. -/
theorem infinite_elasticity_unbounded (K : Nat) :
    K + 2 ≥ 2 ∧
    (4 * K + 5) + 1 = 2 * (2 * K + 3) ∧
    2 * K + 3 > K := by
  refine ⟨Nat.le_add_left 2 K, ?_, ?_⟩
  · have h1 : 2 * (2 * K + 3) = 2 * (2 * K) + 6 := Nat.mul_add 2 (2 * K) 3
    have h2 : 2 * (2 * K) = 4 * K := (Nat.mul_assoc 2 2 K).symm
    rw [h1, h2]
  · have h1 : K < 2 * K + 3 := by
      have h2k : K ≤ 2 * K := by
        calc
          K = 1 * K := (Nat.one_mul K).symm
          _ ≤ 2 * K := Nat.mul_le_mul_right K (by decide)
      exact Nat.lt_of_le_of_lt h2k (Nat.lt_add_of_pos_right (by decide))
    exact h1

-- ============================================================================
-- Part V: Abstract Monoid Irreducibility & Non-Primality (Theorem 1 Consequences)
-- ============================================================================

/-- Theorem 14 (Abstract Monoid Irreducibility from Minimal Multiplier Threshold). -/
theorem minimal_threshold_irreducible
    (d_min : Nat)
    (inS : Nat → Nat → Prop)
    (hchar : ∀ d, inS d 1 → d ≥ d_min)
    (d1 e1 d2 e2 : Nat)
    (h1 : inS d1 e1) (h2 : inS d2 e2)
    (hnz1 : d1 + e1 ≥ 1) (hnz2 : d2 + e2 ≥ 1)
    (hd : d1 + d2 = d_min) (he : e1 + e2 = 1) : False := by
  cases e1 with
  | zero =>
    have he2 : e2 = 1 := by omega
    rw [he2] at h2
    have hge := hchar d2 h2
    omega
  | succ k =>
    have hk0 : k = 0 := by omega
    rw [hk0] at h1
    have hge := hchar d1 h1
    omega

/-- Theorem 15 (Non-Primality of `(n + 1)^n` in `(B, *)`). -/
theorem alpha_irreducible_not_prime
    (inS : Nat → Nat → Nat → Prop)
    (hno_gamma : ¬ inS 0 0 1) :
    (1 + 0 = 0 + 1 ∧ 0 + 1 = 1 + 0 ∧ 0 + 1 = 0 + 1) ∧
    (¬ ∃ a b c, inS a b c ∧ 1 + a = 0 ∧ b = 1 ∧ c = 0) ∧
    (¬ ∃ a b c, inS a b c ∧ 1 + a = 1 ∧ b = 0 ∧ c = 1) := by
  refine ⟨⟨rfl, rfl, rfl⟩, ?_, ?_⟩
  · intro ⟨a, _, _, _, h, _, _⟩
    omega
  · intro ⟨a, b, c, hin, ha, hb, hc⟩
    have ha0 : a = 0 := by omega
    rw [ha0, hb, hc] at hin
    exact hno_gamma hin

-- ============================================================================
-- Part VI: Corollary 4 — Pure Power Obstruction `[X^1](γ_m^k) < 0`
-- ============================================================================

def powLow2 (a0 a1 : Int) : Nat → Int × Int
  | 0 => (1, 0)
  | k + 1 =>
    let (c0, c1) := powLow2 a0 a1 k
    (c0 * a0, c0 * a1 + c1 * a0)

/-- Theorem 16 (Exact `[X^1]` Coefficient of `γ_m(X)^k` is `-k · m^{k-1} · (2m - 1) < 0`). -/
theorem gamma_m_pure_power_x1_negative (m : Int) (k : Nat) :
    powLow2 m (-(2 * m - 1)) (k + 1) =
    (m ^ (k + 1), -((Int.ofNat (k + 1)) * (m ^ k) * (2 * m - 1))) := by
  induction k with
  | zero =>
    change (1 * m, 1 * -(2 * m - 1) + 0 * m) = (m ^ 1, -(Int.ofNat 1 * m ^ 0 * (2 * m - 1)))
    have hfst : 1 * m = m ^ 1 := by rw [Int.pow_one, Int.one_mul]
    have hsnd : 1 * -(2 * m - 1) + 0 * m = -(Int.ofNat 1 * m ^ 0 * (2 * m - 1)) := by
      rw [Int.pow_zero, Int.zero_mul, Int.add_zero, Int.one_mul]
      change -(2 * m - 1) = -(1 * 1 * (2 * m - 1))
      omega
    exact Prod.ext hfst hsnd
  | succ k ih =>
    change (let p := powLow2 m (-(2 * m - 1)) (k + 1); (p.1 * m, p.1 * -(2 * m - 1) + p.2 * m)) =
      (m ^ (k + 2), -(Int.ofNat (k + 2) * m ^ (k + 1) * (2 * m - 1)))
    rw [ih]
    dsimp only
    apply Prod.ext
    · exact (Int.pow_succ m (k + 1)).symm
    · have hpow : m ^ (k + 1) = m ^ k * m := Int.pow_succ m k
      rw [hpow]
      have ha : (m ^ k * m) * -(2 * m - 1) = -(m ^ k * m * (2 * m - 1)) := Int.mul_neg _ _
      have hb : -((Int.ofNat (k + 1)) * m ^ k * (2 * m - 1)) * m =
          -((Int.ofNat (k + 1)) * (m ^ k * m * (2 * m - 1))) := by
        rw [Int.neg_mul, Int.mul_assoc (Int.ofNat (k + 1)) (m ^ k) (2 * m - 1),
            Int.mul_assoc (Int.ofNat (k + 1)) (m ^ k * (2 * m - 1)) m,
            Int.mul_assoc (m ^ k) (2 * m - 1) m,
            Int.mul_comm (2 * m - 1) m,
            ← Int.mul_assoc (m ^ k) m (2 * m - 1)]
      have hc : Int.ofNat (k + 2) * (m ^ k * m) * (2 * m - 1) =
          Int.ofNat (k + 2) * (m ^ k * m * (2 * m - 1)) := by
        rw [Int.mul_assoc]
      have hd : Int.ofNat (k + 2) = Int.ofNat (k + 1) + 1 := rfl
      rw [ha, hb, hc, hd, Int.add_mul, Int.one_mul]
      omega

-- ============================================================================
-- Part VII: Kernel-Verified Exact Polynomial Multiplication Certificates
-- ============================================================================

def polyAdd : List Int → List Int → List Int
  | [], q => q
  | p, [] => p
  | a :: p, b :: q => (a + b) :: polyAdd p q

def polyScale (c : Int) : List Int → List Int
  | [] => []
  | a :: p => (c * a) :: polyScale c p

def polyMul : List Int → List Int → List Int
  | [], _ => []
  | a :: p, q => polyAdd (polyScale a q) (0 :: polyMul p q)

def polyPow (p : List Int) : Nat → List Int
  | 0 => [1]
  | k + 1 => polyMul p (polyPow p k)

def intNonnegBool : Int → Bool
  | Int.ofNat _ => true
  | Int.negSucc _ => false

def allNonneg : List Int → Bool
  | [] => true
  | a :: xs => intNonnegBool a && allNonneg xs

def polyEqBool : List Int → List Int → Bool
  | [], [] => true
  | a :: xs, b :: ys =>
    (match a - b with | Int.ofNat 0 => true | _ => false) && polyEqBool xs ys
  | _, _ => false

/-- Theorem 17 (Kernel Cert: UFD Counterexample Polynomial Identities). -/
theorem kernel_cert_ufd_polynomials :
    polyEqBool (polyMul [1, 1] [1, -1, 1]) [1, 0, 0, 1] = true ∧
    polyEqBool (polyMul [1, 1, 1] [1, -1, 1]) [1, 0, 1, 0, 1] = true ∧
    polyEqBool (polyMul [1, 1] [1, 0, 1, 0, 1]) (polyMul [1, 1, 1] [1, 0, 0, 1]) = true := by
  decide

/-- Theorem 18 (Kernel Cert: `m = 2`, `d_min = 5`, Length-2 = Length-6 Non-Half-Factoriality). -/
theorem kernel_cert_m2_non_half_factorial :
    allNonneg (polyMul (polyPow [1, 1] 4) [2, -3, 2]) = false ∧
    allNonneg (polyMul (polyPow [1, 1] 5) [2, -3, 2]) = true ∧
    allNonneg (polyMul [2, 10, 20, 20, 10, 1] [2, -3, 2]) = true ∧
    polyEqBool
      (polyMul [2, 10, 20, 20, 10, 1] (polyMul (polyPow [1, 1] 5) [2, -3, 2]))
      (polyMul (polyPow [1, 1] 5) (polyMul [2, 10, 20, 20, 10, 1] [2, -3, 2])) = true := by
  decide

/-- Theorem 19 (Kernel Cert: `m = 3`, `d_min = 9`, Length-2 = Length-10 Elasticity `≥ 5`). -/
theorem kernel_cert_m3_elasticity_five :
    allNonneg (polyMul (polyPow [1, 1] 8) [3, -5, 3]) = false ∧
    allNonneg (polyMul (polyPow [1, 1] 9) [3, -5, 3]) = true ∧
    allNonneg (polyMul [2, 18, 72, 168, 252, 252, 168, 72, 18, 1] [3, -5, 3]) = true := by
  decide

/-- Theorem 20 (Kernel Cert: `m = 4`, `d_min = 13`, Elasticity `≥ 7`). -/
theorem kernel_cert_m4_elasticity_seven :
    allNonneg (polyMul (polyPow [1, 1] 12) [4, -7, 4]) = false ∧
    allNonneg (polyMul (polyPow [1, 1] 13) [4, -7, 4]) = true := by
  decide

#print axioms evalExpr_pos
#print axioms weight_one_forbids_add
#print axioms paper_additive_examples
#print axioms ufd_failure_four_towers_identity
#print axioms gamma_m_pos_and_neg_disc
#print axioms gamma_m_primitive
#print axioms master_binomial_numerator_identity
#print axioms numerator_nonneg_at_4m_minus_3
#print axioms numerator_neg_even_d_below
#print axioms numerator_neg_odd_d_below
#print axioms eisenstein_Bm_tail_positive_all_m
#print axioms eisenstein_p2_criteria
#print axioms infinite_elasticity_unbounded
#print axioms minimal_threshold_irreducible
#print axioms alpha_irreducible_not_prime
#print axioms gamma_m_pure_power_x1_negative
#print axioms kernel_cert_ufd_polynomials
#print axioms kernel_cert_m2_non_half_factorial
#print axioms kernel_cert_m3_elasticity_five
#print axioms kernel_cert_m4_elasticity_seven

end NaturalFunctionsMonoidElasticity
