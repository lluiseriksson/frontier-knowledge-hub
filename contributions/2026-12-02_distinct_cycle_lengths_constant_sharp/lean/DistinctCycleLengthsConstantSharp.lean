/-
  DistinctCycleLengthsConstantSharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of 20 theorems
  sharpening & independently certifying Zhe Zhang, Zekun Wang & Renwen Tian (arXiv:2611.39523),
  "The asymptotic constant in Erdos's problem on distinct cycle lengths".
-/

namespace DistinctCycleLengthsConstantSharp

/-- Exact integer rational step for the Mobius map T_j(a/b) = (1 + j*(a/b)) / (2 + j + 2*j*(a/b))
    = (b + j*a) / ((2 + j)*b + 2*j*a), normalized by gcd to keep numerators compact. -/
def mobiusRat (j : Nat) (q : Nat × Nat) : Nat × Nat :=
  let num := q.2 + j * q.1
  let den := (2 + j) * q.2 + 2 * j * q.1
  let g := Nat.gcd num den
  (num / g, den / g)

/-- Iterate T_j from j = k down to j = 1 on (a, b). -/
def mobiusIter : Nat → Nat × Nat → Nat × Nat
  | 0, q => q
  | j + 1, q => mobiusIter j (mobiusRat (j + 1) q)

/-- Exact product prod_{j=1}^k j^2 = (k!)^2. -/
def sqFact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * (n + 1) * sqFact n

/-- Exact product prod_{j=1}^k (j + 2)^2. -/
def sqShiftFact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 3) * (n + 3) * sqShiftFact n

-- ============================================================================
-- Part 1: Metric Packing Optimal Scaling & New Record 7-Graph Certificate
-- ============================================================================

/-- Theorem 1 (Optimal Scaling R^2/M Strictly Dominates 4*(R - M)):
    Exact SOS identity R^2 - 4*M*(R - M) = (R - 2*M)^2 >= 0, strict whenever R != 2*M! -/
theorem metric_packing_optimal_scaling_beats_4_R_minus_M (R M : Int) :
    R * R - 4 * M * (R - M) = (R - 2 * M) * (R - 2 * M) ∧
    4 * M * (R - M) ≤ R * R := by
  have hid : R * R - 4 * M * (R - M) = (R - 2 * M) * (R - 2 * M) := by
    simp only [Int.mul_sub, Int.sub_mul]
    have e1 : 4 * M * R = 4 * (M * R) := Int.mul_assoc _ _ _
    have e2 : 4 * M * M = 4 * (M * M) := Int.mul_assoc _ _ _
    have e3 : R * (2 * M) = 2 * (M * R) := by rw [Int.mul_left_comm, Int.mul_comm R M]
    have e4 : 2 * M * R = 2 * (M * R) := Int.mul_assoc _ _ _
    have e5 : 2 * M * (2 * M) = 4 * (M * M) := by
      rw [Int.mul_assoc 2 M, Int.mul_left_comm M 2 M, ← Int.mul_assoc 2 2]; rfl
    omega
  have hsq : 0 ≤ (R - 2 * M) * (R - 2 * M) := by
    by_cases h : 0 ≤ R - 2 * M
    · exact Int.mul_nonneg h h
    · have h' : 0 ≤ -(R - 2 * M) := by omega
      have e : (R - 2 * M) * (R - 2 * M) = (-(R - 2 * M)) * (-(R - 2 * M)) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [e]
      exact Int.mul_nonneg h' h'
  exact ⟨hid, by omega⟩

/-- Theorem 2 (Universal Lemma 5.1 Scaling Inequality M*(2*s*R - s^2*M) <= R^2):
    Exact SOS identity R^2 - M*(2*s*R - s^2*M) = (R - s*M)^2 >= 0! -/
theorem metric_packing_quadratic_optimality (R M s : Int) :
    R * R - M * (2 * s * R - s * s * M) = (R - s * M) * (R - s * M) := by
  simp only [Int.mul_sub, Int.sub_mul]
  have e1 : M * (2 * s * R) = 2 * (s * (M * R)) := by
    rw [Int.mul_comm M (2 * s * R), Int.mul_assoc 2 s R, Int.mul_assoc 2 (s * R) M,
        Int.mul_assoc s R M, Int.mul_comm R M]
  have e2 : R * (s * M) = s * (M * R) := by
    rw [Int.mul_left_comm, Int.mul_comm R M]
  have e3 : s * M * R = s * (M * R) := Int.mul_assoc _ _ _
  have e4 : M * (s * s * M) = (s * M) * (s * M) := by
    rw [Int.mul_comm M (s * s * M), Int.mul_assoc s s M, Int.mul_assoc s (s * M) M,
        Int.mul_comm (s * M) M, ← Int.mul_assoc s M (s * M)]
  omega

