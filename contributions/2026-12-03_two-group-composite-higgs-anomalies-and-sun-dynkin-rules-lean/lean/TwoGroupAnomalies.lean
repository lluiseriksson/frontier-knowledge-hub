/-
  Two-Group Composite Higgs Mixed Anomalies:
  Linearity, Vector-Like Cancellation, Anomaly-Free Charge Combination &
  Exact SU(N) Dynkin Index Tensor Sum Rules

  Original paper: Mohamed M. Anber, Yi Chen & Da Liu (arXiv:2612.01929)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace TwoGroupAnomalies

/-- A Weyl fermion multiplet under `G1 × G2 × U(1)_C`:
    charge `q`, doubled Dynkin index `ind1` under `G1`, doubled Dynkin index `ind2` under `G2`. -/
structure Multiplet where
  q    : Int
  ind1 : Int
  ind2 : Int

/-- Mixed `[G1]^2 U(1)_C` anomaly coefficient `kappa1 = ∑ q * ind1`. -/
def kappa1 : List Multiplet → Int
  | [] => 0
  | m :: ms => m.q * m.ind1 + kappa1 ms

/-- Mixed `[G2]^2 U(1)_C` anomaly coefficient `kappa2 = ∑ q * ind2`. -/
def kappa2 : List Multiplet → Int
  | [] => 0
  | m :: ms => m.q * m.ind2 + kappa2 ms

/-- Uniform charge scaling `q ↦ c * q`. -/
def scaleCharge (c : Int) : List Multiplet → List Multiplet
  | [] => []
  | m :: ms => { m with q := c * m.q } :: scaleCharge c ms

/-- **Theorem 1 (Additivity & Uniform Scaling of Mixed Anomalies):**
    Both `kappa1` and `kappa2` are strictly additive under spectrum concatenation
    and homogeneous of degree 1 under uniform `U(1)` charge rescaling. -/
theorem anomaly_additivity_and_scaling (c : Int) (L1 L2 : List Multiplet) :
    kappa1 (L1 ++ L2) = kappa1 L1 + kappa1 L2 ∧
    kappa2 (L1 ++ L2) = kappa2 L1 + kappa2 L2 ∧
    kappa1 (scaleCharge c L1) = c * kappa1 L1 ∧
    kappa2 (scaleCharge c L1) = c * kappa2 L1 := by
  induction L1 with
  | nil =>
    simp [kappa1, kappa2, scaleCharge]
  | cons m ms ih =>
    rcases ih with ⟨h1, h2, h3, h4⟩
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp only [List.cons_append, kappa1, h1]; omega
    · simp only [List.cons_append, kappa2, h2]; omega
    · simp only [scaleCharge, kappa1, h3]
      rw [Int.mul_add, Int.mul_assoc]
    · simp only [scaleCharge, kappa2, h4]
      rw [Int.mul_add, Int.mul_assoc]

/-- **Theorem 2 (Exact Vector-Like Pair Cancellation):**
    Inserting a conjugate vector-like pair `(q, ind1, ind2)` and `(-q, ind1, ind2)`
    leaves both mixed anomaly coefficients `(kappa1, kappa2)` strictly unchanged. -/
theorem vectorlike_pair_cancellation (m : Multiplet) (L : List Multiplet) :
    let mConj : Multiplet := { q := -m.q, ind1 := m.ind1, ind2 := m.ind2 }
    kappa1 (m :: mConj :: L) = kappa1 L ∧
    kappa2 (m :: mConj :: L) = kappa2 L := by
  simp only [kappa1, kappa2, Int.neg_mul]
  constructor <;> omega

/-- A two-charge spectrum entry `(q1, q2, ind1, ind2)` sharing the same representation `(ind1, ind2)`. -/
structure TwoChargeEntry where
  q1   : Int
  q2   : Int
  ind1 : Int
  ind2 : Int

def toSpec1 : List TwoChargeEntry → List Multiplet
  | [] => []
  | e :: es => { q := e.q1, ind1 := e.ind1, ind2 := e.ind2 } :: toSpec1 es

