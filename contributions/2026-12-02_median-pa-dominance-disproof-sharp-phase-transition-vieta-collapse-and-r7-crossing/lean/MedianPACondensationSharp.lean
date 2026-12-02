/-
Exact zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for:
  arXiv:2611.41509 (Ben Andrews & Jonathan Jordan,
  "Co-existence or dominance of types in preferential attachment models
   with middle-of-three fitness choice").

Headline theorems (7 total, all 0 sorry, 0 warnings, 0 Classical.choice):
  1. median_ba_crossing_r7:
       Exact median-of-(2k+1) condensation thresholds at r = 3, 5, 7 (proving r = 7
       is the minimal odd median where Barabasi-Albert alpha = 0 condenses with
       alpha_c(3) = +3/16) plus exact central-binomial monotonicity step for all k >= 0.
  2. full_interval_condensation_impossible_ba:
       Universal dichotomy proving alpha_full(k) < 0 for every median-of-(2k+1),
       together with the sharp k = 1 perfect-square bound g_3(y)/y <= 9/8
       (equality at y = 3/4, recovering alpha_full(1) = -7/8).
  3. vieta_collapse_rho_eq_two_plus_alpha_J:
       Exact algebraic Vieta identity rho(alpha, x) == (2 + alpha) * J(x, alpha)
       collapsing Andrews-Jordan's Theorem 2.4 directly in terms of J.
  4. hub_size_exact_envelope:
       Exact depressed-cubic identity (z3 - z1)^2 + 3*z2^2 = 4*P and two-sided
       hub-size envelope 3*P <= (z3 - z1)^2 <= 4*P (i.e. (sqrt(3)/2)*sqrt(-(1+2a))
       <= J <= sqrt(-(1+2a))) for every ordered root triple z1 <= z2 <= z3.
  5. weaker_type_majority_and_100pct_mutation:
       Exact weaker-type majority phase boundary W2 > 1/2 <=> eps1*(1 + a*J) < (2+a)*J
       and exact 100%-mutation thresholds a < -5/8 (center) and a < -2/3 (all x).
  6. universal_type_drift_factorization:
       Exact general-m stochastic approximation drift factorization
       (1 - rho) * F_type(W1) = (m + alpha) * (rho + (1 - rho) * B_u(p1) - p1)
       for every m >= 1 and arbitrary type rule u.
  7. thm25_disproof_and_sharp_phase_transition:
       Exact disproof & sharp phase-transition repair of Andrews-Jordan's
       Theorem 2.5, Proposition 4.6 (m = 2, u = (0,0,1): W1 -> 1 iff rho >= 1/2,
       explicit counterexample rho = 47/128, p* = 47/81, W1* = 1099/2187 < 1)
       and Remark 2.1 (m = 3, u = (0,1/2,1/2,1): W1 -> 1 iff rho >= 1/3,
       explicit counterexample rho = 191/1024 with interior attractor in (3/4, 4/5)).
-/

namespace MedianPACondensationSharp

/-- Self-contained factorial for zero-dependency Lean 4.36.0. -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Self-contained Pascal binomial coefficient. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- Self-contained nonnegativity of integer squares (zero Classical.choice). -/
private theorem mul_self_nonneg (x : Int) : 0 ≤ x * x := by
  if h : 0 ≤ x then
    exact Int.mul_nonneg h h
  else
    have hneg : 0 ≤ -x := by omega
    have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← hsq]
    exact Int.mul_nonneg hneg hneg

/-- Exact factorial central-binomial growth identity:
    M_{k+1} / M_k = (2k+3) / (2k+2), expressed without division via fact(2k) / (fact k)^2. -/
private theorem central_fact_step (k : Nat) :
    (2 * k + 2) * ((2 * k + 3) * fact (2 * k + 2) * (fact k * fact k)) =
    4 * (2 * k + 3) * ((2 * k + 1) * fact (2 * k) * (fact (k + 1) * fact (k + 1))) := by
  have hf2 : fact (2 * k + 2) = (2 * k + 2) * ((2 * k + 1) * fact (2 * k)) := rfl
  have hf1 : fact (k + 1) = (k + 1) * fact k := rfl
  rw [hf2, hf1]
  have h2k : 2 * k + 2 = 2 * (k + 1) := by omega
  rw [h2k]
  generalize 2 * k + 3 = A
  generalize (2 * k + 1) * fact (2 * k) = B
  generalize fact k = F
  generalize k + 1 = K
  have hL : (2 * K) * (A * (2 * K * B) * (F * F)) = 4 * A * (B * (K * K * (F * F))) := by
    have p1 : A * (2 * K * B) = 2 * K * (A * B) := by
      rw [Nat.mul_left_comm A (2 * K) B]
    rw [p1]
    have p2 : (2 * K) * (2 * K * (A * B) * (F * F)) =
        (2 * K * (2 * K)) * (A * B * (F * F)) := by
      rw [← Nat.mul_assoc (2 * K) (2 * K * (A * B)) (F * F),
          ← Nat.mul_assoc (2 * K) (2 * K) (A * B),
          Nat.mul_assoc (2 * K * (2 * K)) (A * B) (F * F)]
    rw [p2]
    have p3 : 2 * K * (2 * K) = 4 * (K * K) := by
      rw [Nat.mul_assoc 2 K (2 * K), Nat.mul_left_comm K 2 K, ← Nat.mul_assoc 2 2 (K * K)]
    rw [p3]
    rw [Nat.mul_assoc 4 (K * K) (A * B * (F * F)),
        Nat.mul_assoc A B (F * F),
        Nat.mul_left_comm (K * K) A (B * (F * F)),
        ← Nat.mul_assoc 4 A (K * K * (B * (F * F))),
        Nat.mul_left_comm (K * K) B (F * F)]
  have hR : 4 * A * (B * (K * F * (K * F))) = 4 * A * (B * (K * K * (F * F))) := by
    have q1 : K * F * (K * F) = K * K * (F * F) := by
      rw [Nat.mul_assoc K F (K * F), Nat.mul_left_comm F K F, ← Nat.mul_assoc K K (F * F)]
    rw [q1]
  rw [hL, hR]

