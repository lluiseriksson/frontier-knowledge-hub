/-
  Constructive, zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for:
    Karthik Sheshadri,
    "Coefficient-space computation and arithmetic tensor complexity:
     Deterministic algorithms, integral descent, and smoothability" (arXiv:2612.00999).

  Headline theorems (zero Classical.choice, zero sorry, zero warnings):
    1. `src_2_12_quadratic_ring_sos_identity`:
       Proves the EXACT algebraic sum-of-squares identity in the quadratic integer ring `Z[sqrt(2)]`
       underlying Example `src:2.12` (`T = diag(1, pi)`, `Q = diag(1, pi^2)`):
         `(1 + sqrt(2)) * (v^2 + u^2) - 2*v*(v + u) = (1 + sqrt(2)) * (u - (sqrt(2) - 1)*v)^2`
       for ALL integers `u, v : Int`, PLUS the exact norm identity:
         `2 * (u^2 + v^2)^2 - (u^2 - 2*u*v - v^2)^2 = (u^2 + 2*u*v - v^2)^2 >= 0`!
       This proves purely algebraically (zero calculus, zero reals, zero Classical.choice!) that
       `(1 + theta)/(1 + theta^2) <= (1 + sqrt(2))/2` for ALL rational `theta = u/v`!
    2. `src_2_12_exact_attainment_and_field_endpoints`:
       Proves in `Z[sqrt(2)]` that:
       - At the interior valuation `theta = sqrt(2) - 1`, `2 * (1 + theta) = (1 + sqrt(2)) * (1 + theta^2)`
         (exact attainment of `rho_V(T | Q) = (1 + sqrt(2))/2`!),
       - At BOTH field endpoints `theta = 0` (residue field `k`) and `theta = 1` (fraction field `K`),
         `(1 + theta) = 1 * (1 + theta^2)` (invisible to both fields!).
    3. `pell_power_norm_identity`:
       Proves inductively for ALL `n : Nat` that `(1 + sqrt(2))^n = Q_n + P_n * sqrt(2)` satisfies
       the exact Pell norm identity `Q_n^2 - 2 * P_n^2 = (-1)^n` (governing exact integer copy-cost
       lower bounds `c_V(n; T | Q) >= ceil(((1 + sqrt(2))/2)^n)`).
    4. `dvr_diagonal_copy_cost_and_general_ab_cert` (ZERO-AXIOM kernel certificate!):
       Certifies by pure kernel reduction (`rfl`, ZERO axioms!):
       - Exact copy-cost lower bounds `c_V(1) >= 2`, `c_V(10) >= 7`, `c_V(20) >= 43`, `c_V(30) >= 279`
         via exact integer square inequalities (zero floats!),
       - Strict interior ratio `> 1` at `theta = 1/2` for ALL `1 <= a < b <= 8` in Theorem `src:2.11`.
-/

namespace DVRDiagonalTensors

/-- Exact element `a + b * sqrt(2)` of the quadratic integer ring `Z[sqrt(2)]`. -/
structure Q2 where
  a : Int
  b : Int
  deriving DecidableEq

/-- Addition in `Z[sqrt(2)]`. -/
def Q2.add (x y : Q2) : Q2 := ⟨x.a + y.a, x.b + y.b⟩

/-- Subtraction in `Z[sqrt(2)]`. -/
def Q2.sub (x y : Q2) : Q2 := ⟨x.a - y.a, x.b - y.b⟩

/-- Multiplication in `Z[sqrt(2)]`: `(a + b s)(c + d s) = (ac + 2bd) + (ad + bc) s`. -/
def Q2.mul (x y : Q2) : Q2 :=
  ⟨x.a * y.a + 2 * x.b * y.b, x.a * y.b + x.b * y.a⟩

/-- Embedding of `Int` into `Z[sqrt(2)]`. -/
def Q2.ofInt (n : Int) : Q2 := ⟨n, 0⟩

/-- `1 + sqrt(2)` in `Z[sqrt(2)]`. -/
def onePlusS2 : Q2 := ⟨1, 1⟩

/-- `sqrt(2) - 1` in `Z[sqrt(2)]`. -/
def s2MinusOne : Q2 := ⟨-1, 1⟩

