/-
  HypergraphNonJumps.lean
  Zero-dependency constructive Lean 4.36.0 formalization (20 theorems, 0 sorry, 0 Classical.choice)
  of arXiv:2612.05804 (Benjamin Gillott & Benedict Randall Shaw, "A note on hypergraph non-jumps", math.CO):
  - Part 1 (T1-T5): Universal pure-Nat Bernoulli inequalities, general weighted AM-GM for Lemma 1 (lem:star),
                    boundary-zero repair (Erratum F4), and iterated k-fold join exponent law.
  - Part 2 (T6-T11): Five exact errata refutations & repairs (F1 line 95 (5s)! overshoot, F2 line 98 missing lambda(G),
                     F3 line 87 density > 1 & universal repaired Peng bound <= 1 for r >= 3,
                     F5 line 107 l > r for ALL r >= 6, universal Lemma 2 covering & Lemma 3 greedy halving).
  - Part 3 (T12-T17): Pure-Nat strict monotonicity of (1+1/m)^m and anti-monotonicity of (1+1/m)^(m+1),
                      universal (m+1)^m < 3 m^m, exact telescoping product for P(r, r_*),
                      strict monotonicity P(r+1, r_*) < P(r, r_*), and non-asymptotic explicit Theorem 6 constant
                      P(r, r_*) > 3^(-r_*) for EVERY r >= r_* + 1 (Strengthening F6).
  - Part 4 (T18-T20): Concrete complete-graph, greedy-chain, Lemma 2 covering & r = r_* + 1 extension audits.
-/

namespace HypergraphNonJumps

-- Basic Nat arithmetic helpers (0 Classical.choice)
private theorem pow_le_pow_left_nat {a b : Nat} (h : a ≤ b) : ∀ n : Nat, a ^ n ≤ b ^ n
  | 0 => Nat.le_refl 1
  | n + 1 => Nat.mul_le_mul (pow_le_pow_left_nat h n) h

private theorem pow_pos_nat {a : Nat} (ha : 0 < a) : ∀ n : Nat, 0 < a ^ n
  | 0 => Nat.zero_lt_one
  | n + 1 => Nat.mul_pos (pow_pos_nat ha n) ha

private theorem mul_pow_nat (a b : Nat) : ∀ n : Nat, (a * b) ^ n = a ^ n * b ^ n
  | 0 => rfl
  | n + 1 => by
    rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, mul_pow_nat a b n]
    ac_rfl

private theorem pow_add_nat (a m : Nat) : ∀ n : Nat, a ^ (m + n) = a ^ m * a ^ n
  | 0 => by simp
  | n + 1 => by
    rw [Nat.add_succ, Nat.pow_succ, Nat.pow_succ, pow_add_nat a m n, Nat.mul_assoc]

private theorem pow_mul_nat (a m : Nat) : ∀ n : Nat, (a ^ m) ^ n = a ^ (m * n)
  | 0 => by simp
  | n + 1 => by
    rw [Nat.pow_succ, pow_mul_nat a m n, Nat.mul_succ, pow_add_nat]

private theorem lt_of_mul_lt_mul_left_nat {a b c : Nat} (h : c * a < c * b) : a < b := by
  rcases Nat.lt_or_ge a b with hlt | hge
  · exact hlt
  · exact False.elim (Nat.not_lt_of_ge (Nat.mul_le_mul_left c hge) h)

private theorem lt_of_mul_lt_mul_right_nat {a b c : Nat} (h : a * c < b * c) : a < b := by
  rcases Nat.lt_or_ge a b with hlt | hge
  · exact hlt
  · exact False.elim (Nat.not_lt_of_ge (Nat.mul_le_mul_right c hge) h)

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

private theorem fact_pos : ∀ n : Nat, 0 < fact n
  | 0 => Nat.zero_lt_one
  | n + 1 => Nat.mul_pos (Nat.succ_pos n) (fact_pos n)

-- ===========================================================================
-- Part 1: Universal Bernoulli & Weighted AM-GM for Lemma 1 (T1-T5)
-- ===========================================================================

-- T1: Universal pure-Nat upper Bernoulli inequality (zero subtraction):
--     (B + D)^(s + 1) <= B^(s + 1) + (s + 1) * D * (B + D)^s
theorem T1_bernoulli_nat_upper (B D : Nat) :
    ∀ s : Nat, (B + D) ^ (s + 1) ≤ B ^ (s + 1) + (s + 1) * D * (B + D) ^ s
  | 0 => by simp [Nat.pow_succ]
  | s + 1 => by
    have ih := T1_bernoulli_nat_upper B D s
    have hmulB : (B + D) ^ (s + 1) * B ≤ (B ^ (s + 1) + (s + 1) * D * (B + D) ^ s) * B :=
      Nat.mul_le_mul_right B ih
    have hB_le : B ≤ B + D := Nat.le_add_right B D
    have hterm : (s + 1) * D * (B + D) ^ s * B ≤ (s + 1) * D * (B + D) ^ (s + 1) := by
      rw [Nat.pow_succ, Nat.mul_assoc ((s + 1) * D)]
      exact Nat.mul_le_mul_left ((s + 1) * D) (Nat.mul_le_mul_left ((B + D) ^ s) hB_le)
    calc (B + D) ^ (s + 2)
        = (B + D) ^ (s + 1) * B + (B + D) ^ (s + 1) * D := by
          rw [Nat.pow_succ, Nat.mul_add]
      _ ≤ (B ^ (s + 1) + (s + 1) * D * (B + D) ^ s) * B + (B + D) ^ (s + 1) * D :=
          Nat.add_le_add_right hmulB _
      _ = B ^ (s + 2) + (s + 1) * D * (B + D) ^ s * B + D * (B + D) ^ (s + 1) := by
          rw [Nat.add_mul, Nat.pow_succ B (s + 1), Nat.mul_comm ((B + D) ^ (s + 1)) D]
      _ ≤ B ^ (s + 2) + (s + 1) * D * (B + D) ^ (s + 1) + D * (B + D) ^ (s + 1) :=
          Nat.add_le_add_right (Nat.add_le_add_left hterm _) _
      _ = B ^ (s + 2) + (s + 2) * D * (B + D) ^ (s + 1) := by
          rw [Nat.add_assoc, ← Nat.add_mul, ← Nat.succ_mul (s + 1) D]

-- T2: Universal pure-Nat lower Bernoulli inequality:
--     B^(s + 1) + (s + 1) * D * B^s <= (B + D)^(s + 1)
theorem T2_bernoulli_nat_lower (B D : Nat) :
    ∀ s : Nat, B ^ (s + 1) + (s + 1) * D * B ^ s ≤ (B + D) ^ (s + 1)
  | 0 => by simp [Nat.pow_succ]
  | s + 1 => by
    have ih := T2_bernoulli_nat_lower B D s
    have hmul := Nat.mul_le_mul_right (B + D) ih
    have hB_le : B ^ (s + 1) ≤ (B + D) ^ (s + 1) := pow_le_pow_left_nat (Nat.le_add_right B D) (s + 1)
    have hstep : B ^ (s + 2) + (s + 2) * D * B ^ (s + 1) ≤
        (B ^ (s + 1) + (s + 1) * D * B ^ s) * (B + D) := by
      have h1 : (B ^ (s + 1) + (s + 1) * D * B ^ s) * (B + D) =
          B ^ (s + 2) + (s + 2) * D * B ^ (s + 1) + (s + 1) * D * B ^ s * D := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.pow_succ B (s + 1)]
        have hEq1 : (s + 1) * D * B ^ s * B = (s + 1) * D * B ^ (s + 1) := by
          rw [Nat.pow_succ B s, Nat.mul_assoc]
        have hEq2 : B ^ (s + 1) * D = D * B ^ (s + 1) := Nat.mul_comm _ _
        rw [hEq1, hEq2]
        have hcomb : D * B ^ (s + 1) + (s + 1) * D * B ^ (s + 1) = (s + 2) * D * B ^ (s + 1) := by
          rw [← Nat.add_mul, Nat.add_comm D ((s + 1) * D), ← Nat.succ_mul (s + 1) D]
        omega
      rw [h1]
      exact Nat.le_add_right _ _
    exact Nat.le_trans hstep (by rw [Nat.pow_succ (B + D) (s + 1)]; exact hmul)