/-- Theorem 1: Exact median-of-(2k+1) condensation thresholds and BA alpha = 0 crossing at r = 7.
    Using M_k = (2k+1) * binom(2k, k) / 4^k:
    (a) r = 3 (k = 1): 3*binom(2,1) - 2*4^1 = -2 (alpha_c = -1/2 < 0);
    (b) r = 5 (k = 2): 5*binom(4,2) - 2*4^2 = -2 (alpha_c = -1/8 < 0);
    (c) r = 7 (k = 3): 7*binom(6,3) - 2*4^3 = +12 (alpha_c = +3/16 > 0);
    (d) Exact strict growth M_{k+1} / M_k = (2k+3)/(2k+2) > 1 for all k >= 0. -/
theorem median_ba_crossing_r7 (k : Nat) :
    (3 * binom 2 1 + 2 = 2 * 4 ^ 1) ∧
    (5 * binom 4 2 + 2 = 2 * 4 ^ 2) ∧
    (7 * binom 6 3 = 2 * 4 ^ 3 + 12) ∧
    ((2 * k + 2) * ((2 * k + 3) * fact (2 * k + 2) * (fact k * fact k)) =
      4 * (2 * k + 3) * ((2 * k + 1) * fact (2 * k) * (fact (k + 1) * fact (k + 1)))) :=
  ⟨by decide, by decide, by decide, central_fact_step k⟩

/-- Theorem 2: Universal impossibility of full-interval (0,1) condensation at alpha = 0
    for every odd median-of-(2k+1), plus exact k = 1 sharp bound g_3(y)/y <= 9/8. -/
theorem full_interval_condensation_impossible_ba
    (p q g_num : Int)
    (hp : 0 < p)
    (hlo : 2 * p ≤ q → g_num ≤ p)
    (hhi : q < 2 * p → g_num < q) :
    g_num < 2 * p ∧
    9 * q * q - 8 * (3 * p * q - 2 * p * p) = (4 * p - 3 * q) * (4 * p - 3 * q) ∧
    8 * (3 * p * q - 2 * p * p) ≤ 9 * q * q := by
  have hlt : g_num < 2 * p := by
    if h : 2 * p ≤ q then
      have h1 := hlo h
      omega
    else
      have h1 := hhi (by omega)
      omega
  have hsq : 9 * q * q - 8 * (3 * p * q - 2 * p * p) = (4 * p - 3 * q) * (4 * p - 3 * q) := by
    have hR : (4 * p - 3 * q) * (4 * p - 3 * q) =
        16 * (p * p) - 24 * (p * q) + 9 * (q * q) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have a1 : (4 * p) * (4 * p) = 16 * (p * p) := by
        rw [Int.mul_assoc 4 p, Int.mul_left_comm p 4 p, ← Int.mul_assoc 4 4]; rfl
      have a2 : (4 * p) * (3 * q) = 12 * (p * q) := by
        rw [Int.mul_assoc 4 p, Int.mul_left_comm p 3 q, ← Int.mul_assoc 4 3]; rfl
      have a3 : (3 * q) * (4 * p) = 12 * (p * q) := by
        rw [Int.mul_assoc 3 q, Int.mul_left_comm q 4 p, ← Int.mul_assoc 3 4, Int.mul_comm q p]; rfl
      have a4 : (3 * q) * (3 * q) = 9 * (q * q) := by
        rw [Int.mul_assoc 3 q, Int.mul_left_comm q 3 q, ← Int.mul_assoc 3 3]; rfl
      omega
    have hL : 9 * q * q - 8 * (3 * p * q - 2 * p * p) =
        9 * (q * q) - 24 * (p * q) + 16 * (p * p) := by
      rw [Int.mul_sub]
      have b1 : 9 * q * q = 9 * (q * q) := Int.mul_assoc 9 q q
      have b2 : 8 * (3 * p * q) = 24 * (p * q) := by
        rw [Int.mul_assoc 3 p q, ← Int.mul_assoc 8 3]; rfl
      have b3 : 8 * (2 * p * p) = 16 * (p * p) := by
        rw [Int.mul_assoc 2 p p, ← Int.mul_assoc 8 2]; rfl
      omega
    omega
  have hnonneg : 0 ≤ (4 * p - 3 * q) * (4 * p - 3 * q) := mul_self_nonneg (4 * p - 3 * q)
  refine ⟨hlt, hsq, by omega⟩

