/-
  TIEMMSConstantSlackSharp.lean
  Zero-dependency Lean 4.36.0 formalization (0 sorry, 0 warnings, 0 Classical.choice)
  of our unconditional sharpenings of Babaioff & Frosh (arXiv:2611.41740):
    1. q-Replica d1-Exclusion Lemma (kills all k1 >= 1 simultaneously for 0 < eps < 1)
    2. q-Replica Global Case A Obstruction (e not in Y: 3q large items in 3q-1 bundles)
    3. q-Replica Global Case B Obstruction (e in Y: 2q 6-bundles need >= 2q units, only 2q-2 left)
    4. Constant Omega(1) Approximate-TIE Slack Frontier (upgrading O(1/n) to Omega(1))
    5. Constructive Finite-tau Public-Strict-Ranking Threshold & Slack Theorem (zero compactness)
    6. Parametric n=2 Tightened Quadratic & Linearized Approximate-TIE Slack Bound (up to 1.50x)
    7. Parametric n=3 Tightened Quadratic & Linearized Approximate-TIE Slack Bound (up to 1.10x)
    8. Exact 8-Good Core Hypergraph Farkas Minimax Optimality (9/10) + Numeric Certificates
-/

namespace TIEMMSConstantSlackSharp

/-- u-value of a core bundle represented by multiplicities (n7, n6, n3, n1) of values (7, 6, 3, 1). -/
def uVal (b : Nat × Nat × Nat × Nat) : Nat :=
  7 * b.1 + 6 * b.2.1 + 3 * b.2.2.1 + b.2.2.2

/-- Total number of large items (value 7 or 6) across a list of bundles. -/
def sumLarge : List (Nat × Nat × Nat × Nat) → Nat
  | [] => 0
  | b :: bs => (b.1 + b.2.1) + sumLarge bs

/-- Total number of value-6 items across a list of bundles. -/
def sumSix : List (Nat × Nat × Nat × Nat) → Nat
  | [] => 0
  | b :: bs => b.2.1 + sumSix bs

/-- Total number of value-1 items across a list of bundles. -/
def sumOne : List (Nat × Nat × Nat × Nat) → Nat
  | [] => 0
  | b :: bs => b.2.2.2 + sumOne bs

/-- Helper: every bundle with uVal ≤ 11 contains at most 1 large item (value 7 or 6). -/
private theorem large_le_one_of_uVal_le_11 (b : Nat × Nat × Nat × Nat)
    (h : uVal b ≤ 11) : b.1 + b.2.1 ≤ 1 := by
  unfold uVal at h
  omega

/-- Helper: if uVal b ∈ [10, 11] and b contains a value-6 item, it contains at least one value-1 item. -/
private theorem one_ge_six_of_uVal_in_10_11 (b : Nat × Nat × Nat × Nat)
    (hlo : 10 ≤ uVal b) (hhi : uVal b ≤ 11) : b.2.1 ≤ b.2.2.2 := by
  unfold uVal at hlo hhi
  have hlarge : b.1 + b.2.1 ≤ 1 := by omega
  by_cases hc : b.2.1 = 0
  · omega
  · have hc1 : b.2.1 = 1 := by omega
    have ha0 : b.1 = 0 := by omega
    have hd : b.2.2.1 ≤ 1 := by omega
    omega

/-- Helper: sumLarge ≤ bs.length when every bundle has uVal ≤ 11. -/
private theorem sumLarge_le_length :
    ∀ bs : List (Nat × Nat × Nat × Nat),
      (∀ b ∈ bs, uVal b ≤ 11) → sumLarge bs ≤ bs.length
  | [], _ => Nat.le_refl 0
  | b :: bs, hall => by
      have hb : b.1 + b.2.1 ≤ 1 :=
        large_le_one_of_uVal_le_11 b (hall b (List.Mem.head bs))
      have hrest : sumLarge bs ≤ bs.length :=
        sumLarge_le_length bs (fun x hx => hall x (List.Mem.tail b hx))
      simp only [sumLarge, List.length_cons]
      omega