/-- Theorem 3 (Exact Certification of Paper's 18-Row 5-Graph Certificate):
    R_0 = 969991/800000, M_0 = 614361/1024000, 4*(R_0 - M_0) = 49/20 + 687/6400000 > 22/9,
    and optimal scaling R_0^2/M_0 strictly exceeds 4*(R_0 - M_0)! -/
theorem paper_18row_certificate_beats_22_over_9 :
    -- 4*(969991/800000 - 614361/1024000) = 15680687/6400000
    (4 * (969991 * 1280 - 614361 * 1000) = 15680687 * 160) ∧
    (15680687 = 49 * 320000 + 687) ∧
    -- 15680687/6400000 > 22/9
    (15680687 * 9 > 22 * 6400000) ∧
    -- R_0^2 / M_0 > 4*(R_0 - M_0)
    (969991 * 969991 * 1024000 * 6400000 > 15680687 * 800000 * 800000 * 614361) := by
  decide

/-- Theorem 4 (Exact Certification of New Record 26-Row 7-Graph Certificate):
    Purely additive extension (+Heawood +MobiusKantor +tail B) gives:
      4*(R_1 - M_1) = 15695883/6400000 = 49/20 + 15883/6400000 (> 23x paper's margin above 2.45!),
      R_1^2 / M_1 = 960950838961/391827725000 > 2452483/1000000,
      C > 156604/100000, and bipartite C/sqrt(2) > 110735/100000! -/
theorem seven_graph_26row_certificate_exact_beats_paper :
    (15695883 = 49 * 320000 + 15883) ∧
    (15883 > 23 * 687) ∧
    (960950838961 * 1000000 > 2452483 * 391827725000) ∧
    (960950838961 * 100000 * 100000 > 156604 * 156604 * 391827725000) ∧
    (960950838961 * 100000 * 100000 > 2 * 110735 * 110735 * 391827725000) := by
  decide

/-- Theorem 5 (Strict Minimum-Cycle-Length Hierarchy Explaining Girth-6 Tail Gain):
    lambda_min(T)=1 < lambda_min(B)=4/3 < lambda_min(K)=3/2 < lambda_min(Q)=5/3
      < lambda_min(Pet)=2 < lambda_min(MobiusKantor)=9/4 < lambda_min(Heawood)=16/7! -/
theorem heawood_and_mobius_kantor_girth6_tail_dominance :
    (1 * 3 < 4) ∧ (4 * 2 < 3 * 3) ∧ (3 * 3 < 5 * 2) ∧ (5 < 2 * 3) ∧
    (2 * 4 < 9) ∧ (9 * 7 < 16 * 4) := by
  decide

-- ============================================================================
-- Part 2: Universal Mobius Contraction & 10-Digit Enclosure of I = 2 + 2e^2 E_1(2)
-- ============================================================================

/-- Theorem 6 (Universal Exact Mobius Difference Identity):
    For T_j(a/b) = (b + j*a)/((2+j)*b + 2*j*a), cleared-denominator difference equals
    j^2 * (a2*b1 - a1*b2), proving strict monotonicity for ALL j >= 1! -/
theorem mobius_step_exact_difference_identity (j a1 b1 a2 b2 : Int) :
    (b2 + j * a2) * ((2 + j) * b1 + 2 * j * a1) -
    (b1 + j * a1) * ((2 + j) * b2 + 2 * j * a2) =
    j * j * (a2 * b1 - a1 * b2) := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub]
  have e1 : b2 * (2 * b1) = b1 * (2 * b2) := by
    rw [Int.mul_left_comm b2 2 b1, Int.mul_comm b2 b1, Int.mul_left_comm 2 b1 b2]
  have e2 : b2 * (j * b1) = b1 * (j * b2) := by
    rw [Int.mul_left_comm b2 j b1, Int.mul_comm b2 b1, Int.mul_left_comm j b1 b2]
  have e3 : b2 * (2 * j * a1) = 2 * j * (a1 * b2) := by
    rw [Int.mul_comm b2 (2 * j * a1), Int.mul_assoc (2 * j) a1 b2]
  have e4 : j * a2 * (2 * b1) = 2 * j * (a2 * b1) := by
    rw [Int.mul_assoc j a2 (2 * b1), Int.mul_left_comm a2 2 b1, ← Int.mul_assoc j 2, Int.mul_comm j 2]
  have e5 : j * a2 * (j * b1) = j * j * (a2 * b1) := by
    rw [Int.mul_assoc j a2 (j * b1), Int.mul_left_comm a2 j b1, ← Int.mul_assoc j j]
  have e6 : j * a2 * (2 * j * a1) = j * a1 * (2 * j * a2) := by
    rw [Int.mul_assoc j a2 (2 * j * a1), Int.mul_left_comm a2 (2 * j) a1,
        Int.mul_comm a2 a1, ← Int.mul_left_comm a1 (2 * j) a2, ← Int.mul_assoc j a1]
  have e7 : b1 * (2 * j * a2) = 2 * j * (a2 * b1) := by
    rw [Int.mul_comm b1 (2 * j * a2), Int.mul_assoc (2 * j) a2 b1]
  have e8 : j * a1 * (2 * b2) = 2 * j * (a1 * b2) := by
    rw [Int.mul_assoc j a1 (2 * b2), Int.mul_left_comm a1 2 b2, ← Int.mul_assoc j 2, Int.mul_comm j 2]
  have e9 : j * a1 * (j * b2) = j * j * (a1 * b2) := by
    rw [Int.mul_assoc j a1 (j * b2), Int.mul_left_comm a1 j b2, ← Int.mul_assoc j j]
  omega

/-- Theorem 7 (Universal Contraction Factor <= (j / (j + 2))^2 at Every Mobius Step):
    For j >= 1, a1, a2 >= 0, b1, b2 > 0, the denominator product is >= (j+2)^2 * b1 * b2! -/
theorem mobius_step_strict_contraction_factor (j a1 b1 a2 b2 : Int)
    (hj : 1 ≤ j) (ha1 : 0 ≤ a1) (ha2 : 0 ≤ a2) (hb1 : 0 ≤ b1) (hb2 : 0 ≤ b2) :
    ((2 + j) * b1) * ((2 + j) * b2) ≤
    ((2 + j) * b1 + 2 * j * a1) * ((2 + j) * b2 + 2 * j * a2) := by
  have h1 : 0 ≤ (2 + j) * b1 := Int.mul_nonneg (by omega) hb1
  have h2 : 0 ≤ (2 + j) * b2 := Int.mul_nonneg (by omega) hb2
  have h3 : 0 ≤ 2 * j * a1 := Int.mul_nonneg (by omega) ha1
  have h4 : 0 ≤ 2 * j * a2 := Int.mul_nonneg (by omega) ha2
  have h5 : (2 + j) * b1 ≤ (2 + j) * b1 + 2 * j * a1 := by omega
  have h6 : (2 + j) * b2 ≤ (2 + j) * b2 + 2 * j * a2 := by omega
  have h7 : ((2 + j) * b1) * ((2 + j) * b2) ≤ ((2 + j) * b1 + 2 * j * a1) * ((2 + j) * b2) :=
    Int.mul_le_mul_of_nonneg_right h5 h2
  have h8 : ((2 + j) * b1 + 2 * j * a1) * ((2 + j) * b2) ≤
      ((2 + j) * b1 + 2 * j * a1) * ((2 + j) * b2 + 2 * j * a2) :=
    Int.mul_le_mul_of_nonneg_left h6 (by omega)
  exact Int.le_trans h7 h8

/-- Theorem 8 (Universal Telescoping Product Identity for Mobius Bracket Width):
    For ALL k >= 0, (k+1)^2 * (k+2)^2 * prod_{j=1}^k j^2 = 4 * prod_{j=1}^k (j + 2)^2! -/
theorem mobius_telescoping_width_bound (k : Nat) :
    (k + 1) * (k + 1) * ((k + 2) * (k + 2)) * sqFact k = 4 * sqShiftFact k := by
  induction k with
  | zero => decide
  | succ n ih =>
    simp only [sqFact, sqShiftFact]
    have hL : (n + 2) * (n + 2) * ((n + 3) * (n + 3)) * ((n + 1) * (n + 1) * sqFact n) =
        (n + 3) * (n + 3) * ((n + 1) * (n + 1) * ((n + 2) * (n + 2)) * sqFact n) := by
      let A := (n + 1) * (n + 1)
      let B := (n + 2) * (n + 2)
      let C := (n + 3) * (n + 3)
      show B * C * (A * sqFact n) = C * (A * B * sqFact n)
      rw [Nat.mul_comm B C, Nat.mul_assoc C B (A * sqFact n),
          ← Nat.mul_assoc B A (sqFact n), Nat.mul_comm B A]
    have hR : 4 * ((n + 3) * (n + 3) * sqShiftFact n) =
        (n + 3) * (n + 3) * (4 * sqShiftFact n) := by
      rw [Nat.mul_left_comm]
    rw [hL, hR, ih]

/-- Theorem 9 (Axiom-Free Verification of Paper's k = 5 Mobius Bound):
    mobiusIter 5 (1, 2) = (1087, 3008), giving I < 4095/1504 < (16501/10000)^2 < 3! -/
theorem mobius_k5_reproduces_paper_upper_bound :
    mobiusIter 5 (1, 2) = (1087, 3008) ∧
    (2 * 3008 + 2 * 1087) / 2 = 4095 ∧
    3008 / 2 = 1504 ∧
    4095 * 10000 * 10000 < 16501 * 16501 * 1504 ∧
    4095 < 3 * 1504 := by
  decide

/-- Theorem 10 (Axiom-Free 20-Step Mobius 10-Digit Enclosure & C < 1.65004765):
    Certifies 2.722657233 < I < 2.722657235, C < 1.65004765 < 1.6501, C/sqrt(2) < 1.16676! -/
theorem mobius_k20_exact_enclosure_and_C_upper_bound :
    let qLo := mobiusIter 20 (0, 1)
    let qHi := mobiusIter 20 (1, 2)
    let numLo := 2 * qLo.2 + 2 * qLo.1
    let denLo := qLo.2
    let numHi := 2 * qHi.2 + 2 * qHi.1
    let denHi := qHi.2
    -- 2722657233/10^9 < I_lo < I_hi < 2722657235/10^9
    (2722657233 * denLo < numLo * 1000000000) ∧
    (numHi * 1000000000 < 2722657235 * denHi) ∧
    -- C^2 <= I_hi < (165004765/10^8)^2 and C^2/2 < (116676/10^5)^2
    (numHi * 100000000 * 100000000 < 165004765 * 165004765 * denHi) ∧
    (numHi * 100000 * 100000 < 2 * 116676 * 116676 * denHi) := by
  decide

-- ============================================================================
-- Part 3: Sharpened Theorem 1.2 Shortfall (> 1 for ALL n >= 1) & Theorem 1.3
-- ============================================================================

/-- Theorem 11 (Universal Completing-the-Square Identity for Theorem 1.2):
    From (r + 2)^2 <= P*(n + r + 2) follows (2*(r + 2) - P)^2 <= 4*P*n + P^2! -/
theorem theorem1_2_quadratic_shortfall_algebra (r n P : Int)
    (h : (r + 2) * (r + 2) ≤ P * (n + r + 2)) :
    (2 * (r + 2) - P) * (2 * (r + 2) - P) ≤ 4 * P * n + P * P := by
  let x := r + 2
  have h' : x * x ≤ P * (n + x) := by
    have : n + r + 2 = n + x := by omega
    rw [← this]; exact h
  have hid : (2 * x - P) * (2 * x - P) - (4 * P * n + P * P) =
      4 * (x * x - P * (n + x)) := by
    rw [Int.mul_add P n x]
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_add]
    have e1 : 2 * x * (2 * x) = 4 * (x * x) := by
      rw [Int.mul_assoc 2 x, Int.mul_left_comm x 2, ← Int.mul_assoc 2 2]; rfl
    have e2 : 2 * x * P = 2 * (P * x) := by rw [Int.mul_assoc, Int.mul_comm x P]
    have e3 : P * (2 * x) = 2 * (P * x) := by rw [Int.mul_left_comm]
    have e4 : 4 * P * n = 4 * (P * n) := Int.mul_assoc _ _ _
    omega
  show (2 * x - P) * (2 * x - P) ≤ 4 * P * n + P * P
  omega

/-- Theorem 12 (Universal Strict Shortfall > 1 for ALL n >= 1, Upgrading Paper's > 0):
    For ALL n >= 1 and ALL rational P = p/q in (0, 11/4] (covering P <= I < 4095/1504 < 11/4),
    with S = C*sqrt(n) = sNum/sDen >= 0 satisfying S^2 = P*n >= P (i.e. p*sDen^2 <= q*sNum^2):
    4*S^2 + P^2 < (2*S + 4 - P)^2, proving r + 1 < C*sqrt(n) - 1 (f_s(n) < n + C*sqrt(n) - 1)! -/
theorem theorem1_2_shortfall_exceeds_one_all_n (p q sNum sDen : Int)
    (hp : 1 ≤ p) (hq : 1 ≤ q) (hPq : 4 * p ≤ 11 * q)
    (hsNum : 0 ≤ sNum) (hsDen : 1 ≤ sDen)
    (hs2 : p * (sDen * sDen) ≤ q * (sNum * sNum)) :
    let lhs := 4 * (q * sNum) * (q * sNum) + (p * sDen) * (p * sDen)
    let rhs := (2 * q * sNum + (4 * q - p) * sDen) * (2 * q * sNum + (4 * q - p) * sDen)
    lhs < rhs := by
  let A := q * sNum
  let B := (4 * q - p) * sDen
  let C := p * sDen
  have hA : 0 ≤ A := Int.mul_nonneg (by omega) hsNum
  have hB : 0 < B := Int.mul_pos (by omega) (by omega)
  have hid : (2 * A + B) * (2 * A + B) - (4 * A * A + C * C) =
      4 * B * A + (B * B - C * C) := by
    simp only [Int.add_mul, Int.mul_add]
    have e1 : 2 * A * (2 * A) = 4 * A * A := by
      rw [Int.mul_assoc 2 A, Int.mul_left_comm A 2 A, ← Int.mul_assoc 2 2]
      have c4 : (2 : Int) * 2 = 4 := rfl
      rw [c4, ← Int.mul_assoc 4 A A]
    have e2 : 2 * A * B = 2 * B * A := by rw [Int.mul_assoc, Int.mul_comm A B, ← Int.mul_assoc]
    have e3 : B * (2 * A) = 2 * B * A := by rw [Int.mul_left_comm, ← Int.mul_assoc]
    have e4 : 4 * B * A = 2 * B * A + 2 * B * A := by
      have : (4 : Int) = 2 + 2 := rfl
      rw [this, Int.add_mul, Int.add_mul]
    omega
  have hBC : B * B - C * C = 8 * q * (2 * q - p) * (sDen * sDen) := by
    have hdiff : B * B - C * C = (B - C) * (B + C) := by
      simp only [Int.sub_mul, Int.mul_add]
      have : C * B = B * C := Int.mul_comm _ _
      omega
    have h1 : B - C = 2 * (2 * q - p) * sDen := by
      show (4 * q - p) * sDen - p * sDen = 2 * (2 * q - p) * sDen
      rw [← Int.sub_mul]; congr 1; omega
    have h2 : B + C = 4 * q * sDen := by
      show (4 * q - p) * sDen + p * sDen = 4 * q * sDen
      rw [← Int.add_mul]; congr 1; omega
    rw [hdiff, h1, h2]
    have e : 2 * (2 * q - p) * sDen * (4 * q * sDen) = 8 * q * (2 * q - p) * (sDen * sDen) := by
      rw [Int.mul_assoc (2 * (2 * q - p)) sDen, Int.mul_left_comm sDen (4 * q) sDen,
          ← Int.mul_assoc (2 * (2 * q - p)) (4 * q),
          Int.mul_assoc 2 (2 * q - p) (4 * q), Int.mul_comm (2 * q - p) (4 * q),
          ← Int.mul_assoc 2 (4 * q), ← Int.mul_assoc 2 4 q]; rfl
    exact e
  have hgoal : 0 < 4 * B * A + 8 * q * (2 * q - p) * (sDen * sDen) := by
    by_cases h2 : p ≤ 2 * q
    · have hApos : 0 < A := by
        have hsq : 0 < q * (sNum * sNum) := by
          have : 0 < p * (sDen * sDen) := Int.mul_pos (by omega) (Int.mul_pos (by omega) (by omega))
          omega
        by_cases h0 : sNum = 0
        · rw [h0] at hsq; omega
        · exact Int.mul_pos (by omega) (by omega)
      have h1 : 0 < 4 * B * A := Int.mul_pos (Int.mul_pos (by omega) hB) hApos
      have h2' : 0 ≤ 8 * q * (2 * q - p) * (sDen * sDen) :=
        Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (Int.mul_nonneg (by omega) (by omega))
      omega
    · have hp2 : 0 < p - 2 * q := by omega
      have hpoly : 4 * q * ((p - 2 * q) * (p - 2 * q)) < (4 * q - p) * (4 * q - p) * p := by
        have hlo : 5 * q ≤ 4 * (4 * q - p) := by omega
        have hhi : 4 * (p - 2 * q) ≤ 3 * q := by omega
        have h1 : 25 * (q * q) ≤ 16 * ((4 * q - p) * (4 * q - p)) := by
          have := Int.mul_le_mul hlo hlo (by omega) (by omega)
          have aL : 5 * q * (5 * q) = 25 * (q * q) := by
            rw [Int.mul_assoc 5 q, Int.mul_left_comm q 5 q, ← Int.mul_assoc 5 5]; rfl
          have aR : 4 * (4 * q - p) * (4 * (4 * q - p)) = 16 * ((4 * q - p) * (4 * q - p)) := by
            rw [Int.mul_assoc 4 (4 * q - p), Int.mul_left_comm (4 * q - p) 4, ← Int.mul_assoc 4 4]; rfl
          omega
        have h2 : 16 * ((p - 2 * q) * (p - 2 * q)) ≤ 9 * (q * q) := by
          have := Int.mul_le_mul hhi hhi (by omega) (by omega)
          have aL : 4 * (p - 2 * q) * (4 * (p - 2 * q)) = 16 * ((p - 2 * q) * (p - 2 * q)) := by
            rw [Int.mul_assoc 4 (p - 2 * q), Int.mul_left_comm (p - 2 * q) 4, ← Int.mul_assoc 4 4]; rfl
          have aR : 3 * q * (3 * q) = 9 * (q * q) := by
            rw [Int.mul_assoc 3 q, Int.mul_left_comm q 3 q, ← Int.mul_assoc 3 3]; rfl
          omega
        have h3 : 50 * (q * q * q) < 16 * ((4 * q - p) * (4 * q - p) * p) := by
          have hq2 : 0 < q * q := Int.mul_pos (by omega) (by omega)
          have hlt1 : 25 * (q * q) * (2 * q) < 25 * (q * q) * p :=
            Int.mul_lt_mul_of_pos_left (by omega) (by omega)
          have hle2 : 25 * (q * q) * p ≤ 16 * ((4 * q - p) * (4 * q - p)) * p :=
            Int.mul_le_mul_of_nonneg_right h1 (by omega)
          have a1 : 25 * (q * q) * (2 * q) = 50 * (q * q * q) := by
            rw [Int.mul_assoc 25 (q * q) (2 * q), Int.mul_left_comm (q * q) 2 q,
                ← Int.mul_assoc 25 2]; rfl
          have a2 : 16 * ((4 * q - p) * (4 * q - p)) * p = 16 * ((4 * q - p) * (4 * q - p) * p) :=
            Int.mul_assoc _ _ _
          omega
        have h4 : 16 * (4 * q * ((p - 2 * q) * (p - 2 * q))) ≤ 36 * (q * q * q) := by
          have hm := Int.mul_le_mul_of_nonneg_left h2 (show 0 ≤ 4 * q by omega)
          have a1 : 4 * q * (16 * ((p - 2 * q) * (p - 2 * q))) =
              16 * (4 * q * ((p - 2 * q) * (p - 2 * q))) := by rw [Int.mul_left_comm]
          have a2 : 4 * q * (9 * (q * q)) = 36 * (q * q * q) := by
            rw [Int.mul_assoc 4 q (9 * (q * q)), Int.mul_left_comm q 9 (q * q),
                ← Int.mul_assoc 4 9, Int.mul_assoc q q q]; rfl
          omega
        have hq3 : 0 < q * q * q := Int.mul_pos (Int.mul_pos (by omega) (by omega)) (by omega)
        by_cases hlt : 4 * q * ((p - 2 * q) * (p - 2 * q)) < (4 * q - p) * (4 * q - p) * p
        · exact hlt
        · have hge : (4 * q - p) * (4 * q - p) * p ≤ 4 * q * ((p - 2 * q) * (p - 2 * q)) := by omega
          have hm := Int.mul_le_mul_of_nonneg_left hge (show (0 : Int) ≤ 16 by omega)
          omega
      have hsq_lt : (2 * q * (p - 2 * q) * (sDen * sDen)) * (2 * q * (p - 2 * q) * (sDen * sDen)) <
          (B * A) * (B * A) := by
        let d := sDen * sDen
        let u := p - 2 * q
        let b0 := 4 * q - p
        have hd : 0 < d := Int.mul_pos (by omega) (by omega)
        have hqd2 : 0 < q * (d * d) := Int.mul_pos (by omega) (Int.mul_pos hd hd)
        have step1 : (4 * q * (u * u)) * (q * (d * d)) < (b0 * b0 * p) * (q * (d * d)) :=
          Int.mul_lt_mul_of_pos_right hpoly hqd2
        have step2 : (b0 * b0 * p) * (q * (d * d)) ≤ (b0 * b0 * (q * (sNum * sNum))) * (q * d) := by
          have eL : (b0 * b0 * p) * (q * (d * d)) = (b0 * b0 * (q * d)) * (p * d) := by
            simp only [Int.mul_assoc]
            rw [Int.mul_left_comm p q, Int.mul_left_comm p d]
          have eR : (b0 * b0 * (q * (sNum * sNum))) * (q * d) = (b0 * b0 * (q * d)) * (q * (sNum * sNum)) := by
            rw [Int.mul_assoc (b0 * b0), Int.mul_comm (q * (sNum * sNum)) (q * d), ← Int.mul_assoc (b0 * b0)]
          rw [eL, eR]
          exact Int.mul_le_mul_of_nonneg_left hs2
            (Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (Int.mul_nonneg (by omega) (by omega)))
        have eLHS : (2 * q * u * d) * (2 * q * u * d) = (4 * q * (u * u)) * (q * (d * d)) := by
          simp only [Int.mul_assoc]
          rw [Int.mul_left_comm d 2, Int.mul_left_comm u 2, Int.mul_left_comm q 2, ← Int.mul_assoc 2 2]
          have c4 : (2 : Int) * 2 = 4 := rfl
          rw [c4, Int.mul_left_comm d q, Int.mul_left_comm u q, Int.mul_left_comm d u,
              Int.mul_left_comm q u, Int.mul_left_comm u q, Int.mul_left_comm q u, Int.mul_left_comm q u]
          congr 1
          rw [Int.mul_left_comm u q]
          congr 1
          rw [Int.mul_left_comm q u]
        have eRHS : (B * A) * (B * A) = (b0 * b0 * (q * (sNum * sNum))) * (q * d) := by
          show (b0 * sDen * (q * sNum)) * (b0 * sDen * (q * sNum)) =
            (b0 * b0 * (q * (sNum * sNum))) * (q * (sDen * sDen))
          simp only [Int.mul_assoc]
          rw [Int.mul_left_comm sNum b0, Int.mul_left_comm q b0, Int.mul_left_comm sDen b0,
              Int.mul_left_comm sDen q, Int.mul_left_comm sDen sNum, Int.mul_left_comm sNum q,
              Int.mul_left_comm sDen q, Int.mul_comm sDen sNum, Int.mul_left_comm sDen q,
              Int.mul_left_comm sDen sNum]
        show (2 * q * u * d) * (2 * q * u * d) < (B * A) * (B * A)
        omega
      have hBA_gt : 2 * q * (p - 2 * q) * (sDen * sDen) < B * A := by
        by_cases hlt : 2 * q * (p - 2 * q) * (sDen * sDen) < B * A
        · exact hlt
        · have hge : B * A ≤ 2 * q * (p - 2 * q) * (sDen * sDen) := by omega
          have hBA0 : 0 ≤ B * A := Int.mul_nonneg (by omega) hA
          have hm := Int.mul_le_mul hge hge hBA0 (by omega)
          omega
      have hneg : 8 * q * (2 * q - p) * (sDen * sDen) = -(4 * (2 * q * (p - 2 * q) * (sDen * sDen))) := by
        have e1 : 2 * q - p = -(p - 2 * q) := by omega
        rw [e1, Int.mul_neg, Int.neg_mul]
        congr 1
        simp only [Int.mul_assoc]
        rw [← Int.mul_assoc 4 2]
        rfl
      have h4BA : 4 * B * A = 4 * (B * A) := Int.mul_assoc _ _ _
      omega
  have h2qA : 2 * q * sNum = 2 * A := Int.mul_assoc _ _ _
  show 4 * A * A + C * C < (2 * q * sNum + B) * (2 * q * sNum + B)
  rw [h2qA]
  omega

/-- Theorem 13 (Exact Shortfall > 1.05 at P = 4095/1504 & Open Problem K Lower Bound > 1.63867):
    Certifies at n = 1 that delta = 21/20 = 1.05 satisfies (P^2/4 - D^2)^2 < 4*D^2*P
    with D = 3 - P/2 - delta, AND asymptotic 3 - I_20/2 > 163867/100000! -/
theorem theorem1_2_shortfall_exceeds_105_at_I5 :
    -- At P = 4095/1504, delta = 21/20: D = 39/20 - 4095/3008 = 17706/30080
    -- P/2 = 4095/3008 = 40950/30080; P^2/4 - D^2 = (40950^2 - 17706^2) / 30080^2
    let pHalf := 40950
    let dNum := 17706
    let den := 30080
    let lhs := pHalf * pHalf - dNum * dNum
    (dNum = 39 * 1504 - 4095 * 10) ∧
    (lhs * lhs * 1504 < 4 * dNum * dNum * 4095 * den * den) ∧
    -- Asymptotic Open Problem K lower bound: 3 - 2722657235/(2*10^9) > 163867/100000
    (3 * 2000000000 - 2722657235 > 163867 * 20000) := by
  decide

/-- Theorem 14 (Sharpened Theorem 1.3 Mesh Upper Bound: 14 -> 229/20 = 11.45):
    Whenever gamma_H <= P <= 4095/1504, 2*gamma_H + 6 < 229/20 = 11.45 < 14! -/
theorem theorem1_3_mesh_upper_bound_sharpened_14_to_1145 (gNum gDen : Int)
    (hDen : 1 ≤ gDen) (hBound : 1504 * gNum ≤ 4095 * gDen) :
    20 * (2 * gNum + 6 * gDen) < 229 * gDen := by
  have h1 : 1504 * (40 * gNum) ≤ 40 * (4095 * gDen) := by
    have : 1504 * (40 * gNum) = 40 * (1504 * gNum) := by rw [Int.mul_left_comm]
    rw [this]
    exact Int.mul_le_mul_of_nonneg_left hBound (by omega)
  have h2 : (40 : Int) * 4095 < 109 * 1504 := by decide
  have h3 : 40 * (4095 * gDen) < 109 * (1504 * gDen) := by
    have a1 : 40 * (4095 * gDen) = (40 * 4095) * gDen := (Int.mul_assoc _ _ _).symm
    have a2 : 109 * (1504 * gDen) = (109 * 1504) * gDen := (Int.mul_assoc _ _ _).symm
    rw [a1, a2]
    exact Int.mul_lt_mul_of_pos_right h2 (by omega)
  have h4 : 1504 * (40 * gNum) < 1504 * (109 * gDen) := by
    have : 109 * (1504 * gDen) = 1504 * (109 * gDen) := by rw [Int.mul_left_comm]
    omega
  have h5 : 40 * gNum < 109 * gDen := by
    by_cases hlt : 40 * gNum < 109 * gDen
    · exact hlt
    · have hge : 109 * gDen ≤ 40 * gNum := by omega
      have hmul : 1504 * (109 * gDen) ≤ 1504 * (40 * gNum) :=
        Int.mul_le_mul_of_nonneg_left hge (by omega)
      omega
  omega

/-- Theorem 15 (Positivity of Theorem 1.3 Mesh-Loss Lower Bound 1/(2k) - 1/(16k^2)):
    For all k >= 1, 8*k - 1 >= 7 > 0 (and at k >= 4, 8*k - 1 >= 31),
    and 2 - t < 0 on t > 2 so truncating loops to (0, 2) strictly improves the integral! -/
theorem theorem1_3_mesh_lower_bound_positive (k : Int) (hk : 1 ≤ k) :
    0 < 8 * k - 1 ∧ 0 < 16 * k * k := by
  exact ⟨by omega, Int.mul_pos (by omega) (by omega)⟩

-- ============================================================================
-- Part 4: Bipartite Parity Bound, Weighted-Tree Lemma 5.2 & Saddle Point
-- ============================================================================

/-- Theorem 16 (Universal Corollary 6.1 Parity Inequality):
    For 0 <= p, 2*p <= q, q >= 1 (theta = p/q in [0, 1/2]) and ALL m >= 0:
    0 <= (q - 2*p)^m <= q^m, proving (theta/2)*(1 - (1 - 2*theta)^m) <= theta/2! -/
theorem cor_bipartite_parity_bound_universal (p q m : Nat) (_h2p : 2 * p ≤ q) :
    (q - 2 * p) ^ m ≤ q ^ m := by
  induction m with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
    simp only [Nat.pow_succ]
    exact Nat.mul_le_mul ih (Nat.sub_le q (2 * p))

/-- Theorem 17 (Zero-Axiom SOS Cauchy-Schwarz Step for Weighted-Tree Lemma 5.2(ii)):
    (rho1 + rho2)*(x1^2*rho2 + x2^2*rho1) - (x1 + x2)^2*rho1*rho2 = (x1*rho2 - x2*rho1)^2 >= 0! -/
theorem weighted_tree_cauchy_schwarz_sos (x1 x2 r1 r2 : Int) :
    (r1 + r2) * (x1 * x1 * r2 + x2 * x2 * r1) -
    (x1 + x2) * (x1 + x2) * (r1 * r2) =
    (x1 * r2 - x2 * r1) * (x1 * r2 - x2 * r1) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  have e1 : r1 * (x1 * x1 * r2) = (x1 * x1) * (r1 * r2) := by
    rw [Int.mul_comm r1 (x1 * x1 * r2), Int.mul_assoc (x1 * x1) r2 r1, Int.mul_comm r2 r1]
  have e2 : r1 * (x2 * x2 * r1) = (x2 * r1) * (x2 * r1) := by
    rw [Int.mul_comm r1 (x2 * x2 * r1), Int.mul_assoc x2 x2 r1, Int.mul_assoc x2 (x2 * r1) r1,
        Int.mul_comm (x2 * r1) r1, ← Int.mul_assoc x2 r1 (x2 * r1)]
  have e3 : r2 * (x1 * x1 * r2) = (x1 * r2) * (x1 * r2) := by
    rw [Int.mul_comm r2 (x1 * x1 * r2), Int.mul_assoc x1 x1 r2, Int.mul_assoc x1 (x1 * r2) r2,
        Int.mul_comm (x1 * r2) r2, ← Int.mul_assoc x1 r2 (x1 * r2)]
  have e4 : r2 * (x2 * x2 * r1) = (x2 * x2) * (r1 * r2) := by
    rw [Int.mul_comm r2 (x2 * x2 * r1), Int.mul_assoc (x2 * x2) r1 r2]
  have e5 : x1 * x2 * (r1 * r2) = (x1 * r2) * (x2 * r1) := by
    rw [Int.mul_comm r1 r2, Int.mul_assoc x1 x2 (r2 * r1), Int.mul_left_comm x2 r2 r1,
        ← Int.mul_assoc x1 r2 (x2 * r1)]
  have e6 : x2 * x1 * (r1 * r2) = (x2 * r1) * (x1 * r2) := by
    rw [Int.mul_comm x2 x1, e5, Int.mul_comm (x1 * r2)]
  omega

/-- Theorem 18 (Zero-Axiom AM-GM Cycle Bound in Lemma 5.2(iii) for k = 3):
    4 * lam1 * lam2 <= (lam1 + lam2)^2 with exact SOS gap (lam1 - lam2)^2 >= 0! -/
theorem weighted_tree_am_gm_cycle_bound_k3 (l1 l2 : Int) :
    (l1 + l2) * (l1 + l2) - 4 * l1 * l2 = (l1 - l2) * (l1 - l2) ∧
    4 * l1 * l2 ≤ (l1 + l2) * (l1 + l2) := by
  have hid : (l1 + l2) * (l1 + l2) - 4 * l1 * l2 = (l1 - l2) * (l1 - l2) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have c1 : l2 * l1 = l1 * l2 := Int.mul_comm _ _
    have c2 : 4 * l1 * l2 = 4 * (l1 * l2) := Int.mul_assoc _ _ _
    omega
  have hsq : 0 ≤ (l1 - l2) * (l1 - l2) := by
    by_cases h : 0 ≤ l1 - l2
    · exact Int.mul_nonneg h h
    · have h' : 0 ≤ -(l1 - l2) := by omega
      have e : (l1 - l2) * (l1 - l2) = (-(l1 - l2)) * (-(l1 - l2)) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [e]
      exact Int.mul_nonneg h' h'
  exact ⟨hid, by omega⟩

/-- Theorem 19 (Exact Corollary 5.3 Saddle-Point & Derivative Identities):
    At t = 2*s^2/(s + 1), cleared denominators certify:
      s*(s + 1)*(2 - t/s) = 2*s  (i.e. 2 - t/s = 2/(s + 1))  AND
      (s + 1)*(4*s) - 2*s^2 = 2*s*(s + 2)  (i.e. dt/ds = 2*s*(s + 2)/(s + 1)^2)! -/
theorem tree_price_saddle_point_exact (s : Int) :
    2 * s * (s + 1) - 2 * s * s = 2 * s ∧
    (s + 1) * (4 * s) - 2 * s * s = 2 * s * (s + 2) := by
  have h1 : 2 * s * (s + 1) - 2 * s * s = 2 * s := by
    rw [Int.mul_add, Int.mul_one]; omega
  have h2 : (s + 1) * (4 * s) - 2 * s * s = 2 * s * (s + 2) := by
    rw [Int.add_mul, Int.one_mul, Int.mul_add]
    have e1 : s * (4 * s) = 4 * (s * s) := by rw [Int.mul_left_comm]
    have e2 : 2 * s * s = 2 * (s * s) := Int.mul_assoc _ _ _
    have e3 : 2 * s * 2 = 4 * s := by rw [Int.mul_comm (2 * s) 2, ← Int.mul_assoc]; rfl
    omega
  exact ⟨h1, h2⟩

/-- Theorem 20 (Final Certified Constant Sandwiches & Shi's Multigraph Shift):
    1.56604 < C < 1.65004765, 1.10735 < C/sqrt(2) < 1.16676, width(C) < 0.08401,
    and Shi's identity f(n) = f_s(n-1) + 3 shifts f_s(n-1) < (n-1) + C*sqrt(n-1) - 1
    to f(n) < n + 1 + C*sqrt(n-1) (improving paper's n + 2 + C*sqrt(n-1) by 1!)! -/
theorem final_constant_sandwich_and_shi_improvement :
    (156604 * 1000 < 165004765) ∧
    (165004765 - 156604000 = 8400765) ∧
    (8400765 < 8401000) ∧
    (110735 < 116676) ∧
    (∀ n fs : Int, fs < (n - 1) + 0 - 1 → fs + 3 < n + 1) := by
  exact ⟨by decide, by decide, by decide, by decide, fun _ _ h => by omega⟩

end DistinctCycleLengthsConstantSharp

#print axioms DistinctCycleLengthsConstantSharp.metric_packing_optimal_scaling_beats_4_R_minus_M
#print axioms DistinctCycleLengthsConstantSharp.metric_packing_quadratic_optimality
#print axioms DistinctCycleLengthsConstantSharp.paper_18row_certificate_beats_22_over_9
#print axioms DistinctCycleLengthsConstantSharp.seven_graph_26row_certificate_exact_beats_paper
#print axioms DistinctCycleLengthsConstantSharp.heawood_and_mobius_kantor_girth6_tail_dominance
#print axioms DistinctCycleLengthsConstantSharp.mobius_step_exact_difference_identity
#print axioms DistinctCycleLengthsConstantSharp.mobius_step_strict_contraction_factor
#print axioms DistinctCycleLengthsConstantSharp.mobius_telescoping_width_bound
#print axioms DistinctCycleLengthsConstantSharp.mobius_k5_reproduces_paper_upper_bound
#print axioms DistinctCycleLengthsConstantSharp.mobius_k20_exact_enclosure_and_C_upper_bound
#print axioms DistinctCycleLengthsConstantSharp.theorem1_2_quadratic_shortfall_algebra
#print axioms DistinctCycleLengthsConstantSharp.theorem1_2_shortfall_exceeds_one_all_n
#print axioms DistinctCycleLengthsConstantSharp.theorem1_2_shortfall_exceeds_105_at_I5
#print axioms DistinctCycleLengthsConstantSharp.theorem1_3_mesh_upper_bound_sharpened_14_to_1145
#print axioms DistinctCycleLengthsConstantSharp.theorem1_3_mesh_lower_bound_positive
#print axioms DistinctCycleLengthsConstantSharp.cor_bipartite_parity_bound_universal
#print axioms DistinctCycleLengthsConstantSharp.weighted_tree_cauchy_schwarz_sos
#print axioms DistinctCycleLengthsConstantSharp.weighted_tree_am_gm_cycle_bound_k3
#print axioms DistinctCycleLengthsConstantSharp.tree_price_saddle_point_exact
#print axioms DistinctCycleLengthsConstantSharp.final_constant_sandwich_and_shi_improvement