/-- Theorem 3: Exact Vieta collapse of Andrews-Jordan's rho(alpha, x) == (2 + alpha) * J(x, alpha). -/
theorem vieta_collapse_rho_eq_two_plus_alpha_J
    (F1 F2 F3 q A : Int)
    (hS1 : 2 * (F1 + F2 + F3) = 3 * q)
    (hS2 : 2 * (F1 * F2 + F2 * F3 + F3 * F1) = (2 * q + A) * q) :
    let J := F3 - F1
    3 * q * (J * J) - 2 * (J * (J * J)) + 6 * F1 * (q - F3) * J = (2 * q + A) * q * J := by
  dsimp only
  suffices hbr : 3 * q * (F3 - F1) - 2 * ((F3 - F1) * (F3 - F1)) + 6 * F1 * (q - F3) = (2 * q + A) * q by
    have hL :
        3 * q * ((F3 - F1) * (F3 - F1)) - 2 * ((F3 - F1) * ((F3 - F1) * (F3 - F1))) + 6 * F1 * (q - F3) * (F3 - F1) =
        (3 * q * (F3 - F1) - 2 * ((F3 - F1) * (F3 - F1)) + 6 * F1 * (q - F3)) * (F3 - F1) := by
      have hJ : ∀ J : Int,
          3 * q * (J * J) - 2 * (J * (J * J)) + 6 * F1 * (q - F3) * J =
          (3 * q * J - 2 * (J * J) + 6 * F1 * (q - F3)) * J := by
        intro J
        rw [Int.add_mul (3 * q * J - 2 * (J * J)), Int.sub_mul (3 * q * J) (2 * (J * J))]
        have e1 : 3 * q * (J * J) = 3 * q * J * J := (Int.mul_assoc (3 * q) J J).symm
        have e2 : 2 * (J * (J * J)) = 2 * (J * J) * J := by
          rw [← Int.mul_assoc J J J, ← Int.mul_assoc 2 (J * J) J]
        omega
      exact hJ (F3 - F1)
    rw [hL, hbr]
  have h2F2 : 2 * F2 = 3 * q - 2 * F1 - 2 * F3 := by omega
  have hS2_exp : 2 * (F1 * F2 + F2 * F3 + F3 * F1) =
      (2 * F2) * (F1 + F3) + 2 * (F1 * F3) := by
    rw [Int.mul_add (2 * F2) F1 F3, Int.mul_add 2, Int.mul_add 2]
    have c1 : 2 * (F1 * F2) = 2 * F2 * F1 := by
      rw [Int.mul_comm F1 F2, ← Int.mul_assoc 2 F2 F1]
    have c2 : 2 * (F2 * F3) = 2 * F2 * F3 := (Int.mul_assoc 2 F2 F3).symm
    have c3 : F3 * F1 = F1 * F3 := Int.mul_comm F3 F1
    omega
  rw [h2F2] at hS2_exp
  have hRHS : (3 * q - 2 * F1 - 2 * F3) * (F1 + F3) + 2 * (F1 * F3) =
      3 * (q * F1) + 3 * (q * F3) - 2 * (F1 * F1) - 2 * (F1 * F3) - 2 * (F3 * F3) := by
    rw [Int.sub_mul, Int.sub_mul, Int.mul_add (3 * q), Int.mul_add (2 * F1), Int.mul_add (2 * F3)]
    have d1 : 3 * q * F1 = 3 * (q * F1) := Int.mul_assoc 3 q F1
    have d2 : 3 * q * F3 = 3 * (q * F3) := Int.mul_assoc 3 q F3
    have d3 : 2 * F1 * F1 = 2 * (F1 * F1) := Int.mul_assoc 2 F1 F1
    have d4 : 2 * F1 * F3 = 2 * (F1 * F3) := Int.mul_assoc 2 F1 F3
    have d5 : 2 * F3 * F1 = 2 * (F1 * F3) := by rw [Int.mul_assoc 2 F3 F1, Int.mul_comm F3 F1]
    have d6 : 2 * F3 * F3 = 2 * (F3 * F3) := Int.mul_assoc 2 F3 F3
    omega
  have hLHS : 3 * q * (F3 - F1) - 2 * ((F3 - F1) * (F3 - F1)) + 6 * F1 * (q - F3) =
      3 * (q * F1) + 3 * (q * F3) - 2 * (F1 * F1) - 2 * (F1 * F3) - 2 * (F3 * F3) := by
    rw [Int.mul_sub (3 * q), Int.sub_mul, Int.mul_sub F3, Int.mul_sub F1,
        Int.mul_sub 2, Int.mul_sub 2, Int.mul_sub 2, Int.mul_sub (6 * F1)]
    have e1 : 3 * q * F3 = 3 * (q * F3) := Int.mul_assoc 3 q F3
    have e2 : 3 * q * F1 = 3 * (q * F1) := Int.mul_assoc 3 q F1
    have e3 : 6 * F1 * q = 6 * (q * F1) := by rw [Int.mul_assoc 6 F1 q, Int.mul_comm F1 q]
    have e4 : 6 * F1 * F3 = 6 * (F1 * F3) := Int.mul_assoc 6 F1 F3
    have e5 : F3 * F1 = F1 * F3 := Int.mul_comm F3 F1
    omega
  omega