def toSpec2 : List TwoChargeEntry → List Multiplet
  | [] => []
  | e :: es => { q := e.q2, ind1 := e.ind1, ind2 := e.ind2 } :: toSpec2 es

def combineCharges (a b : Int) : List TwoChargeEntry → List Multiplet
  | [] => []
  | e :: es => { q := a * e.q1 + b * e.q2, ind1 := e.ind1, ind2 := e.ind2 } :: combineCharges a b es

private theorem combine_kappa (a b : Int) (S : List TwoChargeEntry) :
    kappa1 (combineCharges a b S) = a * kappa1 (toSpec1 S) + b * kappa1 (toSpec2 S) ∧
    kappa2 (combineCharges a b S) = a * kappa2 (toSpec1 S) + b * kappa2 (toSpec2 S) := by
  induction S with
  | nil =>
    simp [combineCharges, toSpec1, toSpec2, kappa1, kappa2]
  | cons e es ih =>
    rcases ih with ⟨h1, h2⟩
    simp only [combineCharges, toSpec1, toSpec2, kappa1, kappa2, h1, h2]
    constructor
    · rw [Int.add_mul, Int.mul_assoc, Int.mul_assoc, Int.mul_add, Int.mul_add]
      omega
    · rw [Int.add_mul, Int.mul_assoc, Int.mul_assoc, Int.mul_add, Int.mul_add]
      omega

/-- **Theorem 3 (Exact `G1`-Anomaly-Free Combination & `2×2` Determinant Formula):**
    For any two `U(1)` charges `Q1, Q2` with mixed anomalies `(k11, k12)` and `(k21, k22)`,
    the canonical linear combination `Q_free = k21 * Q1 - k11 * Q2` satisfies
    `kappa1(Q_free) = 0` unconditionally, and `kappa2(Q_free) = k21 * k12 - k11 * k22`. -/
theorem anomaly_free_combination (S : List TwoChargeEntry) :
    let k11 := kappa1 (toSpec1 S)
    let k12 := kappa2 (toSpec1 S)
    let k21 := kappa1 (toSpec2 S)
    let k22 := kappa2 (toSpec2 S)
    let freeSpec := combineCharges k21 (-k11) S
    kappa1 freeSpec = 0 ∧
    kappa2 freeSpec = k21 * k12 - k11 * k22 := by
  dsimp only
  have hc := combine_kappa (kappa1 (toSpec2 S)) (-(kappa1 (toSpec1 S))) S
  constructor
  · rw [hc.1, Int.neg_mul, Int.mul_comm (kappa1 (toSpec1 S)) (kappa1 (toSpec2 S))]
    omega
  · rw [hc.2, Int.neg_mul]
    omega

/-- Doubled `SU(N)` Dynkin indices `2 T(R) ∈ ℤ` for standard representations. -/
def twoTFund (_N : Int) : Int := 1
def twoTAdj  (N : Int)  : Int := 2 * N
def twoTSym2 (N : Int)  : Int := N + 2
def twoTAlt2 (N : Int)  : Int := N - 2

/-- **Theorem 4 (Exact `SU(N)` Dynkin Index Tensor Sum Rules):**
    For all `N : Int`:
    (1) `2 T(Sym^2) + 2 T(Antisym^2) = 2 T(Adj) = 2 * N * (2 T(Fund))` (from `F ⊗ F = Sym^2 ⊕ Antisym^2`).
    (2) `2 T(Sym^2) - 2 T(Antisym^2) = 4` (universal `N`-independent gap). -/
theorem sun_dynkin_tensor_sum_rules (N : Int) :
    twoTSym2 N + twoTAlt2 N = twoTAdj N ∧
    twoTAdj N = 2 * N * twoTFund N ∧
    twoTSym2 N - twoTAlt2 N = 4 := by
  unfold twoTSym2 twoTAlt2 twoTAdj twoTFund
  refine ⟨by omega, ?_, by omega⟩
  rw [Int.mul_one]

#print axioms anomaly_additivity_and_scaling
#print axioms vectorlike_pair_cancellation
#print axioms anomaly_free_combination
#print axioms sun_dynkin_tensor_sum_rules

end TwoGroupAnomalies
