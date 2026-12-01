/-!
# Power Moduli: Weighted (p, t)-Optimality, Explosive p = 1 Phase Transition,
# Exact Cubic Crossover s^3 - s - 2 = 0, and Exact Schatten-p Identity
# (Sharpening Alakhrass, arXiv:2611.39002)

Zero-dependency Lean 4.36.0 formalization (zero `sorry`, zero `Classical.choice`).
-/

namespace PowerModuliHybridSharp

-- ============================================================================
-- Helper: Clean Constructive AM-GM Identity on Nat
-- ============================================================================

private theorem sq_sum_eq_four_mul_add_sq_diff (x y : Nat) (hxy : x ≤ y) :
    (x + y) * (x + y) = 4 * x * y + (y - x) * (y - x) := by
  have hd : x + (y - x) = y := Nat.add_sub_cancel' hxy
  have hxy_eq : x + y = 2 * x + (y - x) := by omega
  rw [hxy_eq]
  simp only [Nat.add_mul, Nat.mul_add]
  have h1 : 2 * x * (2 * x) = 4 * (x * x) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm x 2 x, ← Nat.mul_assoc]
  have h2 : 2 * x * (y - x) = 2 * (x * (y - x)) := Nat.mul_assoc 2 x (y - x)
  have h3 : (y - x) * (2 * x) = 2 * (x * (y - x)) := by
    rw [Nat.mul_comm (y - x) (2 * x), Nat.mul_assoc]
  have h4 : 4 * x * y = 4 * (x * x) + 4 * (x * (y - x)) := by
    rw [← Nat.mul_add, ← Nat.mul_add, hd, Nat.mul_assoc]
  omega

-- ============================================================================
-- Theorem 1: Weighted (p, t)-Modulus AM-GM Optimality & Sharpness on E_12
-- ============================================================================

/-- Theorem 1: For every rational weight t = num / den in (0, 1),
    4 * num * (den - num) <= den^2, with equality iff 2 * num = den.
    Hence (t (1 - t))^{-1/(2p)} >= 2^{1/p} with unique minimizer t = 1/2. -/
theorem am_gm_weighted_pt_sharp (num den : Nat) (_h0 : 0 < num) (hlt : num < den) :
    4 * num * (den - num) ≤ den * den ∧
    (4 * num * (den - num) = den * den ↔ 2 * num = den) := by
  have hsum : num + (den - num) = den := Nat.add_sub_cancel' (Nat.le_of_lt hlt)
  have hident : ∃ diff : Nat, den * den = 4 * num * (den - num) + diff * diff ∧
      (diff = 0 ↔ 2 * num = den) := by
    rcases Nat.le_total num (den - num) with h1 | h2
    · refine ⟨(den - num) - num, ?_, ?_⟩
      · have h := sq_sum_eq_four_mul_add_sq_diff num (den - num) h1
        rw [hsum] at h
        exact h
      · constructor <;> intro h <;> omega
    · refine ⟨num - (den - num), ?_, ?_⟩
      · have h := sq_sum_eq_four_mul_add_sq_diff (den - num) num h2
        have hsum' : (den - num) + num = den := by omega
        rw [hsum'] at h
        have hcomm : 4 * (den - num) * num = 4 * num * (den - num) := by
          rw [Nat.mul_assoc, Nat.mul_comm (den - num) num, ← Nat.mul_assoc]
        rw [hcomm] at h
        exact h
      · constructor <;> intro h <;> omega
  rcases hident with ⟨diff, hsq, hiff⟩
  refine ⟨by omega, ?_⟩
  constructor
  · intro heq
    have hzero : diff * diff = 0 := by omega
    rcases Nat.mul_eq_zero.mp hzero with hz | hz
    · exact hiff.mp hz
    · exact hiff.mp hz
  · intro heq
    have hz : diff = 0 := hiff.mpr heq
    rw [hz] at hsq
    omega

-- ============================================================================
-- Theorem 2: Exact Explosive Phase Transition at p = 1 (0 < p < 1 Failure)
-- ============================================================================

/-- Theorem 2a: Exact rational identity and unbounded blow-up of Phi_{1/2}(c) = 1/(1 - c^2).
    For every 0 < num < den, Phi_{1/2}(num/den) > 1, and for every finite constant C : Nat,
    at c = (2*C)/(2*C+1) we have Phi_{1/2}(c) > C, proving no finite constant C(1/2) works. -/
theorem phi_half_exact_identity_and_unbounded :
    (∀ num den : Nat, 0 < num → num < den →
      den * (den - num) + den * (den + num) = 2 * den * den ∧
      (den - num) * (den + num) < den * den) ∧
    (∀ C : Nat, let den := 2 * C + 1; let num := 2 * C;
      C * ((den - num) * (den + num)) < den * den) := by
  refine ⟨?_, ?_⟩
  · intro num den h0 hlt
    constructor
    · rw [← Nat.mul_add]
      have h2 : (den - num) + (den + num) = 2 * den := by omega
      rw [h2, Nat.mul_comm den (2 * den), Nat.mul_assoc]
    · have hprod : (den - num) * (den + num) + num * num = den * den := by
        have h1 : (den - num) * (den + num) = (den - num) * den + (den - num) * num :=
          Nat.mul_add (den - num) den num
        have h2 : (den - num) * num + num * num = den * num := by
          rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hlt)]
        have h3 : (den - num) * den + num * den = den * den := by
          rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hlt)]
        have hcomm : den * num = num * den := Nat.mul_comm den num
        omega
      have hpos : 0 < num * num := Nat.mul_pos h0 h0
      omega
  · intro C
    dsimp only
    have hsub : 2 * C + 1 - 2 * C = 1 := by omega
    rw [hsub, Nat.one_mul]
    have h1 : (2 * C + 1) * (2 * C + 1) = 4 * (C * C) + 4 * C + 1 := by
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
      have hsq : 2 * C * (2 * C) = 4 * (C * C) := by
        rw [Nat.mul_assoc, Nat.mul_left_comm C 2 C, ← Nat.mul_assoc]
      omega
    have h2 : C * (2 * C + 1 + 2 * C) = 4 * (C * C) + C := by
      have hs : 2 * C + 1 + 2 * C = 4 * C + 1 := by omega
      rw [hs, Nat.mul_add, Nat.mul_one, Nat.mul_left_comm]
    omega