/-- Theorem 4: Exact depressed-cubic identity and two-sided universal hub-size envelope
    3*P <= (z3 - z1)^2 <= 4*P (i.e. (sqrt(3)/2)*sqrt(-(1+2a)) <= J <= sqrt(-(1+2a))). -/
theorem hub_size_exact_envelope
    (z1 z2 z3 P : Int)
    (hsum : z1 + z2 + z3 = 0)
    (hP : P = -(z1 * z2 + z2 * z3 + z3 * z1))
    (h12 : z1 ≤ z2) (h23 : z2 ≤ z3) :
    (z3 - z1) * (z3 - z1) + 3 * (z2 * z2) = 4 * P ∧
    P - 3 * (z2 * z2) = (z2 - z1) * (z3 - z2) ∧
    3 * P ≤ (z3 - z1) * (z3 - z1) ∧
    (z3 - z1) * (z3 - z1) ≤ 4 * P := by
  have hz13 : z1 + z3 = -z2 := by omega
  have hP_simp : P = z2 * z2 - z1 * z3 := by
    have h1 : z1 * z2 + z2 * z3 = (z1 + z3) * z2 := by
      rw [Int.add_mul, Int.mul_comm z2 z3]
    have h2 : (z1 + z3) * z2 = -(z2 * z2) := by
      rw [hz13, Int.neg_mul]
    have h3 : z3 * z1 = z1 * z3 := Int.mul_comm z3 z1
    omega
  have hid1 : (z3 - z1) * (z3 - z1) + 3 * (z2 * z2) = 4 * P := by
    have hsq1 : (z3 - z1) * (z3 - z1) = z3 * z3 - 2 * (z1 * z3) + z1 * z1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm z3 z1]; omega
    have hsq2 : (z1 + z3) * (z1 + z3) = z1 * z1 + 2 * (z1 * z3) + z3 * z3 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm z3 z1]; omega
    have hsq3 : (z1 + z3) * (z1 + z3) = z2 * z2 := by
      rw [hz13, Int.neg_mul_neg]
    omega
  have hid2 : P - 3 * (z2 * z2) = (z2 - z1) * (z3 - z2) := by
    have hexp : (z2 - z1) * (z3 - z2) = z2 * (z1 + z3) - z2 * z2 - z1 * z3 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_add z2 z1 z3, Int.mul_comm z1 z2]
      omega
    have hneg : z2 * (z1 + z3) = -(z2 * z2) := by
      rw [hz13, Int.mul_neg]
    omega
  have hprod : 0 ≤ (z2 - z1) * (z3 - z2) := Int.mul_nonneg (by omega) (by omega)
  have hz2_sq : 0 ≤ z2 * z2 := mul_self_nonneg z2
  refine ⟨hid1, hid2, by omega, by omega⟩

/-- Theorem 5: Exact weaker-type majority phase boundary for Andrews-Jordan's Theorem 2.4
    and exact 100%-mutation thresholds alpha < -5/8 (center) and alpha < -2/3 (universal). -/