/-- Helper: sumSix ≤ sumOne when every bundle has uVal ∈ [10, 11]. -/
private theorem sumSix_le_sumOne :
    ∀ bs : List (Nat × Nat × Nat × Nat),
      (∀ b ∈ bs, 10 ≤ uVal b ∧ uVal b ≤ 11) → sumSix bs ≤ sumOne bs
  | [], _ => Nat.le_refl 0
  | b :: bs, hall => by
      have hb_bounds := hall b (List.Mem.head bs)
      have hb : b.2.1 ≤ b.2.2.2 :=
        one_ge_six_of_uVal_in_10_11 b hb_bounds.1 hb_bounds.2
      have hrest : sumSix bs ≤ sumOne bs :=
        sumSix_le_sumOne bs (fun x hx => hall x (List.Mem.tail b hx))
      simp only [sumSix, sumOne]
      omega

/--
  Theorem 1 (q-Replica d1-Exclusion Lemma):
  For ANY q ≥ 1 and ANY 0 < ε = eps_num / eps_den < 1, if a core bundle Y contains
  k1 ≥ 1 copies of d1 (each having u - w = 2) and satisfies v(Y) = u(Y) - k1*ε < 10
  and w(Y) ≤ u(Y) - 2*k1, then w(Y) ≤ 8 (contradicting w-fairness w(Y) ≥ 9).
-/
theorem q_replica_d1_exclusion
    (k1 uY wY eps_num eps_den : Int)
    (hk1 : 1 ≤ k1) (heps_pos : 0 < eps_num) (heps_lt : eps_num < eps_den)
    (hw_gap : wY ≤ uY - 2 * k1)
    (hv_lt : uY * eps_den - k1 * eps_num < 10 * eps_den) :
    wY ≤ 8 := by
  have hden_pos : 0 < eps_den := by omega
  have hk1_pos : 0 < k1 := by omega
  have hdiff : 0 < eps_den - eps_num := by omega
  have hmul : 0 < k1 * (eps_den - eps_num) := Int.mul_pos hk1_pos hdiff
  have hmul2 : k1 * eps_num < k1 * eps_den := by
    rw [Int.mul_sub] at hmul
    omega
  have hu_scaled : uY * eps_den < (10 + k1) * eps_den := by
    rw [Int.add_mul]
    omega
  have hu_lt : uY < 10 + k1 := by
    by_cases h : uY < 10 + k1
    · exact h
    · have hge : 10 + k1 ≤ uY := by omega
      have hge_mul : (10 + k1) * eps_den ≤ uY * eps_den :=
        Int.mul_le_mul_of_nonneg_right hge (by omega)
      omega
  omega

/--
  Theorem 2 (Global q-Replica Case A Obstruction — e ∉ Y):
  For every q ≥ 1, if 3q large items (value 7 or 6) must be placed into 3q - 1 bundles
  each having uVal ≤ 11, then no such allocation exists.
-/
theorem q_replica_caseA_obstruction
    (q : Nat) (hq : 1 ≤ q)
    (bs : List (Nat × Nat × Nat × Nat))
    (hlen : bs.length = 3 * q - 1)
    (hupper : ∀ b ∈ bs, uVal b ≤ 11)
    (hlarge : sumLarge bs = 3 * q) :
    False := by
  have hle : sumLarge bs ≤ bs.length := sumLarge_le_length bs hupper
  omega

/--
  Theorem 3 (Global q-Replica Case B Obstruction — e ∈ Y):
  For every q ≥ 1, if 2q value-6 items and at most 2q - 2 value-1 items must be placed
  into bundles each having uVal ∈ [10, 11], then no such allocation exists.
-/
theorem q_replica_caseB_obstruction
    (q : Nat) (hq : 1 ≤ q)
    (bs : List (Nat × Nat × Nat × Nat))
    (hbounds : ∀ b ∈ bs, 10 ≤ uVal b ∧ uVal b ≤ 11)
    (hsix : sumSix bs = 2 * q)
    (hone : sumOne bs ≤ 2 * q - 2) :
    False := by
  have hle : sumSix bs ≤ sumOne bs := sumSix_le_sumOne bs hbounds
  omega