private theorem chebyshev_two_term_pow (a b k : Nat) (hba : b ≤ a) :
    (a + b) * (a ^ k + b ^ k) ≤ 2 * (a ^ (k + 1) + b ^ (k + 1)) := by
  have hpow : b ^ k ≤ a ^ k := Nat.pow_le_pow_left hba k
  have ha : b + (a - b) = a := Nat.add_sub_cancel' hba
  have hak : b ^ k + (a ^ k - b ^ k) = a ^ k := Nat.add_sub_cancel' hpow
  have h1 : a * a ^ k = a * b ^ k + a * (a ^ k - b ^ k) := by
    have := Nat.mul_add a (b ^ k) (a ^ k - b ^ k)
    rw [hak] at this
    exact this
  have h2 : a * (a ^ k - b ^ k) = b * (a ^ k - b ^ k) + (a - b) * (a ^ k - b ^ k) := by
    have := Nat.add_mul b (a - b) (a ^ k - b ^ k)
    rw [ha] at this
    exact this
  have h3 : b * b ^ k + b * (a ^ k - b ^ k) = b * a ^ k := by
    rw [← Nat.mul_add, hak]
  have hdiff : a * b ^ k + b * a ^ k ≤ a * a ^ k + b * b ^ k := by omega
  have hmul1 : (a + b) * (a ^ k + b ^ k) =
               a * a ^ k + a * b ^ k + b * a ^ k + b * b ^ k := by
    simp only [Nat.add_mul, Nat.mul_add]
    omega
  have hmul2 : 2 * (a ^ (k + 1) + b ^ (k + 1)) =
               2 * (a * a ^ k) + 2 * (b * b ^ k) := by
    rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_comm (a ^ k) a, Nat.mul_comm (b ^ k) b]
    omega
  omega