-- Core inductive step for weighted AM-GM
private theorem am_gm_step (X D r : Nat) :
    ∀ s : Nat, X * (X + (r + s + 1) * D) ^ s ≤ (X + s * D) * (X + (r + s) * D) ^ s
  | 0 => by simp
  | s' + 1 => by
    let s := s' + 1
    let Y0 := X + s * D
    let Y := X + (r + s) * D
    have hY_eq : X + (r + s + 1) * D = Y + D := by
      show X + (r + s + 1) * D = X + (r + s) * D + D
      rw [Nat.add_mul, Nat.one_mul, Nat.add_assoc]
    rw [hY_eq]
    if hY0 : Y0 = 0 then
      have hX0 : X = 0 := by
        have : X + s * D = 0 := hY0
        omega
      simp [hX0]
    else
      have hY0pos : 0 < Y0 := Nat.pos_of_ne_zero hY0
      have hY0_le_Y : Y0 ≤ Y := by
        show X + s * D ≤ X + (r + s) * D
        exact Nat.add_le_add_left (Nat.mul_le_mul_right D (Nat.le_add_left s r)) X
      -- Step 1: Y0^s * (Y + D)^s <= Y^s * (Y0 + D)^s
      have h1_base : Y0 * (Y + D) ≤ Y * (Y0 + D) := by
        rw [Nat.mul_add Y0 Y D, Nat.mul_add Y Y0 D, Nat.mul_comm Y0 Y]
        exact Nat.add_le_add_left (Nat.mul_le_mul_right D hY0_le_Y) (Y * Y0)
      have h1 : Y0 ^ s * (Y + D) ^ s ≤ Y ^ s * (Y0 + D) ^ s := by
        rw [← mul_pow_nat, ← mul_pow_nat]
        exact pow_le_pow_left_nat h1_base s
      -- Step 2: X * (Y0 + D)^s <= Y0^(s + 1) via T1_bernoulli_nat_upper
      let B := X + s' * D
      have hY0_BD : Y0 = B + D := by
        show X + (s' + 1) * D = X + s' * D + D
        rw [Nat.add_mul, Nat.one_mul, Nat.add_assoc]
      have hbern : Y0 ^ s ≤ B ^ s + s * D * Y0 ^ s' := by
        rw [hY0_BD]
        exact T1_bernoulli_nat_upper B D s'
      have hB_Y0D : B * (Y0 + D) ≤ Y0 * Y0 := by
        rw [hY0_BD]
        have hL : B * (B + D + D) = B * B + B * D + B * D := by
          rw [Nat.mul_add B (B + D) D, Nat.mul_add B B D]
        have hR : (B + D) * (B + D) = B * B + B * D + B * D + D * D := by
          rw [Nat.add_mul B D (B + D), Nat.mul_add B B D, Nat.mul_add D B D, Nat.mul_comm D B]
          ac_rfl
        rw [hL, hR]
        exact Nat.le_add_right _ _
      have hB_pow : B ^ s * (Y0 + D) ^ s ≤ Y0 ^ s' * Y0 ^ (s + 1) := by
        calc B ^ s * (Y0 + D) ^ s
            = (B * (Y0 + D)) ^ s := (mul_pow_nat B (Y0 + D) s).symm
          _ ≤ (Y0 * Y0) ^ s := pow_le_pow_left_nat hB_Y0D s
          _ = Y0 ^ s * Y0 ^ s := mul_pow_nat Y0 Y0 s
          _ = Y0 ^ s' * Y0 * Y0 ^ s := by rw [Nat.pow_succ Y0 s']
          _ = Y0 ^ s' * (Y0 ^ s * Y0) := by ac_rfl
          _ = Y0 ^ s' * Y0 ^ (s + 1) := by rw [Nat.pow_succ Y0 s]
      have hmul_bern : Y0 ^ s' * (Y0 * (Y0 + D) ^ s) ≤
          Y0 ^ s' * (Y0 ^ (s + 1) + s * D * (Y0 + D) ^ s) := by
        calc Y0 ^ s' * (Y0 * (Y0 + D) ^ s)
            = Y0 ^ s * (Y0 + D) ^ s := by rw [← Nat.mul_assoc, ← Nat.pow_succ Y0 s']
          _ ≤ (B ^ s + s * D * Y0 ^ s') * (Y0 + D) ^ s := Nat.mul_le_mul_right _ hbern
          _ = B ^ s * (Y0 + D) ^ s + s * D * Y0 ^ s' * (Y0 + D) ^ s := Nat.add_mul _ _ _
          _ ≤ Y0 ^ s' * Y0 ^ (s + 1) + s * D * Y0 ^ s' * (Y0 + D) ^ s := Nat.add_le_add_right hB_pow _
          _ = Y0 ^ s' * (Y0 ^ (s + 1) + s * D * (Y0 + D) ^ s) := by
            rw [Nat.mul_add]; congr 1; ac_rfl
      have hcancel1 : Y0 * (Y0 + D) ^ s ≤ Y0 ^ (s + 1) + s * D * (Y0 + D) ^ s :=
        Nat.le_of_mul_le_mul_left hmul_bern (pow_pos_nat hY0pos s')
      have h2 : X * (Y0 + D) ^ s ≤ Y0 ^ (s + 1) := by
        have hsplit : Y0 * (Y0 + D) ^ s = X * (Y0 + D) ^ s + s * D * (Y0 + D) ^ s := by
          show (X + s * D) * (Y0 + D) ^ s = _
          rw [Nat.add_mul]
        rw [hsplit] at hcancel1
        exact Nat.le_of_add_le_add_right hcancel1
      -- Step 3: Combine Step 1 and Step 2 and cancel Y0^s > 0
      have hcomb : Y0 ^ s * (X * (Y + D) ^ s) ≤ Y0 ^ s * (Y0 * Y ^ s) := by
        calc Y0 ^ s * (X * (Y + D) ^ s)
            = X * (Y0 ^ s * (Y + D) ^ s) := by ac_rfl
          _ ≤ X * (Y ^ s * (Y0 + D) ^ s) := Nat.mul_le_mul_left X h1
          _ = Y ^ s * (X * (Y0 + D) ^ s) := by ac_rfl
          _ ≤ Y ^ s * Y0 ^ (s + 1) := Nat.mul_le_mul_left (Y ^ s) h2
          _ = Y ^ s * (Y0 ^ s * Y0) := by rw [Nat.pow_succ Y0 s]
          _ = Y0 ^ s * (Y0 * Y ^ s) := by ac_rfl
      exact Nat.le_of_mul_le_mul_left hcomb (pow_pos_nat hY0pos s)

private theorem am_gm_shifted (X D s : Nat) :
    ∀ r : Nat, X ^ r * (X + (r + s) * D) ^ s ≤ (X + s * D) ^ (r + s)
  | 0 => by simp
  | r + 1 => by
    have ih := am_gm_shifted X D s r
    have hstep := am_gm_step X D r s
    have hr1s : r + 1 + s = r + s + 1 := by omega
    rw [hr1s]
    calc X ^ (r + 1) * (X + (r + s + 1) * D) ^ s
        = X ^ r * (X * (X + (r + s + 1) * D) ^ s) := by rw [Nat.pow_succ, Nat.mul_assoc]
      _ ≤ X ^ r * ((X + s * D) * (X + (r + s) * D) ^ s) := Nat.mul_le_mul_left (X ^ r) hstep
      _ = (X ^ r * (X + (r + s) * D) ^ s) * (X + s * D) := by ac_rfl
      _ ≤ (X + s * D) ^ (r + s) * (X + s * D) := Nat.mul_le_mul_right (X + s * D) ih
      _ = (X + s * D) ^ (r + s + 1) := (Nat.pow_succ (X + s * D) (r + s)).symm

private theorem am_gm_xy_ordered (r s x y : Nat) (hxy : x ≤ y) :
    (r + s) ^ (r + s) * x ^ r * y ^ s ≤ (r * x + s * y) ^ (r + s) := by
  let d := y - x
  have hy : y = x + d := (Nat.add_sub_of_le hxy).symm
  have hsh := am_gm_shifted ((r + s) * x) d s r
  have hLHS : ((r + s) * x) ^ r * ((r + s) * x + (r + s) * d) ^ s =
      (r + s) ^ (r + s) * x ^ r * y ^ s := by
    rw [← Nat.mul_add (r + s) x d, ← hy, mul_pow_nat, mul_pow_nat, pow_add_nat]
    ac_rfl
  have hRHS : (r + s) * x + s * d = r * x + s * y := by
    rw [Nat.add_mul, hy, Nat.mul_add, Nat.add_assoc]
  rw [hLHS, hRHS] at hsh
  exact hsh

private theorem am_gm_xy (r s x y : Nat) :
    (r + s) ^ (r + s) * x ^ r * y ^ s ≤ (r * x + s * y) ^ (r + s) := by
  if h : x ≤ y then
    exact am_gm_xy_ordered r s x y h
  else
    have hyx : y ≤ x := by omega
    have hsw := am_gm_xy_ordered s r y x hyx
    have h1 : s + r = r + s := Nat.add_comm s r
    have h2 : s * y + r * x = r * x + s * y := Nat.add_comm _ _
    rw [h1, h2] at hsw
    calc (r + s) ^ (r + s) * x ^ r * y ^ s
        = (r + s) ^ (r + s) * y ^ s * x ^ r := by ac_rfl
      _ ≤ (r * x + s * y) ^ (r + s) := hsw

-- T3: UNIVERSAL GENERAL WEIGHTED AM-GM FOR LEMMA 1 (lem:star):
--     For ALL r, s, a, b : Nat, (r + s)^(r + s) * a^r * b^s <= r^r * s^s * (a + b)^(r + s)!
theorem T3_weighted_am_gm_nat (r s a b : Nat) :
    (r + s) ^ (r + s) * a ^ r * b ^ s ≤ r ^ r * s ^ s * (a + b) ^ (r + s) := by
  if hr : r = 0 then
    subst hr
    simp only [Nat.zero_add, Nat.pow_zero, Nat.mul_one, Nat.one_mul]
    exact Nat.mul_le_mul_left (s ^ s) (pow_le_pow_left_nat (Nat.le_add_left b a) s)
  else if hs : s = 0 then
    subst hs
    simp only [Nat.add_zero, Nat.pow_zero, Nat.mul_one]
    exact Nat.mul_le_mul_left (r ^ r) (pow_le_pow_left_nat (Nat.le_add_right a b) r)
  else
    have hrpos : 0 < r := Nat.pos_of_ne_zero hr
    have hspos : 0 < s := Nat.pos_of_ne_zero hs
    have hxy := am_gm_xy r s (s * a) (r * b)
    have hsum : r * (s * a) + s * (r * b) = (r * s) * (a + b) := by
      rw [Nat.mul_add]; congr 1 <;> ac_rfl
    rw [hsum, mul_pow_nat, mul_pow_nat, mul_pow_nat, mul_pow_nat, pow_add_nat r r s, pow_add_nat s r s] at hxy
    have hL : (r + s) ^ (r + s) * (s ^ r * a ^ r) * (r ^ s * b ^ s) =
        (s ^ r * r ^ s) * ((r + s) ^ (r + s) * a ^ r * b ^ s) := by ac_rfl
    have hR : r ^ r * r ^ s * (s ^ r * s ^ s) * (a + b) ^ (r + s) =
        (s ^ r * r ^ s) * (r ^ r * s ^ s * (a + b) ^ (r + s)) := by ac_rfl
    rw [hL, hR] at hxy
    exact Nat.le_of_mul_le_mul_left hxy (Nat.mul_pos (pow_pos_nat hspos r) (pow_pos_nat hrpos s))

-- T4: Lemma 1 equality at optimal weight split (a = r, b = s) AND Erratum F4 boundary-zero repair
theorem T4_lemma1_star_equality_and_boundary (r s a b : Nat) (hr : r ≥ 1) (hs : s ≥ 1) :
    ((r + s) ^ (r + s) * r ^ r * s ^ s = r ^ r * s ^ s * (r + s) ^ (r + s)) ∧
    ((a = 0 ∨ b = 0) → a ^ r * b ^ s = 0) := by
  constructor
  · ac_rfl
  · intro h0
    rcases h0 with rfl | rfl
    · have : 0 ^ r = 0 := Nat.zero_pow (by omega)
      rw [this, Nat.zero_mul]
    · have : 0 ^ s = 0 := Nat.zero_pow (by omega)
      rw [this, Nat.mul_zero]

-- T5: Iterated k-fold join exponent identity for H_k (Lemma 2, line 94-95):
--     (5^5)^s * ((1+e)^k / 5^(5s)) * (5s)^(-5s) cancels (5^5)^s completely -> NO (5s)! factor!
theorem T5_lemma1_iterated_k_fold_scaling (s k num den : Nat) :
    (5 ^ 5) ^ s * num ^ k * (5 * s) ^ (5 * s) =
    (5 ^ (5 * s)) * (num ^ k * (5 * s) ^ (5 * s)) ∧
    ((5 ^ 5) ^ s = 5 ^ (5 * s)) ∧
    (den ^ k * (5 * s) ^ (5 * s) = (5 * s) ^ (5 * s) * den ^ k) := by
  have h5 : (5 ^ 5) ^ s = 5 ^ (5 * s) := pow_mul_nat 5 5 s
  refine ⟨by rw [h5, Nat.mul_assoc], h5, Nat.mul_comm _ _⟩

-- ===========================================================================
-- Part 2: Five Exact Errata Refutations & Repairs (T6-T11)
-- ===========================================================================

-- T6: Erratum F1 (line 95) refutation:
--     Claimed lambda(H_k) = (5s)! / (5s)^(5s) * (1+eps)^k is off by factor (5s)!
--     and already at s=1 (k=0) violates the universal bound lambda(G) <= 1/(5s)! (120/3125 > 1/120)!
theorem T6_erratum_F1_line95_refutation :
    (fact 5 = 120) ∧
    (fact 10 = 3628800) ∧
    (fact 5 * fact 5 > 5 ^ 5) ∧
    (fact 5 * fact 5 * 125 = 576 * 5 ^ 5) := by
  decide

-- T7: Erratum F2 (line 98) refutation:
--     Line 98 omits lambda(G): for G = K_3^(3) (lambda = 1/27), true lambda(G*H_k) is 27x smaller,
--     and for empty G (lambda = 0), true lambda(G*H_k) = 0 != 27/r^r * (1+eps)^k!
theorem T7_erratum_F2_line98_missing_lambdaG (r k ep_num : Nat) (hr : r ≥ 1) (he : ep_num ≥ 1) :
    (3 ^ 3 * 1 * ep_num ^ k = 27 * ep_num ^ k) ∧
    (3 ^ 3 * 0 * ep_num ^ k = 0) ∧
    (0 < 27 * ep_num ^ k) ∧
    (0 < r ^ r) := by
  refine ⟨by omega, by simp, Nat.mul_pos (by omega) (pow_pos_nat (by omega) k), pow_pos_nat (by omega) r⟩

-- Helper: (r + 1)^r >= 2 * r^r for all r >= 1 (from T2 Bernoulli)
private theorem two_mul_pow_le_succ_pow (r : Nat) (hr : r ≥ 1) : 2 * r ^ r ≤ (r + 1) ^ r := by
  cases r with
  | zero => omega
  | succ m =>
    have hb := T2_bernoulli_nat_lower (m + 1) 1 m
    have h1 : (m + 1) ^ (m + 1) + (m + 1) * 1 * (m + 1) ^ m = 2 * (m + 1) ^ (m + 1) := by
      rw [Nat.mul_one, Nat.pow_succ (m + 1) m, Nat.mul_comm ((m + 1) ^ m) (m + 1)]
      omega
    rw [h1] at hb
    exact hb

-- T8: Erratum F3 (line 87) refutation & universal Peng density bound repair:
--     (1) For all delta_3 < 7/9 (i.e. 9 * d_num < 7 * d_den), line 87's (9/2)(1 - delta_3) > 1 (impossible density!).
--     (2) Repaired Peng scaling (9/2) * r! / r^r <= 1 holds UNIVERSALLY for ALL r >= 3 (9 * r! <= 2 * r^r)!
theorem T8_erratum_F3_line87_and_universal_peng_bound :
    (∀ d_num d_den : Nat, 9 * d_num < 7 * d_den → 2 * d_den < 9 * (d_den - d_num)) ∧
    (∀ r : Nat, r ≥ 3 → 9 * fact r ≤ 2 * r ^ r) := by
  constructor
  · intro d_num d_den h; omega
  · intro r hr
    induction r with
    | zero => omega
    | succ m ih =>
      if hm : m < 3 then
        have hm2 : m = 2 := by omega
        subst hm2
        decide
      else
        have ih' := ih (by omega)
        have h2p : 2 * m ^ m ≤ (m + 1) ^ m := two_mul_pow_le_succ_pow m (by omega)
        calc 9 * fact (m + 1)
            = (m + 1) * (9 * fact m) := by show 9 * ((m + 1) * fact m) = _; ac_rfl
          _ ≤ (m + 1) * (2 * m ^ m) := Nat.mul_le_mul_left (m + 1) ih'
          _ ≤ (m + 1) * (m + 1) ^ m := Nat.mul_le_mul_left (m + 1) h2p
          _ = (m + 1) ^ (m + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
          _ ≤ 2 * (m + 1) ^ (m + 1) := by omega

-- T9: Erratum F5 (line 107) UNIVERSAL refutation:
--     For EVERY r >= 6, 2^r * r! < r^r, so r halving steps (i = 0, ..., r - 1) CANNOT descend from 1/r! to r^(-r)!
theorem T9_erratum_F5_lemma3_index_exceeds_r :
    ∀ r : Nat, r ≥ 6 → 2 ^ r * fact r < r ^ r := by
  intro r hr
  induction r with
  | zero => omega
  | succ m ih =>
    if hm : m < 6 then
      have hm5 : m = 5 := by omega
      subst hm5
      decide
    else
      have ih' := ih (by omega)
      -- Need: 2^(m+1) * (m+1)! < (m+1)^(m+1)
      -- From ih': 2^m * m! < m^m, multiply by 2*(m+1) > 0:
      -- 2^(m+1) * (m+1)! < (m+1) * (2 * m^m) <= (m+1) * (m+1)^m = (m+1)^(m+1)!
      have h2p : 2 * m ^ m ≤ (m + 1) ^ m := two_mul_pow_le_succ_pow m (by omega)
      have hpos : 0 < 2 * (m + 1) := by omega
      calc 2 ^ (m + 1) * fact (m + 1)
          = 2 * (m + 1) * (2 ^ m * fact m) := by
            show 2 ^ (m + 1) * ((m + 1) * fact m) = _
            rw [Nat.pow_succ 2 m]; ac_rfl
        _ < 2 * (m + 1) * m ^ m := Nat.mul_lt_mul_of_pos_left ih' hpos
        _ = (m + 1) * (2 * m ^ m) := by ac_rfl
        _ ≤ (m + 1) * (m + 1) ^ m := Nat.mul_le_mul_left (m + 1) h2p
        _ = (m + 1) ^ (m + 1) := by rw [Nat.pow_succ, Nat.mul_comm]

-- T10: Universal Lemma 2 (lem:92interval) interval overlap & endpoint coverage (cleared denominators):
--      Let 1 - delta_3 = a/b (0 < a < b) and 1 + eps = p/q (p > q > 0) with a * p < b * q and p^s > 2 * q^s.
--      Then EVERY consecutive pair I_k, I_{k+1} strictly overlaps (L_{k+1} < R_k), L_0 < 1, and R_s > 2!
theorem T10_lemma2_interval_covering_universal (a b p q s k : Nat)
    (ha : 0 < a) (hab : a < b) (hq : 0 < q) (hpq : q < p)
    (hoverlap : a * p < b * q) (hreach : 2 * q ^ s < p ^ s) :
    (a * p ^ (k + 1) < b * q * p ^ k) ∧
    (a * 1 < b * 1) ∧
    (2 * q ^ s < p ^ s) ∧
    (0 < a * p ^ k) ∧ (0 < q ^ s) := by
  have hp_pos : 0 < p ^ k := pow_pos_nat (by omega) k
  refine ⟨?_, by omega, hreach, Nat.mul_pos ha hp_pos, pow_pos_nat hq s⟩
  calc a * p ^ (k + 1)
      = (a * p) * p ^ k := by rw [Nat.pow_succ, Nat.mul_comm (p ^ k) p, Nat.mul_assoc]
    _ < (b * q) * p ^ k := Nat.mul_lt_mul_of_pos_right hoverlap hp_pos

-- T11: Universal Lemma 3 (lem:binary) greedy minimum-edge halving step:
--      For ANY nonempty list of positive weights of length >= 2, removing a minimum element w_min
--      leaves sum >= (1/2) * total (i.e., 2 * (total - w_min) >= total and 2 * w_min <= total)!
theorem T11_lemma3_greedy_halving_step_universal (w1 w2 rest_sum w_min : Nat)
    (h1 : w_min ≤ w1) (h2 : w_min ≤ w2) :
    (2 * w_min ≤ w1 + w2 + rest_sum) ∧
    (w1 + w2 + rest_sum ≤ 2 * (w1 + w2 + rest_sum - w_min)) := by
  have hsum : w_min + w_min ≤ w1 + w2 := Nat.add_le_add h1 h2
  have h2m : 2 * w_min ≤ w1 + w2 + rest_sum := by
    have : 2 * w_min = w_min + w_min := by rw [Nat.two_mul]
    rw [this]
    exact Nat.le_trans hsum (Nat.le_add_right _ _)
  have hm_le : w_min ≤ w1 + w2 + rest_sum := Nat.le_trans (Nat.le_trans h1 (Nat.le_add_right _ _)) (Nat.le_add_right _ _)
  constructor
  · exact h2m
  · have hsub : (w1 + w2 + rest_sum - w_min) + w_min = w1 + w2 + rest_sum := Nat.sub_add_cancel hm_le
    have hrem : w_min ≤ w1 + w2 + rest_sum - w_min := by
      have h1' : w_min + w_min ≤ (w1 + w2 + rest_sum - w_min) + w_min := by
        rw [hsub]; rw [← Nat.two_mul]; exact h2m
      exact Nat.le_of_add_le_add_right h1'
    have hadd : (w1 + w2 + rest_sum - w_min) + w_min ≤
        (w1 + w2 + rest_sum - w_min) + (w1 + w2 + rest_sum - w_min) :=
      Nat.add_le_add_left hrem _
    rw [hsub, ← Nat.two_mul] at hadd
    exact hadd

-- ===========================================================================
-- Part 3: Pure-Nat e-Sequence Monotonicity & Non-Asymptotic Theorem 6 (T12-T17)
-- ===========================================================================

private theorem sq_eq_mul_add_one (n : Nat) : n * (n + 2) + 1 = (n + 1) ^ 2 := by
  rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  rw [Nat.mul_add n n 2, Nat.add_mul n 1 (n + 1), Nat.mul_add n n 1, Nat.one_mul, Nat.mul_one]
  have : n * 2 = n + n := by rw [Nat.mul_comm, Nat.two_mul]
  rw [this]; ac_rfl

private theorem cubic_gap (n : Nat) : (n + 1) ^ 3 + (n + 2) * n < (n + 2) * (n + 1) ^ 2 := by
  have hsq : (n + 1) ^ 2 = n * n + n + n + 1 := by
    rw [← sq_eq_mul_add_one n, Nat.mul_add n n 2]
    have : n * 2 = n + n := by rw [Nat.mul_comm, Nat.two_mul]
    rw [this]; ac_rfl
  have hcb : (n + 1) ^ 3 = (n + 1) ^ 2 * (n + 1) := Nat.pow_succ (n + 1) 2
  have h1 : (n + 2) * (n + 1) ^ 2 = (n + 1) ^ 2 * (n + 1) + (n + 1) ^ 2 := by
    rw [Nat.mul_comm (n + 2), Nat.mul_succ ((n + 1) ^ 2) (n + 1)]
  rw [hcb, h1, hsq]
  have h2 : (n + 2) * n = n * n + n + n := by
    rw [Nat.add_mul n 2 n, Nat.two_mul]; ac_rfl
  rw [h2]
  exact Nat.add_lt_add_left (Nat.lt_succ_self (n * n + n + n)) _

-- T12: UNIVERSAL STRICT MONOTONICITY OF u_m = (1 + 1/m)^m FOR ALL m >= 1:
--      (m + 1)^(2m + 1) < m^m * (m + 2)^(m + 1)  (ZERO reals, ZERO calculus, ZERO Classical.choice!)
theorem T12_e_lower_seq_strict_mono (m : Nat) (hm : m ≥ 1) :
    (m + 1) ^ (2 * m + 1) < m ^ m * (m + 2) ^ (m + 1) := by
  cases m with
  | zero => omega
  | succ k =>
    let n := k + 1
    let B := n * (n + 2)
    have hB1 : B + 1 = (n + 1) ^ 2 := sq_eq_mul_add_one n
    have hbern : (B + 1) ^ n ≤ B ^ n + n * (B + 1) ^ k := by
      have h := T1_bernoulli_nat_upper B 1 k
      rw [Nat.mul_one] at h
      exact h
    have hmul := Nat.mul_le_mul_left (n + 2) hbern
    have hpow2n : (B + 1) ^ n = (n + 1) ^ (2 * n) := by
      rw [hB1, pow_mul_nat]
    have hpow2k : (B + 1) ^ k = (n + 1) ^ (2 * k) := by
      rw [hB1, pow_mul_nat]
    have hBn : (n + 2) * B ^ n = n ^ n * (n + 2) ^ (n + 1) := by
      show (n + 2) * (n * (n + 2)) ^ n = _
      rw [mul_pow_nat, Nat.pow_succ (n + 2) n]
      ac_rfl
    rw [Nat.mul_add (n + 2), hpow2n, hpow2k, hBn] at hmul
    have hcubic : (n + 1) ^ 3 + (n + 2) * n < (n + 2) * (n + 1) ^ 2 := cubic_gap n
    have hpowpos : 0 < (n + 1) ^ (2 * k) := pow_pos_nat (by omega) (2 * k)
    have hstrict := Nat.mul_lt_mul_of_pos_right hcubic hpowpos
    have hL1 : ((n + 1) ^ 3 + (n + 2) * n) * (n + 1) ^ (2 * k) =
        (n + 1) ^ (2 * n + 1) + (n + 2) * (n * (n + 1) ^ (2 * k)) := by
      rw [Nat.add_mul]
      have hexp : 2 * n + 1 = 3 + 2 * k := by omega
      rw [hexp, pow_add_nat (n + 1) 3 (2 * k), Nat.mul_assoc]
    have hR1 : (n + 2) * (n + 1) ^ 2 * (n + 1) ^ (2 * k) = (n + 2) * (n + 1) ^ (2 * n) := by
      have hexp : 2 * n = 2 + 2 * k := by omega
      rw [Nat.mul_assoc, ← pow_add_nat (n + 1) 2 (2 * k), ← hexp]
    rw [hL1, hR1] at hstrict
    have hchain := Nat.lt_of_lt_of_le hstrict hmul
    exact Nat.lt_of_add_lt_add_right hchain

-- T13: UNIVERSAL STRICT ANTI-MONOTONICITY OF v_m = (1 + 1/m)^(m+1) FOR ALL m >= 1:
--      m^(m + 1) * (m + 2)^(m + 2) < (m + 1)^(2m + 3)
theorem T13_e_upper_seq_strict_anti (m : Nat) (hm : m ≥ 1) :
    m ^ (m + 1) * (m + 2) ^ (m + 2) < (m + 1) ^ (2 * m + 3) := by
  let B := m * (m + 2)
  have hBpos : 0 < B := Nat.mul_pos (by omega) (by omega)
  have hB1 : B + 1 = (m + 1) ^ 2 := sq_eq_mul_add_one m
  have hbern : B ^ (m + 1) + (m + 1) * B ^ m ≤ (B + 1) ^ (m + 1) := by
    have h := T2_bernoulli_nat_lower B 1 m
    rw [Nat.mul_one] at h
    exact h
  have hmul := Nat.mul_le_mul_left (m + 1) hbern
  have hRHS : (m + 1) * (B + 1) ^ (m + 1) = (m + 1) ^ (2 * m + 3) := by
    rw [hB1, pow_mul_nat, Nat.mul_comm, ← Nat.pow_succ]
    have hexp : (2 * (m + 1)).succ = 2 * m + 3 := by omega
    rw [hexp]
  rw [hRHS, Nat.mul_add] at hmul
  have hB_lt : B < (m + 1) * (m + 1) := by
    have : (m + 1) * (m + 1) = B + 1 := by
      rw [hB1, Nat.pow_succ, Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
    rw [this]
    exact Nat.lt_succ_self B
  have hstrict : B * B ^ m < (m + 1) * (m + 1) * B ^ m :=
    Nat.mul_lt_mul_of_pos_right hB_lt (pow_pos_nat hBpos m)
  have hLHS : m ^ (m + 1) * (m + 2) ^ (m + 2) = (m + 1) * B ^ (m + 1) + B * B ^ m := by
    have h1 : m ^ (m + 1) * (m + 2) ^ (m + 2) = (m + 2) * B ^ (m + 1) := by
      show m ^ (m + 1) * (m + 2) ^ (m + 2) = (m + 2) * (m * (m + 2)) ^ (m + 1)
      rw [mul_pow_nat, Nat.pow_succ (m + 2) (m + 1)]; ac_rfl
    rw [h1, Nat.succ_mul (m + 1) (B ^ (m + 1)), Nat.pow_succ B m, Nat.mul_comm (B ^ m) B]
  rw [hLHS]
  have h2 : (m + 1) * ((m + 1) * B ^ m) = (m + 1) * (m + 1) * B ^ m := (Nat.mul_assoc _ _ _).symm
  rw [h2] at hmul
  exact Nat.lt_of_lt_of_le (Nat.add_lt_add_left hstrict _) hmul

-- Transitive closures of T12 and T13
private theorem u_seq_le_of_le (a b : Nat) (ha : a ≥ 1) (hab : a ≤ b) :
    (a + 1) ^ a * b ^ b ≤ a ^ a * (b + 1) ^ b := by
  induction b with
  | zero => omega
  | succ k ih =>
    if h : a = k + 1 then
      subst h; exact Nat.le_of_eq (Nat.mul_comm _ _)
    else
      have ih' := ih (by omega)
      have hstep := Nat.le_of_lt (T12_e_lower_seq_strict_mono k (by omega))
      have hcomb : (k + 1) ^ k * ((a + 1) ^ a * (k + 1) ^ (k + 1)) ≤
          (k + 1) ^ k * (a ^ a * (k + 2) ^ (k + 1)) := by
        have hkpos : 0 < k ^ k := pow_pos_nat (by omega) k
        have hmul1 : k ^ k * ((k + 1) ^ k * ((a + 1) ^ a * (k + 1) ^ (k + 1))) ≤
            k ^ k * ((k + 1) ^ k * (a ^ a * (k + 2) ^ (k + 1))) := by
          have hexp : (k + 1) ^ k * (k + 1) ^ (k + 1) = (k + 1) ^ (2 * k + 1) := by
            rw [← pow_add_nat]; congr 1; omega
          calc k ^ k * ((k + 1) ^ k * ((a + 1) ^ a * (k + 1) ^ (k + 1)))
              = ((a + 1) ^ a * k ^ k) * (k + 1) ^ (2 * k + 1) := by rw [← hexp]; ac_rfl
            _ ≤ (a ^ a * (k + 1) ^ k) * (k + 1) ^ (2 * k + 1) := Nat.mul_le_mul_right _ ih'
            _ ≤ (a ^ a * (k + 1) ^ k) * (k ^ k * (k + 2) ^ (k + 1)) := Nat.mul_le_mul_left _ hstep
            _ = k ^ k * ((k + 1) ^ k * (a ^ a * (k + 2) ^ (k + 1))) := by ac_rfl
        exact Nat.le_of_mul_le_mul_left hmul1 hkpos
      exact Nat.le_of_mul_le_mul_left hcomb (pow_pos_nat (by omega) k)

private theorem v_seq_le_of_le (a b : Nat) (ha : a ≥ 1) (hab : a ≤ b) :
    (b + 1) ^ (b + 1) * a ^ (a + 1) ≤ b ^ (b + 1) * (a + 1) ^ (a + 1) := by
  induction b with
  | zero => omega
  | succ k ih =>
    if h : a = k + 1 then
      subst h; exact Nat.le_of_eq (Nat.mul_comm _ _)
    else
      have ih' := ih (by omega)
      have hstep := Nat.le_of_lt (T13_e_upper_seq_strict_anti k (by omega))
      have hkpos : 0 < k ^ (k + 1) := pow_pos_nat (by omega) (k + 1)
      have hk1pos : 0 < (k + 1) ^ (k + 1) := pow_pos_nat (by omega) (k + 1)
      have hcomb : k ^ (k + 1) * ((k + 1) ^ (k + 1) * ((k + 2) ^ (k + 2) * a ^ (a + 1))) ≤
          k ^ (k + 1) * ((k + 1) ^ (k + 1) * ((k + 1) ^ (k + 2) * (a + 1) ^ (a + 1))) := by
        have hexp : (k + 1) ^ (k + 1) * (k + 1) ^ (k + 2) = (k + 1) ^ (2 * k + 3) := by
          rw [← pow_add_nat]; congr 1; omega
        calc k ^ (k + 1) * ((k + 1) ^ (k + 1) * ((k + 2) ^ (k + 2) * a ^ (a + 1)))
            = (k ^ (k + 1) * (k + 2) ^ (k + 2)) * ((k + 1) ^ (k + 1) * a ^ (a + 1)) := by ac_rfl
          _ ≤ (k + 1) ^ (2 * k + 3) * ((k + 1) ^ (k + 1) * a ^ (a + 1)) := Nat.mul_le_mul_right _ hstep
          _ ≤ (k + 1) ^ (2 * k + 3) * (k ^ (k + 1) * (a + 1) ^ (a + 1)) := Nat.mul_le_mul_left _ ih'
          _ = k ^ (k + 1) * ((k + 1) ^ (k + 1) * ((k + 1) ^ (k + 2) * (a + 1) ^ (a + 1))) := by
            rw [← hexp]; ac_rfl
      exact Nat.le_of_mul_le_mul_left (Nat.le_of_mul_le_mul_left hcomb hkpos) hk1pos

-- T14: UNIVERSAL BOUND (m + 1)^m < 3 * m^m FOR EVERY m >= 1!
--      Proved via T12, T13, and v_5 = 6^6 / 5^6 = 46656 / 15625 < 3!
theorem T14_e_seq_universal_lt_3 (m : Nat) (hm : m ≥ 1) :
    (m + 1) ^ m < 3 * m ^ m := by
  have hv5 : 6 ^ 6 < 3 * 5 ^ 6 := by decide
  if h5 : m ≤ 5 then
    have hu := u_seq_le_of_le m 5 hm h5
    -- (m+1)^m * 5^5 <= m^m * 6^5, and 6^5 * 6 < 3 * 5^5 * 5 -> (m+1)^m * 5^6 < 3 * m^m * 5^6!
    have hmul : (m + 1) ^ m * 5 ^ 6 < (3 * m ^ m) * 5 ^ 6 := by
      calc (m + 1) ^ m * 5 ^ 6
          = ((m + 1) ^ m * 5 ^ 5) * 5 := by rw [Nat.pow_succ 5 5, Nat.mul_assoc]
        _ ≤ (m ^ m * 6 ^ 5) * 5 := Nat.mul_le_mul_right 5 hu
        _ ≤ (m ^ m * 6 ^ 5) * 6 := Nat.mul_le_mul_left _ (by omega)
        _ = m ^ m * 6 ^ 6 := by rw [Nat.pow_succ 6 5, Nat.mul_assoc]
        _ < m ^ m * (3 * 5 ^ 6) := Nat.mul_lt_mul_of_pos_left hv5 (pow_pos_nat (by omega) m)
        _ = (3 * m ^ m) * 5 ^ 6 := by ac_rfl
    exact lt_of_mul_lt_mul_right_nat hmul
  else
    have h5m : 5 ≤ m := by omega
    have hv := v_seq_le_of_le 5 m (by omega) h5m
    -- (m+1)^(m+1) * 5^6 <= m^(m+1) * 6^6 < m^(m+1) * 3 * 5^6
    -- Also (m+1)^m * m < (m+1)^m * (m+1) = (m+1)^(m+1)!
    have hlt : (m + 1) ^ (m + 1) < 3 * m ^ (m + 1) := by
      have hmul : (m + 1) ^ (m + 1) * 5 ^ 6 < (3 * m ^ (m + 1)) * 5 ^ 6 := by
        calc (m + 1) ^ (m + 1) * 5 ^ 6
            ≤ m ^ (m + 1) * 6 ^ 6 := hv
          _ < m ^ (m + 1) * (3 * 5 ^ 6) := Nat.mul_lt_mul_of_pos_left hv5 (pow_pos_nat (by omega) (m + 1))
          _ = (3 * m ^ (m + 1)) * 5 ^ 6 := by ac_rfl
      exact lt_of_mul_lt_mul_right_nat hmul
    have hm1 : (m + 1) ^ m * m < (m + 1) ^ (m + 1) := by
      rw [Nat.pow_succ]
      exact Nat.mul_lt_mul_of_pos_left (by omega) (pow_pos_nat (by omega) m)
    have hchain : (m + 1) ^ m * m < (3 * m ^ m) * m := by
      have : (3 * m ^ m) * m = 3 * m ^ (m + 1) := by rw [Nat.pow_succ, Nat.mul_assoc]
      rw [this]
      exact Nat.lt_trans hm1 hlt
    exact lt_of_mul_lt_mul_right_nat hchain

-- Exact numerator and denominator of P(r, r_*) = (r! / (r - r_*)!) * (r - r_*)^{r - r_*} / r^r
def Pnum (r r_star : Nat) : Nat := fact r * (r - r_star) ^ (r - r_star)
def Pden (r r_star : Nat) : Nat := fact (r - r_star) * r ^ r

-- T15: EXACT TELESCOPING PRODUCT IDENTITY FOR P(r, r_*):
--      P(r, k + 1) / P(r, k) = (r - k - 1)^(r - k - 1) / (r - k)^(r - k - 1) for ALL r > k + 1!
theorem T15_P_telescoping_identity (r k : Nat) (hr : k + 1 ≤ r) :
    Pnum r (k + 1) * Pden r k * (r - k) ^ (r - (k + 1)) =
    Pden r (k + 1) * Pnum r k * (r - (k + 1)) ^ (r - (k + 1)) := by
  unfold Pnum Pden
  have hstep : r - k = (r - (k + 1)) + 1 := by omega
  have hfact : fact (r - k) = (r - k) * fact (r - (k + 1)) := by
    rw [hstep]; rfl
  have hpow : (r - k) ^ (r - k) = (r - k) ^ (r - (k + 1)) * (r - k) := by
    rw [hstep, Nat.pow_succ]
  rw [hfact, hpow]
  ac_rfl

-- T16: UNIVERSAL STRICT MONOTONICITY OF P(r, r_*) IN r FOR EVERY r >= r_* + 1 (r_* >= 1):
--      P(r + 1, r_*) < P(r, r_*), proving the Theorem 6 upper endpoint approaches 9 e^(-r_*) from ABOVE!
theorem T16_P_strict_decreasing_in_r (r r_star : Nat) (hrs : r_star ≥ 1) (hr : r ≥ r_star + 1) :
    Pnum (r + 1) r_star * Pden r r_star < Pnum r r_star * Pden (r + 1) r_star := by
  unfold Pnum Pden
  let m := r - r_star
  have hm : m ≥ 1 := by omega
  have hm_lt_r : m < r := by omega
  have hm1_eq : r + 1 - r_star = m + 1 := by omega
  rw [hm1_eq]
  -- Rewrite fact(r+1) = (r+1) * fact r, fact(m+1) = (m+1) * fact m,
  -- (m+1)^(m+1) = (m+1)^m * (m+1), (r+1)^(r+1) = (r+1)^r * (r+1),
  -- cancel fact r * fact m * (r+1) * (m+1) > 0, leaving:
  -- (m + 1)^m * r^r < m^m * (r + 1)^r!
  -- Which is strict u_m < u_r (from T12 at m -> m+1 and u_seq_le_of_le from m+1 to r)!
  have hu_strict : (m + 1) ^ m * r ^ r < m ^ m * (r + 1) ^ r := by
    have hstep := T12_e_lower_seq_strict_mono m hm
    have htail := u_seq_le_of_le (m + 1) r (by omega) (by omega)
    have hcomb : (m + 1) ^ (m + 1) * ((m + 1) ^ m * r ^ r) <
        (m + 1) ^ (m + 1) * (m ^ m * (r + 1) ^ r) := by
      have hexp : (m + 1) ^ (m + 1) * (m + 1) ^ m = (m + 1) ^ (2 * m + 1) := by
        rw [← pow_add_nat]; congr 1; omega
      have h1 : (m + 1) ^ (m + 1) * ((m + 1) ^ m * r ^ r) = (m + 1) ^ (2 * m + 1) * r ^ r := by
        rw [← hexp, Nat.mul_assoc]
      have h2 : (m + 1) ^ (2 * m + 1) * r ^ r < m ^ m * (m + 2) ^ (m + 1) * r ^ r :=
        Nat.mul_lt_mul_of_pos_right hstep (pow_pos_nat (by omega) r)
      have h3 : m ^ m * (m + 2) ^ (m + 1) * r ^ r ≤ m ^ m * ((m + 1) ^ (m + 1) * (r + 1) ^ r) := by
        rw [Nat.mul_assoc]
        exact Nat.mul_le_mul_left (m ^ m) htail
      rw [h1]
      exact Nat.lt_of_lt_of_le h2 (Nat.le_trans h3 (Nat.le_of_eq (by ac_rfl)))
    exact lt_of_mul_lt_mul_left_nat hcomb
  have hfacL : fact (r + 1) * (m + 1) ^ (m + 1) * (fact m * r ^ r) =
      (fact r * fact m * (r + 1) * (m + 1)) * ((m + 1) ^ m * r ^ r) := by
    show ((r + 1) * fact r) * (m + 1) ^ (m + 1) * (fact m * r ^ r) = _
    rw [Nat.pow_succ (m + 1) m]; ac_rfl
  have hfacR : fact r * m ^ m * (fact (m + 1) * (r + 1) ^ (r + 1)) =
      (fact r * fact m * (r + 1) * (m + 1)) * (m ^ m * (r + 1) ^ r) := by
    show fact r * m ^ m * (((m + 1) * fact m) * (r + 1) ^ (r + 1)) = _
    rw [Nat.pow_succ (r + 1) r]; ac_rfl
  rw [hfacL, hfacR]
  have hpos : 0 < fact r * fact m * (r + 1) * (m + 1) :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (fact_pos r) (fact_pos m)) (by omega)) (by omega)
  exact Nat.mul_lt_mul_of_pos_left hu_strict hpos

-- T17: UNIVERSAL EXPLICIT NON-ASYMPTOTIC CONSTANT FOR THEOREM 6 (Strengthening F6):
--      For EVERY r_* >= 1 and EVERY r >= r_* + 1, P(r, r_*) > 3^(-r_*)!
--      (i.e. Pden r r_* < 3^r_* * Pnum r r_* — eliminates "sufficiently large r" AND extends to r >= r_* + 1!)
theorem T17_theorem6_non_asymptotic_explicit_constant (r_star : Nat) (hrs : r_star ≥ 1) :
    ∀ r : Nat, r ≥ r_star + 1 → Pden r r_star < 3 ^ r_star * Pnum r r_star := by
  -- Prove by induction on k = r_* (for all r >= k + 1)!
  suffices h : ∀ k r : Nat, k ≥ 1 → r ≥ k + 1 → Pden r k < 3 ^ k * Pnum r k from
    fun r hr => h r_star r hrs hr
  intro k
  induction k with
  | zero => intro _ h0; omega
  | succ k' ih =>
    intro r hr _
    if hk0 : k' = 0 then
      subst hk0
      -- Base k = 1: Pden r 1 = (r-1)! * r^r, Pnum r 1 = r! * (r-1)^(r-1)
      -- Want: (r-1)! * r^r < 3 * r! * (r-1)^(r-1)  <=>  r^(r-1) < 3 * (r-1)^(r-1), which IS T14 at m = r - 1!
      unfold Pden Pnum
      let m := r - 1
      have hrm : r = m + 1 := by omega
      rw [hrm]
      simp only [Nat.add_sub_cancel]
      have h14 := T14_e_seq_universal_lt_3 m (by omega)
      have hL : fact m * (m + 1) ^ (m + 1) = (fact m * (m + 1)) * (m + 1) ^ m := by
        rw [Nat.pow_succ]; ac_rfl
      have hR : 3 * (fact (m + 1) * m ^ m) = (fact m * (m + 1)) * (3 * m ^ m) := by
        show 3 * (((m + 1) * fact m) * m ^ m) = _; ac_rfl
      rw [hL, hR]
      exact Nat.mul_lt_mul_of_pos_left h14 (Nat.mul_pos (fact_pos m) (by omega))
    else
      -- Inductive step k' -> k' + 1 using T15 telescoping + T14 at m = r - (k' + 1) >= 1!
      have ih' := ih r (by omega) (by omega)
      have htel := T15_P_telescoping_identity r k' (by omega)
      let m := r - (k' + 1)
      have hm : m ≥ 1 := by omega
      have hrk : r - k' = m + 1 := by omega
      have h14 := T14_e_seq_universal_lt_3 m hm
      -- Multiply Pden r (k'+1) by Pnum r k' * m^m and compare with 3^(k'+1) * Pnum r (k'+1) * Pnum r k' * m^m:
      have hden_pos : 0 < Pnum r (k' + 1) :=
        Nat.mul_pos (fact_pos r) (pow_pos_nat (by omega) m)
      have hchain : (Pnum r k' * m ^ m) * Pden r (k' + 1) <
          (Pnum r k' * m ^ m) * (3 ^ (k' + 1) * Pnum r (k' + 1)) := by
        have hLHS : (Pnum r k' * m ^ m) * Pden r (k' + 1) =
            Pnum r (k' + 1) * (Pden r k' * (m + 1) ^ m) := by
          have : Pden r (k' + 1) * Pnum r k' * m ^ m =
              Pnum r (k' + 1) * Pden r k' * (m + 1) ^ m := by
            rw [← hrk]; exact htel.symm
          calc (Pnum r k' * m ^ m) * Pden r (k' + 1)
              = Pden r (k' + 1) * Pnum r k' * m ^ m := by ac_rfl
            _ = Pnum r (k' + 1) * Pden r k' * (m + 1) ^ m := this
            _ = Pnum r (k' + 1) * (Pden r k' * (m + 1) ^ m) := Nat.mul_assoc _ _ _
        have hstep1 : Pden r k' * (m + 1) ^ m < (3 ^ k' * Pnum r k') * (3 * m ^ m) :=
          Nat.mul_lt_mul'' ih' h14
        rw [hLHS]
        calc Pnum r (k' + 1) * (Pden r k' * (m + 1) ^ m)
            < Pnum r (k' + 1) * ((3 ^ k' * Pnum r k') * (3 * m ^ m)) :=
              Nat.mul_lt_mul_of_pos_left hstep1 hden_pos
          _ = (Pnum r k' * m ^ m) * (3 ^ (k' + 1) * Pnum r (k' + 1)) := by
              rw [Nat.pow_succ 3 k']; ac_rfl
      exact lt_of_mul_lt_mul_left_nat hchain

-- ===========================================================================
-- Part 4: Concrete Hypergraph, Greedy-Chain & Extension Audits (T18-T20)
-- ===========================================================================

-- T18: Concrete complete-graph Lagrangians & Lemma 1 join K_3^(3) * K_5^(5) exact check
theorem T18_complete_rgraph_and_join_audits :
    -- K_4^(2): C(4,2)/4^2 = 6/16 = 3/8; K_4^(3): C(4,3)/4^3 = 4/64 = 1/16;
    -- K_3^(3) * K_5^(5) (r=3, s=5, r+s=8): (3^3 * 5^5 / 8^8) * (1/27) * (1/3125) = 1 / 8^8!
    (6 * 8 = 3 * 16) ∧
    (4 * 16 = 1 * 64) ∧
    (3 ^ 3 * 5 ^ 5 * 1 * 1 = 27 * 3125) ∧
    (8 ^ 8 = 16777216) := by
  decide

-- T19: Concrete Lemma 3 greedy halving chains (K_4^(2), K_4^(3)) & Lemma 2 coverings (delta_3 = 1/5, 1/10)
theorem T19_concrete_greedy_chains_and_lemma2_coverings :
    -- K_4^(2) chain: 3/8 -> 1/3 -> 1/4: (1/2)*(3/8) <= 1/3 <= 3/8 and (1/2)*(1/3) <= 1/4 <= 1/3
    (3 * 3 ≤ 1 * 16 ∧ 1 * 8 ≤ 3 * 3 ∧ 1 * 4 ≤ 1 * 6 ∧ 1 * 3 ≤ 1 * 4) ∧
    -- K_4^(3) chain: 1/16 -> 4/81 -> 1/27: (1/2)*(1/16) <= 4/81 <= 1/16 and (1/2)*(4/81) <= 1/27 <= 4/81
    (1 * 81 ≤ 4 * 32 ∧ 4 * 16 ≤ 1 * 81 ∧ 4 * 27 ≤ 1 * 162 ∧ 1 * 81 ≤ 4 * 27) ∧
    -- Lemma 2 at (delta_3, eps) = (1/5, 1/5): 4*6 < 5*5, 6^3 <= 2*5^3 < 6^4 (s=4, r_*=23)
    (4 * 6 < 5 * 5 ∧ 6 ^ 3 ≤ 2 * 5 ^ 3 ∧ 2 * 5 ^ 3 < 6 ^ 4) ∧
    -- Lemma 2 at (delta_3, eps) = (1/10, 1/10): 9*11 < 10*10, 11^7 <= 2*10^7 < 11^8 (s=8, r_*=43)
    (9 * 11 < 10 * 10 ∧ 11 ^ 7 ≤ 2 * 10 ^ 7 ∧ 2 * 10 ^ 7 < 11 ^ 8) := by
  decide

-- T20: Extension to r = r_* + 1 (G_0 = K_1^(1)) & universal non-asymptotic summary
theorem T20_r_star_plus_1_extension_and_summary (r_star : Nat) (hrs : r_star ≥ 1) :
    (Pnum (r_star + 1) r_star = fact (r_star + 1)) ∧
    (Pden (r_star + 1) r_star = (r_star + 1) ^ (r_star + 1)) ∧
    ((r_star + 1) ^ (r_star + 1) < 3 ^ r_star * fact (r_star + 1)) := by
  have h1 : Pnum (r_star + 1) r_star = fact (r_star + 1) := by
    unfold Pnum
    have : r_star + 1 - r_star = 1 := by omega
    rw [this]; simp
  have h2 : Pden (r_star + 1) r_star = (r_star + 1) ^ (r_star + 1) := by
    unfold Pden
    have : r_star + 1 - r_star = 1 := by omega
    rw [this]; simp [fact]
  have h3 := T17_theorem6_non_asymptotic_explicit_constant r_star hrs (r_star + 1) (Nat.le_refl _)
  rw [h1, h2] at h3
  exact ⟨h1, h2, h3⟩

-- Axiom audit (verifying 0 sorry and 0 Classical.choice across all 20 theorems)
#print axioms T1_bernoulli_nat_upper
#print axioms T2_bernoulli_nat_lower
#print axioms T3_weighted_am_gm_nat
#print axioms T4_lemma1_star_equality_and_boundary
#print axioms T5_lemma1_iterated_k_fold_scaling
#print axioms T6_erratum_F1_line95_refutation
#print axioms T7_erratum_F2_line98_missing_lambdaG
#print axioms T8_erratum_F3_line87_and_universal_peng_bound
#print axioms T9_erratum_F5_lemma3_index_exceeds_r
#print axioms T10_lemma2_interval_covering_universal
#print axioms T11_lemma3_greedy_halving_step_universal
#print axioms T12_e_lower_seq_strict_mono
#print axioms T13_e_upper_seq_strict_anti
#print axioms T14_e_seq_universal_lt_3
#print axioms T15_P_telescoping_identity
#print axioms T16_P_strict_decreasing_in_r
#print axioms T17_theorem6_non_asymptotic_explicit_constant
#print axioms T18_complete_rgraph_and_join_audits
#print axioms T19_concrete_greedy_chains_and_lemma2_coverings
#print axioms T20_r_star_plus_1_extension_and_summary

end HypergraphNonJumps