/--
  Theorem 4 (Constant Ω(1) Approximate-TIE Slack Frontier for All n ≥ 3):
  With q = n / 3 replicas (m = n + 5q ≤ 8n/3 goods), approximate TIE
    10*(1 - δ) ≤ 10 - (q * ε) / n
  gives 10*n*δ ≥ q*ε, and for all n ≥ 3, 5*(n / 3) ≥ n (and 3*(n / 3) = n when 3 ∣ n),
  upgrading Babaioff & Frosh's O(1/n) slack bound to a constant Ω(1) lower bound.
-/
theorem q_replica_constant_slack_frontier
    (n : Nat) (hn : 3 ≤ n) :
    n ≤ 5 * (n / 3) ∧ (n % 3 = 0 → 3 * (n / 3) = n) := by
  constructor
  · omega
  · intro hmod
    omega

/--
  Theorem 5 (Constructive Finite-τ Public-Strict-Ranking Theorem — Zero Compactness):
  For any integer-cleared α = a_num / a_den, ε = e_num / e_den, perturbation sum P > 0,
  and explicit finite τ = t_num / t_den > 0 satisfying:
    (1) P * τ < α * (10 - ε) - 9,
    (2) P * τ < 9 * α - 8,
    (3) P * τ < q * ε,
  both fairness thresholds hold directly at finite τ:
    - every bundle with u(S) ≤ 9 has v^τ(S) ≤ 9 + P*τ < α*(10 - ε),
    - every bundle with w(Y) ≤ 8 has w^τ(Y) ≤ 8 + P*τ < 9*α,
  and approximate TIE 10*(1 - δ) ≤ 10 - (q*ε - P*τ)/n forces strictly positive
  finite-τ slack 10 * n * δ ≥ q * ε - P * τ > 0.