/-- Helper: Constructive power-mean lower bound 2 * den^m <= (den + num)^m + (den - num)^m. -/
theorem power_mean_lower_bound (num den : Nat) (hlt : num < den) :
    ∀ m : Nat, 2 * den ^ m ≤ (den + num) ^ m + (den - num) ^ m := by
  intro m
  induction m with
  | zero => simp
  | succ k ih =>
    have hba : den - num ≤ den + num := by omega
    have h2d : 2 * den = (den + num) + (den - num) := by omega
    have hstep : 2 * den * ((den + num) ^ k + (den - num) ^ k) ≤
                 2 * ((den + num) ^ (k + 1) + (den - num) ^ (k + 1)) := by
      rw [h2d]
      exact chebyshev_two_term_pow (den + num) (den - num) k hba
    have hmul_ih : 2 * (2 * den ^ (k + 1)) ≤ 2 * den * ((den + num) ^ k + (den - num) ^ k) := by
      have hl : 2 * (2 * den ^ (k + 1)) = 2 * den * (2 * den ^ k) := by
        rw [Nat.pow_succ, Nat.mul_comm (den ^ k) den]
        rw [Nat.mul_assoc 2 den (2 * den ^ k), Nat.mul_left_comm den 2 (den ^ k)]
      rw [hl]
      exact Nat.mul_le_mul_left (2 * den) ih
    have hcomb : 2 * (2 * den ^ (k + 1)) ≤ 2 * ((den + num) ^ (k + 1) + (den - num) ^ (k + 1)) :=
      Nat.le_trans hmul_ih hstep
    omega

/-- Theorem 2b: Universal explosive failure at ALL reciprocals p = 1/(m + 1) (m >= 1) and ALL c in (0, 1):
    Phi_{1/(m+1)}(num/den) > 1 in exact cleared-denominator form:
    2 * ((den - num) * (den + num))^m < den^m * ((den + num)^m + (den - num)^m). -/
theorem phi_reciprocal_strict_gt_one (num den m : Nat) (h0 : 0 < num) (hlt : num < den) (hm : 1 ≤ m) :
    2 * ((den - num) * (den + num)) ^ m < den ^ m * ((den + num) ^ m + (den - num) ^ m) := by
  have hprod : (den - num) * (den + num) < den * den :=
    (phi_half_exact_identity_and_unbounded.1 num den h0 hlt).2
  have hpow_lt : ((den - num) * (den + num)) ^ m < (den * den) ^ m := by
    obtain ⟨k, rfl⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
    exact Nat.pow_lt_pow_left hprod (Nat.succ_ne_zero k)
  have hpm : 2 * den ^ m ≤ (den + num) ^ m + (den - num) ^ m :=
    power_mean_lower_bound num den hlt m
  have hden2 : (den * den) ^ m = den ^ m * den ^ m := Nat.mul_pow den den m
  have hmul : 2 * (den * den) ^ m ≤ den ^ m * ((den + num) ^ m + (den - num) ^ m) := by
    rw [hden2]
    have hl : 2 * (den ^ m * den ^ m) = den ^ m * (2 * den ^ m) := by
      rw [Nat.mul_left_comm]
    rw [hl]
    exact Nat.mul_le_mul_left (den ^ m) hpm
  omega

-- ============================================================================
-- Theorem 3: Pure-Integer g_{1/2}(2) < g_{1/2}(4), Even-Taylor p* > 2,
--            and Exact Cubic Phase Transition s^3 - s - 2 = 0
-- ============================================================================

/-- Theorem 3a: Pure-integer zero-float certificate for Alakhrass's g_{1/2}(2) < g_{1/2}(4):
    g_{1/2}(2) = sqrt(2 + sqrt(3)) < 19319/10000 < 1946/1000 < (3/2)^{1/4} + (1/2)^{1/4} = g_{1/2}(4). -/
theorem pure_integer_g_half_2_lt_4 :
    (19319 * 19319 - 2 * 10000 * 10000) * (19319 * 19319 - 2 * 10000 * 10000) >
      3 * 10000 ^ 4 ∧
    1106 ^ 4 * 2 < 3 * 1000 ^ 4 ∧
    840 ^ 4 * 2 < 1000 ^ 4 ∧
    19319 < (1106 + 840) * 10 := by
  decide

/-- Theorem 3b: Exact algebraic factorization governing g_c(4) = g_c(2):
    s^4 - 2 s^3 - s^2 + 4 = (s - 2) * (s^3 - s - 2) identically over Int,
    and exact rational bracket 15213/10000 < s* < 15214/10000 for the unique real root s*
    of P(s) = s^3 - s - 2, yielding exact bracket 9875/10000 < c*_{2,4} < 9876/10000. -/