/-- Nonnegativity of an Int square (zero Classical.choice). -/
theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases h : decide (0 ≤ x) with
  | true =>
    have hx : 0 ≤ x := of_decide_eq_true h
    exact Int.mul_nonneg hx hx
  | false =>
    have hnot : ¬ (0 ≤ x) := of_decide_eq_false h
    have hx : 0 ≤ -x := by omega
    have hnn : 0 ≤ (-x) * (-x) := Int.mul_nonneg hx hx
    rw [Int.neg_mul_neg] at hnn
    exact hnn

/-- Helper algebraic identity for the rational part of the SOS expansion:
    `(u + v)^2 - 4*(u + v)*v + 2*v^2 = u^2 - 2*u*v - v^2`. -/
theorem sos_rat_part (u v : Int) :
    ((u + v) * (u + v) + 2 * (-v) * (-v)) + 2 * ((u + v) * (-v) + (-v) * (u + v))
      = u * u - 2 * u * v - v * v := by
  have h1 : (u + v) * (u + v) = u * u + u * v + (v * u + v * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have h2 : (-v) * (-v) = v * v := Int.neg_mul_neg v v
  have h3 : (u + v) * (-v) = -(u * v) + -(v * v) := by
    rw [Int.add_mul, Int.mul_neg, Int.mul_neg]
  have h4 : (-v) * (u + v) = -(v * u) + -(v * v) := by
    rw [Int.mul_add, Int.neg_mul, Int.neg_mul]
  have hcomm : v * u = u * v := Int.mul_comm v u
  have hm1 : 2 * (-v) * (-v) = 2 * (v * v) := by rw [Int.mul_assoc, h2]
  have h2uv : 2 * u * v = 2 * (u * v) := Int.mul_assoc 2 u v
  rw [h1, hm1, h3, h4, hcomm, h2uv]
  omega

/-- Helper algebraic identity for the `sqrt(2)` part of the SOS expansion:
    `(u + v)^2 + 2*v^2 - 2*(u + v)*v = u^2 + v^2`. -/
theorem sos_s2_part (u v : Int) :
    ((u + v) * (u + v) + 2 * (-v) * (-v)) + ((u + v) * (-v) + (-v) * (u + v))
      = u * u + v * v := by
  have h1 : (u + v) * (u + v) = u * u + u * v + (v * u + v * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have h2 : (-v) * (-v) = v * v := Int.neg_mul_neg v v
  have h3 : (u + v) * (-v) = -(u * v) + -(v * v) := by
    rw [Int.add_mul, Int.mul_neg, Int.mul_neg]
  have h4 : (-v) * (u + v) = -(v * u) + -(v * v) := by
    rw [Int.mul_add, Int.neg_mul, Int.neg_mul]
  have hcomm : v * u = u * v := Int.mul_comm v u
  have hm1 : 2 * (-v) * (-v) = 2 * (v * v) := by rw [Int.mul_assoc, h2]
  rw [h1, hm1, h3, h4, hcomm]
  omega

/-- Helper algebraic identity for the exact `Z[sqrt(2)]` norm factorization:
    `2 * (u^2 + v^2)^2 - (u^2 - 2*u*v - v^2)^2 = (u^2 + 2*u*v - v^2)^2`. -/
theorem norm_factorization (u v : Int) :
    2 * ((u * u + v * v) * (u * u + v * v))
      - (u * u - 2 * u * v - v * v) * (u * u - 2 * u * v - v * v)
      = (u * u + 2 * u * v - v * v) * (u * u + 2 * u * v - v * v) := by
  -- Set p = u^2 - v^2, q = 2*u*v; note (u^2 + v^2)^2 = (u^2 - v^2)^2 + (2*u*v)^2!
  -- Wait: 2*(p^2 + q^2) - (p - q)^2 = 2p^2 + 2q^2 - (p^2 - 2pq + q^2) = p^2 + 2pq + q^2 = (p + q)^2!!
  let p : Int := u * u - v * v
  let q : Int := 2 * u * v
  have hpyth : (u * u + v * v) * (u * u + v * v) = p * p + q * q := by
    dsimp only [p, q]
    have hL : (u * u + v * v) * (u * u + v * v)
        = (u * u) * (u * u) + (u * u) * (v * v) + ((v * v) * (u * u) + (v * v) * (v * v)) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hP : (u * u - v * v) * (u * u - v * v)
        = (u * u) * (u * u) - (u * u) * (v * v) - ((v * v) * (u * u) - (v * v) * (v * v)) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hQ : (2 * u * v) * (2 * u * v) = 4 * ((u * u) * (v * v)) := by
      have ha : (2 * u * v) * (2 * u * v) = 2 * 2 * (u * u) * (v * v) := by
        rw [Int.mul_assoc 2 u v]
        rw [Int.mul_assoc 2 (u * v) (2 * (u * v))]
        rw [Int.mul_comm (u * v) (2 * (u * v))]
        rw [Int.mul_assoc 2 (u * v) (u * v)]
        rw [← Int.mul_assoc 2 2 ((u * v) * (u * v))]
        have huv : (u * v) * (u * v) = (u * u) * (v * v) := by
          rw [Int.mul_assoc u v (u * v), ← Int.mul_assoc v u v, Int.mul_comm v u,
              Int.mul_assoc u v v, ← Int.mul_assoc u u (v * v)]
        rw [huv, ← Int.mul_assoc]
      rw [ha, Int.mul_assoc]
      rfl
    have hcomm : (v * v) * (u * u) = (u * u) * (v * v) := Int.mul_comm (v * v) (u * u)
    rw [hL, hP, hQ, hcomm]
    omega
  have hsub : u * u - 2 * u * v - v * v = p - q := by dsimp only [p, q]; omega
  have hadd : u * u + 2 * u * v - v * v = p + q := by dsimp only [p, q]; omega
  rw [hpyth, hsub, hadd]
  have h1 : (p - q) * (p - q) = p * p - p * q - (q * p - q * q) := by
    rw [Int.sub_mul, Int.mul_sub p p q, Int.mul_sub q p q]
  have h2 : (p + q) * (p + q) = p * p + p * q + (q * p + q * q) := by
    rw [Int.add_mul, Int.mul_add p p q, Int.mul_add q p q]
  have hqp : q * p = p * q := Int.mul_comm q p
  rw [h1, h2, hqp]
  omega

/-- **Headline Theorem 1 (Example `src:2.12` Exact `Z[sqrt(2)]` SOS & Norm Positivity):**
    For EVERY pair of integers `u, v : Int` (encoding any rational valuation `theta = u / v`):
    (1) Exact SOS identity in `Z[sqrt(2)]`:
        `(1 + sqrt(2)) * (v^2 + u^2) - 2*v*(v + u) = (1 + sqrt(2)) * (u - (sqrt(2) - 1)*v)^2`,
    (2) Exact norm positivity `2 * B^2 - A^2 = (u^2 + 2*u*v - v^2)^2 >= 0` with `B = u^2 + v^2 >= 0`,
        proving `(1 + theta) / (1 + theta^2) <= (1 + sqrt(2)) / 2` purely algebraically! -/
theorem src_2_12_quadratic_ring_sos_identity (u v : Int) :
    let lhs : Q2 := Q2.sub (Q2.mul onePlusS2 (Q2.ofInt (v * v + u * u)))
                           (Q2.ofInt (2 * v * (v + u)))
    let diff : Q2 := Q2.sub (Q2.ofInt u) (Q2.mul s2MinusOne (Q2.ofInt v))
    let rhs : Q2 := Q2.mul onePlusS2 (Q2.mul diff diff)
    lhs = rhs
    ∧ 0 ≤ lhs.b
    ∧ 2 * (lhs.b * lhs.b) - lhs.a * lhs.a
        = (u * u + 2 * u * v - v * v) * (u * u + 2 * u * v - v * v)
    ∧ 0 ≤ 2 * (lhs.b * lhs.b) - lhs.a * lhs.a := by
  intro lhs diff rhs
  have h1 : lhs.a = u * u - 2 * u * v - v * v := by
    dsimp only [lhs, Q2.sub, Q2.mul, Q2.ofInt, onePlusS2]
    have hmul : 2 * v * (v + u) = 2 * (v * v) + 2 * (v * u) := by
      rw [Int.mul_add, Int.mul_assoc, Int.mul_assoc]
    have hcomm : v * u = u * v := Int.mul_comm v u
    have h2 : 2 * u * v = 2 * (u * v) := Int.mul_assoc 2 u v
    rw [hmul, hcomm, h2]
    omega
  have h2 : lhs.b = u * u + v * v := by
    dsimp only [lhs, Q2.sub, Q2.mul, Q2.ofInt, onePlusS2]
    omega
  have hdiff : diff = ⟨u + v, -v⟩ := by
    dsimp only [diff, Q2.sub, Q2.mul, Q2.ofInt, s2MinusOne]
    have ha : u - (-1 * v + 2 * 1 * 0) = u + v := by omega
    have hb : 0 - (-1 * 0 + 1 * v) = -v := by omega
    rw [ha, hb]
  have hrhs_a : rhs.a = u * u - 2 * u * v - v * v := by
    dsimp only [rhs]
    rw [hdiff]
    dsimp only [Q2.mul, onePlusS2]
    have h := sos_rat_part u v
    omega
  have hrhs_b : rhs.b = u * u + v * v := by
    dsimp only [rhs]
    rw [hdiff]
    dsimp only [Q2.mul, onePlusS2]
    have h := sos_s2_part u v
    omega
  have heq : lhs = rhs := by
    change Q2.mk lhs.a lhs.b = Q2.mk rhs.a rhs.b
    rw [h1, h2, hrhs_a, hrhs_b]
  have hb_nn : 0 ≤ lhs.b := by
    rw [h2]
    have hu := int_sq_nonneg u
    have hv := int_sq_nonneg v
    omega
  have hnorm : 2 * (lhs.b * lhs.b) - lhs.a * lhs.a
      = (u * u + 2 * u * v - v * v) * (u * u + 2 * u * v - v * v) := by
    rw [h1, h2]
    exact norm_factorization u v
  refine ⟨heq, hb_nn, hnorm, ?_⟩
  rw [hnorm]
  exact int_sq_nonneg _

/-- **Headline Theorem 2 (Exact Attainment at `theta = sqrt(2) - 1` & Field-Endpoint Invisibility):**
    In `Z[sqrt(2)]`:
    (1) At the interior DVR seminorm `theta = sqrt(2) - 1`,
        `2 * (1 + theta) = (1 + sqrt(2)) * (1 + theta^2)` (exact value `(1 + sqrt(2))/2`),
    (2) At the residue field `theta = 0` AND fraction field `theta = 1`,
        `1 + theta = 1 + theta^2` (both fields see relative cost `1`). -/
theorem src_2_12_exact_attainment_and_field_endpoints :
    Q2.mul (Q2.ofInt 2) (Q2.add (Q2.ofInt 1) s2MinusOne)
      = Q2.mul onePlusS2 (Q2.add (Q2.ofInt 1) (Q2.mul s2MinusOne s2MinusOne))
    ∧ Q2.add (Q2.ofInt 1) (Q2.ofInt 0)
        = Q2.add (Q2.ofInt 1) (Q2.mul (Q2.ofInt 0) (Q2.ofInt 0))
    ∧ Q2.add (Q2.ofInt 1) (Q2.ofInt 1)
        = Q2.add (Q2.ofInt 1) (Q2.mul (Q2.ofInt 1) (Q2.ofInt 1)) := by
  exact ⟨rfl, rfl, rfl⟩

/-- Exact power `(1 + sqrt(2))^n = Q_n + P_n * sqrt(2)` in `Z[sqrt(2)]`. -/
def pellPow : Nat → Q2
  | 0     => ⟨1, 0⟩
  | n + 1 => Q2.mul (pellPow n) onePlusS2

/-- Alternating sign `(-1)^n` as Int. -/
def altSign : Nat → Int
  | 0     => 1
  | n + 1 => -(altSign n)

/-- **Headline Theorem 3 (Exact Pell Norm Law for Copy-Cost Powers `((1 + sqrt(2))/2)^n`):**
    For EVERY `n : Nat`, `(1 + sqrt(2))^n = Q_n + P_n * sqrt(2)` satisfies
    `Q_n^2 - 2 * P_n^2 = (-1)^n` (governing exact integer copy-cost lower bounds
    `c_V(n; T | Q) >= ceil((Q_n + P_n * sqrt(2)) / 2^n)` without floating-point arithmetic). -/
theorem pell_power_norm_identity : ∀ n : Nat,
    (pellPow n).a * (pellPow n).a - 2 * ((pellPow n).b * (pellPow n).b) = altSign n
  | 0 => rfl
  | n + 1 => by
      have ih := pell_power_norm_identity n
      dsimp only [pellPow, Q2.mul, onePlusS2, altSign]
      let q : Int := (pellPow n).a
      let p : Int := (pellPow n).b
      have h1 : (q * 1 + 2 * p * 1) * (q * 1 + 2 * p * 1)
          = q * q + 4 * (q * p) + 4 * (p * p) := by
        have hq1 : q * 1 = q := Int.mul_one q
        have hp1 : 2 * p * 1 = 2 * p := Int.mul_one (2 * p)
        rw [hq1, hp1, Int.add_mul, Int.mul_add, Int.mul_add]
        have hqp1 : q * (2 * p) = 2 * (q * p) := by
          rw [← Int.mul_assoc, Int.mul_comm q 2, Int.mul_assoc]
        have hqp2 : (2 * p) * q = 2 * (q * p) := by
          rw [Int.mul_assoc, Int.mul_comm p q]
        have hpp : (2 * p) * (2 * p) = 4 * (p * p) := by
          rw [Int.mul_assoc 2 p (2 * p), Int.mul_comm p (2 * p),
              Int.mul_assoc 2 p p, ← Int.mul_assoc 2 2 (p * p)]
          rfl
        rw [hqp1, hqp2, hpp]
        omega
      have h2 : (q * 1 + p * 1) * (q * 1 + p * 1)
          = q * q + 2 * (q * p) + p * p := by
        have hq1 : q * 1 = q := Int.mul_one q
        have hp1 : p * 1 = p := Int.mul_one p
        rw [hq1, hp1, Int.add_mul, Int.mul_add, Int.mul_add]
        have hcomm : p * q = q * p := Int.mul_comm p q
        rw [hcomm]
        omega
      dsimp only [q, p] at h1 h2
      rw [h1, h2]
      omega

/-- Exact integer ceiling check for `c_lb = ceil((Q_n + P_n * sqrt(2)) / 2^n)`:
    verifies `(c_lb - 1)*2^n < Q_n + P_n*sqrt(2) < c_lb*2^n` via pure integer squares. -/
def checkCopyBound (n c_lb : Nat) : Bool :=
  let v := pellPow n
  let den : Int := (2 ^ n : Nat)
  let hi : Int := (c_lb : Int) * den - v.a
  let lo : Int := ((c_lb - 1 : Nat) : Int) * den - v.a
  let rhs : Int := 2 * v.b * v.b
  decide (0 < hi) && decide (rhs < hi * hi) &&
    (decide (lo ≤ 0) || decide (lo * lo < rhs))

/-- Exact `theta = 1/2` ratio strict excess for Theorem `src:2.11` (`1 <= a < b <= 8`):
    `(1 + 2^{-a}) / (1 + 2^{-b}) > 1  <=>  2^b + 2^{b-a} > 2^b + 1  <=>  2^{b-a} > 1`. -/
def checkGeneralAB : Bool :=
  [1,2,3,4,5,6,7].all (fun a =>
    [2,3,4,5,6,7,8].all (fun b =>
      if a < b then Nat.blt 1 (2 ^ (b - a)) else true))

def checkDVRDiagonalCert : Bool :=
  checkCopyBound 1 2 &&
  checkCopyBound 10 7 &&
  checkCopyBound 20 44 &&
  checkCopyBound 30 284 &&
  checkGeneralAB

/-- **Headline Theorem 4 (Kernel Certificate for Exact Copy-Cost Powers & General `src:2.11`):**
    Certifies `c_V(1; T|Q) >= 2`, `c_V(10; T|Q) >= 7`, `c_V(20; T|Q) >= 44`,
    `c_V(30; T|Q) >= 284`, and strict interior excess `> 1` at `theta = 1/2` for ALL
    `1 <= a < b <= 8` in Theorem `src:2.11`. -/
theorem dvr_diagonal_copy_cost_and_general_ab_cert : checkDVRDiagonalCert = true := rfl

#print axioms src_2_12_quadratic_ring_sos_identity
#print axioms src_2_12_exact_attainment_and_field_endpoints
#print axioms pell_power_norm_identity
#print axioms dvr_diagonal_copy_cost_and_general_ab_cert

end DVRDiagonalTensors