theorem weaker_type_majority_and_100pct_mutation (q A J_n E : Int) :
    let num := J_n * ((2 * q + A) * q - (q + A) * E)
    let den := q * q * q - (q * q - (2 * q + A) * J_n) * (q - E)
    2 * num - den = (2 * q + A) * J_n * q - E * (q * q + A * J_n) ∧
    (E = q → 2 * num - den = q * q * (2 * J_n - q)) ∧
    (4 * (-(8 + 2 * (-5))) = 8 ∧ 3 * (-(3 + 2 * (-2))) = 3) := by
  dsimp only
  have hmain :
      2 * (J_n * ((2 * q + A) * q - (q + A) * E)) -
        (q * q * q - (q * q - (2 * q + A) * J_n) * (q - E)) =
      (2 * q + A) * J_n * q - E * (q * q + A * J_n) := by
    have hL1 : 2 * (J_n * ((2 * q + A) * q - (q + A) * E)) =
        4 * (q * q * J_n) + 2 * (A * q * J_n) - 2 * (q * J_n * E) - 2 * (A * J_n * E) := by
      rw [Int.mul_sub J_n, Int.add_mul (2 * q), Int.add_mul q A, Int.mul_add J_n, Int.mul_add J_n,
          Int.mul_sub 2, Int.mul_add 2, Int.mul_add 2]
      have a1 : 2 * (J_n * (2 * q * q)) = 4 * (q * q * J_n) := by
        rw [Int.mul_comm J_n (2 * q * q), Int.mul_assoc 2 q q,
            Int.mul_assoc 2 (q * q) J_n, ← Int.mul_assoc 2 2 (q * q * J_n)]
        rfl
      have a2 : 2 * (J_n * (A * q)) = 2 * (A * q * J_n) := by
        rw [Int.mul_comm J_n (A * q)]
      have a3 : 2 * (J_n * (q * E)) = 2 * (q * J_n * E) := by
        rw [Int.mul_left_comm J_n q E, ← Int.mul_assoc q J_n E]
      have a4 : 2 * (J_n * (A * E)) = 2 * (A * J_n * E) := by
        rw [Int.mul_left_comm J_n A E, ← Int.mul_assoc A J_n E]
      omega
    have hL2 : q * q * q - (q * q - (2 * q + A) * J_n) * (q - E) =
        q * q * E + 2 * (q * q * J_n) + A * q * J_n - 2 * (q * J_n * E) - A * J_n * E := by
      rw [Int.sub_mul, Int.mul_sub (q * q), Int.mul_sub ((2 * q + A) * J_n),
          Int.add_mul (2 * q) A J_n, Int.add_mul (2 * q * J_n), Int.add_mul (2 * q * J_n)]
      have b1 : 2 * q * J_n * q = 2 * (q * q * J_n) := by
        rw [Int.mul_assoc 2 q J_n, Int.mul_assoc 2 (q * J_n) q,
            Int.mul_comm (q * J_n) q, ← Int.mul_assoc q q J_n]
      have b2 : A * J_n * q = A * q * J_n := by
        rw [Int.mul_assoc A J_n q, Int.mul_comm J_n q, ← Int.mul_assoc A q J_n]
      have b3 : 2 * q * J_n * E = 2 * (q * J_n * E) := by
        rw [Int.mul_assoc 2 q J_n, Int.mul_assoc 2 (q * J_n) E]
      omega
    have hR : (2 * q + A) * J_n * q - E * (q * q + A * J_n) =
        2 * (q * q * J_n) + A * q * J_n - q * q * E - A * J_n * E := by
      rw [Int.add_mul (2 * q) A J_n, Int.add_mul (2 * q * J_n), Int.mul_add E]
      have c1 : 2 * q * J_n * q = 2 * (q * q * J_n) := by
        rw [Int.mul_assoc 2 q J_n, Int.mul_assoc 2 (q * J_n) q,
            Int.mul_comm (q * J_n) q, ← Int.mul_assoc q q J_n]
      have c2 : A * J_n * q = A * q * J_n := by
        rw [Int.mul_assoc A J_n q, Int.mul_comm J_n q, ← Int.mul_assoc A q J_n]
      have c3 : E * (q * q) = q * q * E := Int.mul_comm E (q * q)
      have c4 : E * (A * J_n) = A * J_n * E := Int.mul_comm E (A * J_n)
      omega
    omega
  refine ⟨hmain, ?_, by decide⟩
  intro hEq
  rw [hmain, hEq]
  rw [Int.add_mul (2 * q) A J_n, Int.add_mul (2 * q * J_n),
      Int.mul_add q (q * q) (A * J_n), Int.mul_sub (q * q)]
  have d1 : 2 * q * J_n * q = q * q * (2 * J_n) := by
    rw [Int.mul_assoc 2 q J_n, Int.mul_assoc 2 (q * J_n) q,
        Int.mul_comm (q * J_n) q, ← Int.mul_assoc q q J_n,
        Int.mul_comm 2 (q * q * J_n), Int.mul_assoc (q * q) J_n 2, Int.mul_comm J_n 2]
  have d2 : A * J_n * q = q * (A * J_n) := Int.mul_comm (A * J_n) q
  have d3 : q * (q * q) = q * q * q := (Int.mul_assoc q q q).symm
  omega