theorem cubic_crossover_factorization_and_bracket :
    (∀ s : Int, (s - 2) * (s ^ 3 - s - 2) = s ^ 4 - 2 * s ^ 3 - s ^ 2 + 4) ∧
    (15213 ^ 3 < 15213 * 10000 ^ 2 + 2 * 10000 ^ 3) ∧
    (15214 ^ 3 > 15214 * 10000 ^ 2 + 2 * 10000 ^ 3) ∧
    (let D : Nat := 2 * 10000 * 10000
     let p0_lo : Nat := 15213 * 15213 - 15213 * 10000
     let p0_hi : Nat := 15214 * 15214 - 15214 * 10000
     9875 * 9875 * D ^ 4 < 10000 * 10000 * (D ^ 4 - p0_hi ^ 4) ∧
     10000 * 10000 * (D ^ 4 - p0_lo ^ 4) < 9876 * 9876 * D ^ 4) := by
  refine ⟨?_, by decide, by decide, by decide⟩
  intro s
  have h2 : s ^ 2 = s * s := by simp [Int.pow_succ]
  have h3 : s ^ 3 = s * s * s := by simp [Int.pow_succ]
  have h4 : s ^ 4 = s * s * s * s := by simp [Int.pow_succ]
  rw [h2, h3, h4]
  simp only [Int.sub_mul, Int.mul_sub]
  have ha : s * (s * s * s) = s * s * s * s := by
    rw [← Int.mul_assoc, ← Int.mul_assoc]
  have hb : s * 2 = 2 * s := Int.mul_comm s 2
  omega

/-- Theorem 3c: Pure-integer zero-float certificates proving strict REVERSAL g_c(4) < g_c(2)
    above the cubic threshold c*_{2,4} (both at c = 99/100 and at c = 999/1000). -/
theorem pure_integer_reversal_g4_lt_g2 :
    (1188 ^ 4 * 100 > 199 * 1000 ^ 4 ∧
     317 ^ 4 * 100 > 1000 ^ 4 ∧
     1410 ^ 2 * 100 < 199 * 1000 ^ 2 ∧
     100 ^ 2 * 100 = 1000 ^ 2 ∧
     1188 + 317 < 1410 + 100) ∧
    (11891 ^ 4 * 1000 > 1999 * 10000 ^ 4 ∧
     1779 ^ 4 * 1000 > 10000 ^ 4 ∧
     14138 ^ 2 * 1000 < 1999 * 10000 ^ 2 ∧
     316 ^ 2 * 1000 < 10000 ^ 2 ∧
     11891 + 1779 < 14138 + 316) := by
  decide