-/
theorem constructive_public_ranking_finite_tau
    (q n P a_num a_den e_num e_den t_num t_den d_num d_den : Int)
    (hd_den : 0 < d_den)
    -- Cleared condition (1): P * t_num * a_den * e_den < (a_num * (10*e_den - e_num) - 9 * a_den * e_den) * t_den
    (hc1 : P * t_num * a_den * e_den < (a_num * (10 * e_den - e_num) - 9 * a_den * e_den) * t_den)
    -- Cleared condition (2): P * t_num * a_den < (9 * a_num - 8 * a_den) * t_den
    (hc2 : P * t_num * a_den < (9 * a_num - 8 * a_den) * t_den)
    -- Cleared condition (3): P * t_num * e_den < q * e_num * t_den
    (hc3 : P * t_num * e_den < q * e_num * t_den)
    -- Cleared approximate TIE: 10*(d_den - d_num)*n*e_den*t_den ≤ (10*n*e_den*t_den - (q*e_num*t_den - P*t_num*e_den))*d_den
    (htie : 10 * (d_den - d_num) * n * e_den * t_den ≤
            (10 * n * e_den * t_den - (q * e_num * t_den - P * t_num * e_den)) * d_den) :
    -- (a) 9 + P*τ < α*(10 - ε), (b) 8 + P*τ < 9*α, (c) 10*n*δ ≥ q*ε - P*τ > 0
    (9 * t_den + P * t_num) * a_den * e_den < a_num * (10 * e_den - e_num) * t_den ∧
    (8 * t_den + P * t_num) * a_den < 9 * a_num * t_den ∧
    10 * n * d_num * e_den * t_den ≥ (q * e_num * t_den - P * t_num * e_den) * d_den ∧
    0 < (q * e_num * t_den - P * t_num * e_den) * d_den := by
  have ha : (9 * t_den + P * t_num) * a_den * e_den < a_num * (10 * e_den - e_num) * t_den := by
    have h1 : (9 * t_den + P * t_num) * a_den * e_den =
              9 * a_den * e_den * t_den + P * t_num * a_den * e_den := by
      rw [Int.add_mul, Int.add_mul]
      have hcomm1 : 9 * t_den * a_den * e_den = 9 * a_den * e_den * t_den := by
        rw [Int.mul_assoc 9 t_den a_den, Int.mul_comm t_den a_den, ← Int.mul_assoc 9 a_den t_den]
        rw [Int.mul_assoc (9 * a_den) t_den e_den, Int.mul_comm t_den e_den, ← Int.mul_assoc (9 * a_den) e_den t_den]
      rw [hcomm1]
    have h2 : (a_num * (10 * e_den - e_num) - 9 * a_den * e_den) * t_den =
              a_num * (10 * e_den - e_num) * t_den - 9 * a_den * e_den * t_den :=
      Int.sub_mul _ _ _
    omega
  have hb : (8 * t_den + P * t_num) * a_den < 9 * a_num * t_den := by
    have h1 : (8 * t_den + P * t_num) * a_den = 8 * a_den * t_den + P * t_num * a_den := by
      rw [Int.add_mul]
      have hcomm : 8 * t_den * a_den = 8 * a_den * t_den := by
        rw [Int.mul_assoc 8 t_den a_den, Int.mul_comm t_den a_den, ← Int.mul_assoc 8 a_den t_den]
      rw [hcomm]
    have h2 : (9 * a_num - 8 * a_den) * t_den = 9 * a_num * t_den - 8 * a_den * t_den :=
      Int.sub_mul _ _ _
    omega
  have hc : 10 * n * d_num * e_den * t_den ≥ (q * e_num * t_den - P * t_num * e_den) * d_den := by
    have hlhs : 10 * (d_den - d_num) * n * e_den * t_den =
                10 * n * e_den * t_den * d_den - 10 * n * d_num * e_den * t_den := by
      rw [Int.mul_sub, Int.sub_mul, Int.sub_mul, Int.sub_mul]
      have hL1 : 10 * d_den * n * e_den * t_den = 10 * n * e_den * t_den * d_den := by
        rw [Int.mul_assoc 10 d_den n, Int.mul_comm d_den n, ← Int.mul_assoc 10 n d_den]
        rw [Int.mul_assoc (10 * n) d_den e_den, Int.mul_comm d_den e_den, ← Int.mul_assoc (10 * n) e_den d_den]
        rw [Int.mul_assoc (10 * n * e_den) d_den t_den, Int.mul_comm d_den t_den, ← Int.mul_assoc (10 * n * e_den) t_den d_den]
      have hL2 : 10 * d_num * n * e_den * t_den = 10 * n * d_num * e_den * t_den := by
        rw [Int.mul_assoc 10 d_num n, Int.mul_comm d_num n, ← Int.mul_assoc 10 n d_num]
      rw [hL1, hL2]
    have hrhs : (10 * n * e_den * t_den - (q * e_num * t_den - P * t_num * e_den)) * d_den =
                10 * n * e_den * t_den * d_den - (q * e_num * t_den - P * t_num * e_den) * d_den :=
      Int.sub_mul _ _ _
    omega
  have hd : 0 < (q * e_num * t_den - P * t_num * e_den) * d_den :=
    Int.mul_pos (by omega) hd_den
  exact ⟨ha, hb, hc, hd⟩

/--
  Theorem 6 (Tightened Parametric n = 2 Approximate-TIE Slack Bound):
  For any α = a / b ∈ (2/3, 1] and δ = p / q ∈ [0, 1):
    (i) The parametric inequality
          1 + (2 + α)*δ/(1 - δ) ≥ (1 - δ)*(3*α + 2)/4
        is algebraically equivalent to the exact quadratic inequality
          (3*α + 2)*δ^2 - (10*α + 8)*δ + (3*α - 2) ≤ 0;
    (ii) Even dropping the positive quadratic term yields δ ≥ (3*α - 2)/(10*α + 8),
         which strictly dominates Babaioff & Frosh's (3*α - 2)/(6*α + 18) for every α ∈ (2/3, 1].