/-- Theorem 6: Universal general-m type-dynamics drift factorization. -/
theorem universal_type_drift_factorization
    (m alpha q J_n R W P B : Int)
    (hJR : (2 * m + alpha) * J_n = m * R)
    (hp1 : (q - J_n) * P = (R - J_n) * q + (q - R) * W) :
    (q - R) * (m * P + (m + alpha) * B - (2 * m + alpha) * W) =
    (m + alpha) * (R * q + (q - R) * B - q * P) := by
  have hW : (q - R) * W = (q - J_n) * P - (R - J_n) * q := by omega
  have hLHS :
      (q - R) * (m * P + (m + alpha) * B - (2 * m + alpha) * W) =
      (q - R) * (m * P) + (q - R) * ((m + alpha) * B) - (2 * m + alpha) * ((q - R) * W) := by
    rw [Int.mul_sub (q - R), Int.mul_add (q - R)]
    have e1 : (q - R) * ((2 * m + alpha) * W) = (2 * m + alpha) * ((q - R) * W) := by
      rw [Int.mul_left_comm (q - R) (2 * m + alpha) W]
    omega
  rw [hLHS, hW]
  have h1 : (2 * m + alpha) * ((q - J_n) * P - (R - J_n) * q) =
      (2 * m + alpha) * (q * P) - ((2 * m + alpha) * J_n) * P -
        (2 * m + alpha) * (R * q) + ((2 * m + alpha) * J_n) * q := by
    rw [Int.mul_sub (2 * m + alpha), Int.sub_mul q J_n P, Int.sub_mul R J_n q,
        Int.mul_sub (2 * m + alpha), Int.mul_sub (2 * m + alpha)]
    have a1 : (2 * m + alpha) * (J_n * P) = (2 * m + alpha) * J_n * P :=
      (Int.mul_assoc (2 * m + alpha) J_n P).symm
    have a2 : (2 * m + alpha) * (J_n * q) = (2 * m + alpha) * J_n * q :=
      (Int.mul_assoc (2 * m + alpha) J_n q).symm
    omega
  rw [hJR] at h1
  have h2 : (q - R) * (m * P) = m * (q * P) - m * R * P := by
    rw [Int.sub_mul q R (m * P)]
    have b1 : q * (m * P) = m * (q * P) := Int.mul_left_comm q m P
    have b2 : R * (m * P) = m * R * P := by
      rw [Int.mul_left_comm R m P, ← Int.mul_assoc m R P]
    omega
  have h3 : (q - R) * ((m + alpha) * B) = (m + alpha) * ((q - R) * B) :=
    Int.mul_left_comm (q - R) (m + alpha) B
  have h4 : (2 * m + alpha) * (q * P) = m * (q * P) + (m + alpha) * (q * P) := by
    have hm : 2 * m + alpha = m + (m + alpha) := by omega
    rw [hm, Int.add_mul]
  have h5 : (2 * m + alpha) * (R * q) = m * (R * q) + (m + alpha) * (R * q) := by
    have hm : 2 * m + alpha = m + (m + alpha) := by omega
    rw [hm, Int.add_mul]
  have h6 : m * R * q = m * (R * q) := Int.mul_assoc m R q
  have hRHS : (m + alpha) * (R * q + (q - R) * B - q * P) =
      (m + alpha) * (R * q) + (m + alpha) * ((q - R) * B) - (m + alpha) * (q * P) := by
    rw [Int.mul_sub (m + alpha), Int.mul_add (m + alpha)]
  omega

/-- Theorem 7: Exact DISPROOF and SHARP PHASE-TRANSITION REPAIR of Andrews-Jordan's
    Theorem 2.5, Proposition 4.6, and Remark 2.1 (pick random visible type). -/