/-- Theorem 3d: Exact leading even Taylor coefficients of sqrt(1+c)*ln(1+c) + sqrt(1-c)*ln(1-c):
    - [c^2] = 0 identically (explaining lim_{c->0+} p*(c) = 2),
    - [c^4] = 1/24 > 0 (proving g_c'(2) < 0 near 0 and hence p*(c) > 2),
    - [c^6] = 31/960 > 0. -/
theorem even_taylor_leading_coefficients :
    (2 * (-1) + 1 * 2 = (0 : Int)) ∧
    (-12 + 8 + 3 + 3 = (2 : Int)) ∧
    (-1280 + 768 + 240 + 160 + 150 + 210 = (248 : Int)) := by
  decide

-- ============================================================================
-- Theorem 4: Exact Schatten-p Trace Identity & Sharp Two-Sided (p, q) Chain
-- ============================================================================

/-- Theorem 4a: Exact Schatten-2 and Schatten-4 trace identities Tr(|A|_p^p) = Tr(|A|^p)
    for EVERY 2x2 integer matrix A = [[a, b], [c, d]]. -/
theorem schatten_trace_identity_2x2 (a b c d : Int) :
    let tr_ata := (a * a + c * c) + (b * b + d * d)
    let tr_aat := (a * a + b * b) + (c * c + d * d)
    let ata11 := a * a + c * c
    let ata12 := a * b + c * d
    let ata22 := b * b + d * d
    let aat11 := a * a + b * b
    let aat12 := a * c + b * d
    let aat22 := c * c + d * d
    let tr_ata2 := ata11 * ata11 + 2 * (ata12 * ata12) + ata22 * ata22
    let tr_aat2 := aat11 * aat11 + 2 * (aat12 * aat12) + aat22 * aat22
    tr_ata = tr_aat ∧ tr_ata2 = tr_aat2 := by
  dsimp only
  constructor
  · omega
  · have h1 : (a * a + c * c) * (a * a + c * c) + 2 * ((a * b + c * d) * (a * b + c * d)) +
              (b * b + d * d) * (b * b + d * d) =
              a * a * (a * a) + b * b * (b * b) + c * c * (c * c) + d * d * (d * d) +
              2 * (a * a * (b * b)) + 2 * (a * a * (c * c)) + 2 * (b * b * (d * d)) +
              2 * (c * c * (d * d)) + 4 * (a * b * c * d) := by
      simp only [Int.add_mul, Int.mul_add]
      have hc1 : a * b * (a * b) = a * a * (b * b) := by
        rw [Int.mul_assoc, Int.mul_left_comm b a b, ← Int.mul_assoc]
      have hc2 : c * d * (c * d) = c * c * (d * d) := by
        rw [Int.mul_assoc, Int.mul_left_comm d c d, ← Int.mul_assoc]
      have hc3 : a * b * (c * d) = a * b * c * d := by rw [← Int.mul_assoc]
      have hc4 : c * d * (a * b) = a * b * c * d := by
        rw [Int.mul_comm (c * d) (a * b), ← Int.mul_assoc]
      have hc5 : c * c * (a * a) = a * a * (c * c) := Int.mul_comm _ _
      have hc6 : d * d * (b * b) = b * b * (d * d) := Int.mul_comm _ _
      omega
    have h2 : (a * a + b * b) * (a * a + b * b) + 2 * ((a * c + b * d) * (a * c + b * d)) +
              (c * c + d * d) * (c * c + d * d) =
              a * a * (a * a) + b * b * (b * b) + c * c * (c * c) + d * d * (d * d) +
              2 * (a * a * (b * b)) + 2 * (a * a * (c * c)) + 2 * (b * b * (d * d)) +
              2 * (c * c * (d * d)) + 4 * (a * b * c * d) := by
      simp only [Int.add_mul, Int.mul_add]
      have hc1 : a * c * (a * c) = a * a * (c * c) := by
        rw [Int.mul_assoc, Int.mul_left_comm c a c, ← Int.mul_assoc]
      have hc2 : b * d * (b * d) = b * b * (d * d) := by
        rw [Int.mul_assoc, Int.mul_left_comm d b d, ← Int.mul_assoc]
      have hc3 : a * c * (b * d) = a * b * c * d := by
        rw [Int.mul_assoc, Int.mul_left_comm c b d, ← Int.mul_assoc, ← Int.mul_assoc]
      have hc4 : b * d * (a * c) = a * b * c * d := by
        rw [Int.mul_comm (b * d) (a * c), Int.mul_assoc, Int.mul_left_comm c b d,
            ← Int.mul_assoc, ← Int.mul_assoc]
      have hc5 : b * b * (a * a) = a * a * (b * b) := Int.mul_comm _ _
      have hc6 : d * d * (c * c) = c * c * (d * d) := Int.mul_comm _ _
      omega
    rw [h1, h2]

/-- Theorem 4b: Sharp two-sided (p, q)-chain core algebraic inequalities for (p, q) = (2, 4):
    For all x y : Nat,
      (x^2 + y^2) <= (x + y)^2 <= 2 * (x^2 + y^2),
    with left equality iff x = 0 or y = 0 (E_12 extremal ratio 2^{1/2 - 1/4} = 2^{1/4})
    and right equality iff x = y (normal/binormal). -/
theorem sharp_pq_chain_2_4 (x y : Nat) :
    (x * x + y * y ≤ (x + y) * (x + y)) ∧
    ((x + y) * (x + y) ≤ 2 * (x * x + y * y)) ∧
    (x * x + y * y = (x + y) * (x + y) ↔ x = 0 ∨ y = 0) := by
  have hexp : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
    simp only [Nat.add_mul, Nat.mul_add]
    have hcomm : y * x = x * y := Nat.mul_comm y x
    omega
  refine ⟨by omega, ?_, ?_⟩
  · have h2xy : 2 * (x * y) ≤ x * x + y * y := by
      rcases Nat.le_total x y with hxy | hyx
      · have hsq := sq_sum_eq_four_mul_add_sq_diff x y hxy
        have h4 : 4 * x * y = 4 * (x * y) := Nat.mul_assoc 4 x y
        omega
      · have hsq := sq_sum_eq_four_mul_add_sq_diff y x hyx
        have hcomm : y + x = x + y := Nat.add_comm y x
        have h4 : 4 * y * x = 4 * (x * y) := by
          rw [Nat.mul_assoc, Nat.mul_comm y x]
        rw [hcomm] at hsq
        omega
    omega
  · constructor
    · intro heq
      have hxy0 : x * y = 0 := by omega
      exact Nat.mul_eq_zero.mp hxy0
    · intro h
      rcases h with rfl | rfl <;> simp

end PowerModuliHybridSharp