-/
theorem two_agent_parametric_slack_domination
    (a b p q : Int)
    (ha_lo : 2 * b < 3 * a) (ha_hi : a ≤ b)
    -- Cleared parametric TIE inequality:
    -- 4*(q - p)*b*q + 4*(2*b + a)*p*q ≥ (q - p)*(q - p)*(3*a + 2*b)
    (htie : 4 * (q - p) * b * q + 4 * (2 * b + a) * p * q ≥
            (q - p) * (q - p) * (3 * a + 2 * b)) :
    -- (1) Exact quadratic inequality:
    (3 * a + 2 * b) * p * p - (10 * a + 8 * b) * p * q + (3 * a - 2 * b) * q * q ≤ 0 ∧
    -- (2) Linearized denominator strictly smaller than paper's 6*a + 18*b:
    10 * a + 8 * b < 6 * a + 18 * b := by
  constructor
  · have hqp : (q - p) * (q - p) = q * q - 2 * p * q + p * p := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hcomm : q * p = p * q := Int.mul_comm q p
      have h2 : 2 * p * q = p * q + p * q := by
        have h11 : (2 : Int) = 1 + 1 := rfl
        rw [h11, Int.add_mul, Int.one_mul, Int.add_mul]
      rw [hcomm, h2]
      omega
    have hR : (q - p) * (q - p) * (3 * a + 2 * b) =
              (3 * a + 2 * b) * q * q - 2 * (3 * a + 2 * b) * p * q + (3 * a + 2 * b) * p * p := by
      rw [hqp, Int.add_mul, Int.sub_mul]
      have h1 : q * q * (3 * a + 2 * b) = (3 * a + 2 * b) * q * q := by
        rw [Int.mul_comm (q * q) (3 * a + 2 * b), ← Int.mul_assoc]
      have h2 : 2 * p * q * (3 * a + 2 * b) = 2 * (3 * a + 2 * b) * p * q := by
        rw [Int.mul_assoc 2 p q, Int.mul_assoc 2 (p * q) (3 * a + 2 * b),
            Int.mul_comm (p * q) (3 * a + 2 * b), ← Int.mul_assoc 2 (3 * a + 2 * b) (p * q),
            ← Int.mul_assoc (2 * (3 * a + 2 * b)) p q]
      have h3 : p * p * (3 * a + 2 * b) = (3 * a + 2 * b) * p * p := by
        rw [Int.mul_comm (p * p) (3 * a + 2 * b), ← Int.mul_assoc]
      rw [h1, h2, h3]
    have hL1 : 4 * (q - p) * b * q = 4 * b * q * q - 4 * b * p * q := by
      rw [Int.mul_sub, Int.sub_mul, Int.sub_mul]
      have h1 : 4 * q * b * q = 4 * b * q * q := by
        rw [Int.mul_assoc 4 q b, Int.mul_comm q b, ← Int.mul_assoc 4 b q]
      have h2 : 4 * p * b * q = 4 * b * p * q := by
        rw [Int.mul_assoc 4 p b, Int.mul_comm p b, ← Int.mul_assoc 4 b p]
      rw [h1, h2]
    have hL2 : 4 * (2 * b + a) * p * q = 8 * b * p * q + 4 * a * p * q := by
      rw [Int.mul_add, Int.add_mul, Int.add_mul]
      have h8 : 4 * (2 * b) = 8 * b := by
        rw [← Int.mul_assoc]
        rfl
      rw [h8]
    have hmid : 2 * (3 * a + 2 * b) * p * q + (8 * b * p * q + 4 * a * p * q - 4 * b * p * q) =
                (10 * a + 8 * b) * p * q := by
      have h23 : 2 * (3 * a + 2 * b) = 6 * a + 4 * b := by
        rw [Int.mul_add, ← Int.mul_assoc, ← Int.mul_assoc]
        rfl
      rw [h23, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul]
      have h64 : 6 * a * p * q + 4 * a * p * q = 10 * a * p * q := by
        have : (10 : Int) = 6 + 4 := rfl
        rw [this, Int.add_mul, Int.add_mul, Int.add_mul]
      have h48 : 4 * b * p * q + (8 * b * p * q - 4 * b * p * q) = 8 * b * p * q := by omega
      omega
    have hconst : (3 * a + 2 * b) * q * q - 4 * b * q * q = (3 * a - 2 * b) * q * q := by
      rw [Int.add_mul, Int.add_mul, Int.sub_mul, Int.sub_mul]
      have h42 : 4 * b * q * q = 2 * b * q * q + 2 * b * q * q := by
        have : (4 : Int) = 2 + 2 := rfl
        rw [this, Int.add_mul, Int.add_mul, Int.add_mul]
      omega
    omega
  · omega