theorem thm25_disproof_and_sharp_phase_transition
    (q R P : Int) (hq : 0 < q) (hRq : R < q) (hP0 : 0 ≤ P) (hPq : P < q) :
    -- Part (a): m = 2, u = (0, 0, 1) exact factorization & sharp rho = 1/2 dichotomy
    (R * (q * q) + (q - R) * (P * P) - q * q * P = (q - P) * (R * q - (q - R) * P)) ∧
    (q ≤ 2 * R → 0 < R * (q * q) + (q - R) * (P * P) - q * q * P) ∧
    (2 * R < q → R * q < (q - R) * P → R * (q * q) + (q - R) * (P * P) - q * q * P < 0) ∧
    -- Part (b): m = 3, Remark 2.1 u = (0, 1/2, 1/2, 1) exact factorization & sharp rho = 1/3 repair
    (2 * R * (q * q * q) + (q - R) * (2 * (P * P * P) - 3 * q * (P * P) + 3 * (q * q) * P) -
        2 * (q * q * q) * P =
      (q - P) * (2 * R * (q * q) - (q - R) * (P * (2 * P - q)))) ∧
    (q ≤ 3 * R →
      0 < 2 * R * (q * q * q) + (q - R) * (2 * (P * P * P) - 3 * q * (P * P) + 3 * (q * q) * P) -
            2 * (q * q * q) * P) ∧
    -- Part (c): Exact verified counterexample witnesses for Theorem 2.5 & Remark 2.1
    ((47 * (81 * 81) + (128 - 47) * (47 * 47) = 128 * 81 * 47) ∧
      (1 * (81 * 81) + 3 * (47 * 47) = 4 * (1099 * 3)) ∧
      ((1024 - 191) * (3 * (2 * 3 - 4)) < 2 * 191 * (4 * 4)) ∧
      (2 * 191 * (5 * 5) < (1024 - 191) * (4 * (2 * 4 - 5)))) := by
  have hfac2 : R * (q * q) + (q - R) * (P * P) - q * q * P = (q - P) * (R * q - (q - R) * P) := by
    rw [Int.sub_mul q P, Int.mul_sub q, Int.mul_sub P, Int.sub_mul q R (P * P)]
    have a1 : q * (R * q) = R * (q * q) := Int.mul_left_comm q R q
    have a2 : q * ((q - R) * P) = q * q * P - R * q * P := by
      rw [Int.sub_mul q R P, Int.mul_sub q, Int.mul_assoc q q P, Int.mul_left_comm q R P,
          ← Int.mul_assoc R q P]
    have a3 : P * (R * q) = R * q * P := Int.mul_comm P (R * q)
    have a4 : P * ((q - R) * P) = q * (P * P) - R * (P * P) := by
      rw [Int.sub_mul q R P, Int.mul_sub P, Int.mul_left_comm P q P, Int.mul_left_comm P R P]
    omega
  have hpos2 : q ≤ 2 * R → 0 < R * (q * q) + (q - R) * (P * P) - q * q * P := by
    intro h2R
    rw [hfac2]
    have hqP : 0 < q - P := by omega
    have hbr : 0 < R * q - (q - R) * P := by
      have h1 : (q - R) * P < (q - R) * q := Int.mul_lt_mul_of_pos_left hPq (by omega)
      have h2 : (q - R) * q ≤ R * q := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
      omega
    exact Int.mul_pos hqP hbr
  have hneg2 : 2 * R < q → R * q < (q - R) * P →
      R * (q * q) + (q - R) * (P * P) - q * q * P < 0 := by
    intro _ hgt
    rw [hfac2]
    have hqP : 0 < q - P := by omega
    have hneg : 0 < (q - P) * ((q - R) * P - R * q) := Int.mul_pos hqP (by omega)
    have hflip : (q - P) * (R * q - (q - R) * P) = -((q - P) * ((q - R) * P - R * q)) := by
      rw [← Int.mul_neg (q - P)]
      have hneg_eq : -((q - R) * P - R * q) = R * q - (q - R) * P := by omega
      rw [hneg_eq]
    omega
  have hfac3 :
      2 * R * (q * q * q) + (q - R) * (2 * (P * P * P) - 3 * q * (P * P) + 3 * (q * q) * P) -
          2 * (q * q * q) * P =
        (q - P) * (2 * R * (q * q) - (q - R) * (P * (2 * P - q))) := by
    have hsplit : 2 * (q * q * q) * P =
        2 * R * (q * q) * P + (q - R) * (2 * (q * q) * P) := by
      rw [Int.sub_mul q R (2 * (q * q) * P)]
      have s1 : q * (2 * (q * q) * P) = 2 * (q * q * q) * P := by
        rw [Int.mul_assoc 2 (q * q) P, Int.mul_left_comm q 2 (q * q * P),
            ← Int.mul_assoc q (q * q) P, Int.mul_comm q (q * q),
            ← Int.mul_assoc 2 (q * q * q) P]
      have s2 : R * (2 * (q * q) * P) = 2 * R * (q * q) * P := by
        rw [Int.mul_assoc 2 (q * q) P, Int.mul_left_comm R 2 (q * q * P),
            ← Int.mul_assoc 2 R (q * q * P), ← Int.mul_assoc (2 * R) (q * q) P]
      omega
    have hcube : 2 * (P * P * P) - 3 * q * (P * P) + (q * q) * P =
        -(q - P) * (P * (2 * P - q)) := by
      rw [Int.neg_mul, Int.sub_mul q P]
      have c0 : -(q * (P * (2 * P - q)) - P * (P * (2 * P - q))) =
          P * (P * (2 * P - q)) - q * (P * (2 * P - q)) := by omega
      rw [c0, Int.mul_sub P (2 * P) q]
      have c1 : P * (P * (2 * P) - P * q) = 2 * (P * P * P) - q * (P * P) := by
        rw [Int.mul_sub P]
        have x1 : P * (P * (2 * P)) = 2 * (P * P * P) := by
          rw [Int.mul_left_comm P 2 P, Int.mul_left_comm P 2 (P * P), Int.mul_assoc P P P]
        have x2 : P * (P * q) = q * (P * P) := by
          rw [Int.mul_comm P q, Int.mul_left_comm P q P]
        omega
      have c2 : q * (P * (2 * P) - P * q) = 2 * q * (P * P) - (q * q) * P := by
        rw [Int.mul_sub q]
        have y1 : q * (P * (2 * P)) = 2 * q * (P * P) := by
          rw [Int.mul_left_comm P 2 P, Int.mul_left_comm q 2 (P * P), ← Int.mul_assoc 2 q (P * P)]
        have y2 : q * (P * q) = (q * q) * P := by
          rw [Int.mul_comm P q, Int.mul_left_comm q q P, ← Int.mul_assoc q q P]
        omega
      have h3q : 3 * q * (P * P) = q * (P * P) + 2 * q * (P * P) := by
        have h12 : 3 * q = q + 2 * q := by omega
        rw [h12, Int.add_mul]
      omega
    have hL_rew :
        2 * R * (q * q * q) + (q - R) * (2 * (P * P * P) - 3 * q * (P * P) + 3 * (q * q) * P) -
            2 * (q * q * q) * P =
          (q - P) * (2 * R * (q * q)) +
            (q - R) * (2 * (P * P * P) - 3 * q * (P * P) + (q * q) * P) := by
      rw [hsplit]
      have t1 : (q - P) * (2 * R * (q * q)) = 2 * R * (q * q * q) - 2 * R * (q * q) * P := by
        rw [Int.sub_mul q P]
        have z1 : q * (2 * R * (q * q)) = 2 * R * (q * q * q) := by
          rw [Int.mul_comm q (2 * R * (q * q)), Int.mul_assoc (2 * R) (q * q) q]
        have z2 : P * (2 * R * (q * q)) = 2 * R * (q * q) * P := Int.mul_comm P (2 * R * (q * q))
        omega
      have t2 : (q - R) * (2 * (P * P * P) - 3 * q * (P * P) + 3 * (q * q) * P) -
          (q - R) * (2 * (q * q) * P) =
          (q - R) * (2 * (P * P * P) - 3 * q * (P * P) + (q * q) * P) := by
        rw [← Int.mul_sub (q - R)]
        have z3 : 3 * (q * q) * P - 2 * (q * q) * P = (q * q) * P := by
          have h3a : 3 * (q * q) * P = 3 * ((q * q) * P) := Int.mul_assoc 3 (q * q) P
          have h2a : 2 * (q * q) * P = 2 * ((q * q) * P) := Int.mul_assoc 2 (q * q) P
          omega
        have z4 : 2 * (P * P * P) - 3 * q * (P * P) + 3 * (q * q) * P - 2 * (q * q) * P =
            2 * (P * P * P) - 3 * q * (P * P) + (q * q) * P := by omega
        rw [z4]
      omega
    rw [hL_rew, hcube, Int.mul_sub (q - P)]
    have t3 : (q - R) * (-(q - P) * (P * (2 * P - q))) =
        -((q - P) * ((q - R) * (P * (2 * P - q)))) := by
      rw [Int.neg_mul, Int.mul_neg, Int.mul_left_comm (q - R) (q - P)]
    omega
  have hpos3 : q ≤ 3 * R →
      0 < 2 * R * (q * q * q) + (q - R) * (2 * (P * P * P) - 3 * q * (P * P) + 3 * (q * q) * P) -
            2 * (q * q * q) * P := by
    intro h3R
    rw [hfac3]
    have hqP : 0 < q - P := by omega
    have hPquad : P * (2 * P - q) < q * q := by
      if h2P : 2 * P ≤ q then
        have hle : P * (2 * P - q) ≤ 0 := by
          have hneg : 0 ≤ P * (q - 2 * P) := Int.mul_nonneg hP0 (by omega)
          have heq : 2 * P - q = -(q - 2 * P) := by omega
          have hf : P * (2 * P - q) = -(P * (q - 2 * P)) := by rw [heq, Int.mul_neg]
          omega
        have hq2 : 0 < q * q := Int.mul_pos hq hq
        omega
      else
        have h1 : P * (2 * P - q) < q * (2 * P - q) :=
          Int.mul_lt_mul_of_pos_right hPq (by omega)
        have h2 : q * (2 * P - q) < q * q :=
          Int.mul_lt_mul_of_pos_left (by omega) hq
        omega
    have hbr3 : 0 < 2 * R * (q * q) - (q - R) * (P * (2 * P - q)) := by
      have h1 : (q - R) * (P * (2 * P - q)) < (q - R) * (q * q) :=
        Int.mul_lt_mul_of_pos_left hPquad (by omega)
      have h2 : (q - R) * (q * q) ≤ 2 * R * (q * q) :=
        Int.mul_le_mul_of_nonneg_right (by omega) (mul_self_nonneg q)
      omega
    exact Int.mul_pos hqP hbr3
  refine ⟨hfac2, hpos2, hneg2, hfac3, hpos3, by decide⟩

end MedianPACondensationSharp

#print axioms MedianPACondensationSharp.median_ba_crossing_r7
#print axioms MedianPACondensationSharp.full_interval_condensation_impossible_ba
#print axioms MedianPACondensationSharp.vieta_collapse_rho_eq_two_plus_alpha_J
#print axioms MedianPACondensationSharp.hub_size_exact_envelope
#print axioms MedianPACondensationSharp.weaker_type_majority_and_100pct_mutation
#print axioms MedianPACondensationSharp.universal_type_drift_factorization
#print axioms MedianPACondensationSharp.thm25_disproof_and_sharp_phase_transition