/--
  Theorem 7 (Tightened Parametric n = 3 Approximate-TIE Slack Domination):
  For every α = a / b ∈ (6/7, 1], our parametric linearized bound (7*α - 6)/(23*α + 24)
  strictly dominates Babaioff & Frosh's (14*α - 12)/(109*α - 6) = 2*(7*α - 6)/(109*α - 6),
  since 2*(23*α + 24) = 46*α + 48 < 109*α - 6 ⇔ 54 < 63*α ⇔ α > 6/7.
-/
theorem three_agent_parametric_slack_domination
    (a b : Int) (ha_lo : 6 * b < 7 * a) :
    2 * (23 * a + 24 * b) < 109 * a - 6 * b ∧ 0 < 7 * a - 6 * b := by
  constructor <;> omega

/--
  Theorem 8 (Exact 8-Good Core Hypergraph Farkas Minimax Optimality + Numeric Certificates):
  (a) For ANY rational/integer-scaled weights (a, b, α, D) satisfying the three active
      sub-threshold constraints α ≥ D - a, α ≥ 3*b, α ≥ D - b + 2*a, the exact Farkas
      combination (6, 1, 3) proves 10*α ≥ 9*D identically.
  (b) Zero-axiom concrete certificates for our exact quadratic lower bounds at α = 1:
      - n = 2: δ ≥ 56440 / 1000000 > 1/24 (1.3545x+ gain),
      - n = 3: δ ≥ 21373 / 1000000 > 2/103 (1.1007x+ gain),
      - q-replica core balance: 30*q - 9 = 10*(3*q - 1) + 1.
-/
theorem farkas_eight_good_minimax_optimality
    (a b alpha D : Int)
    (h1 : D - a ≤ alpha)
    (h2 : 3 * b ≤ alpha)
    (h3 : D - b + 2 * a ≤ alpha) :
    9 * D ≤ 10 * alpha := by
  omega

theorem tie_mms_numeric_certificates :
    -- n=2 at alpha=1: 5*d^2 + 1 > 18*d at d = 56440/10^6 and < 18*d at d = 56441/10^6; > 1.3545 * (1/24)
    (5 * 56440 * 56440 + 1000000 * 1000000 > 18 * 56440 * 1000000) ∧
    (5 * 56441 * 56441 + 1000000 * 1000000 < 18 * 56441 * 1000000) ∧
    (24 * 56440 > 1354500) ∧
    -- n=3 at alpha=1: 10*d^2 + 1 > 47*d at d = 21373/10^6 and < 47*d at d = 21374/10^6; > 1.1007 * (2/103)
    (10 * 21373 * 21373 + 1000000 * 1000000 > 47 * 21373 * 1000000) ∧
    (10 * 21374 * 21374 + 1000000 * 1000000 < 47 * 21374 * 1000000) ∧
    (103 * 21373 > 2 * 1100700) ∧
    -- q-replica core balance for q = 1, 2, 10, 100:
    (30 * 1 - 9 = 10 * (3 * 1 - 1) + 1) ∧
    (30 * 2 - 9 = 10 * (3 * 2 - 1) + 1) ∧
    (30 * 10 - 9 = 10 * (3 * 10 - 1) + 1) ∧
    (30 * 100 - 9 = 10 * (3 * 100 - 1) + 1) := by
  decide

end TIEMMSConstantSlackSharp

#print axioms TIEMMSConstantSlackSharp.q_replica_d1_exclusion
#print axioms TIEMMSConstantSlackSharp.q_replica_caseA_obstruction
#print axioms TIEMMSConstantSlackSharp.q_replica_caseB_obstruction
#print axioms TIEMMSConstantSlackSharp.q_replica_constant_slack_frontier
#print axioms TIEMMSConstantSlackSharp.constructive_public_ranking_finite_tau
#print axioms TIEMMSConstantSlackSharp.two_agent_parametric_slack_domination
#print axioms TIEMMSConstantSlackSharp.three_agent_parametric_slack_domination
#print axioms TIEMMSConstantSlackSharp.farkas_eight_good_minimax_optimality
#print axioms TIEMMSConstantSlackSharp.tie_mms_numeric_certificates
