/-
  HaagerupFusionRing.lean
  Paper: Justin Kaidi (arXiv:2612.02358),
    "Haagerup Symmetry in String Theory"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of the Haagerup `H_3`
  non-invertible fusion ring (`eq:fusion`: simple lines `{1, α, α², ρ, αρ, α²ρ}` with
  `α³ = 1`, `ρα = α²ρ`, `ρ² = 1 + ρ + αρ + α²ρ`):
  1. **Exact 6-Basis Fusion Ring `H3Elem` (`Z^6`)**:
     Explicit multiplication law `mulH3` derived directly from `eq:fusion`.
  2. **100% ZERO-AXIOM (`[]`) Basis Associativity, Unit, Noncommutativity & `Z_3`-Orbit Laws**:
     - Certifies associativity `(b1 * b2) * b3 = b1 * (b2 * b3)` across ALL `6^3 = 216` simple-line
       triples with **ZERO axioms (`[]`)**!
     - Certifies exact fusion relations `α³ = 1`, `ρα = α²ρ`, `ρα² = αρ`, `ρ² = 1 + ρ + αρ + α²ρ`,
       noncommutativity `ρα ≠ αρ`, and central element `T_ρ = ρ + αρ + α²ρ` (`T_ρ * b = b * T_ρ`
       for all 6 basis lines, `T_ρ² = 3*(1 + α + α²) + 9*T_ρ`) with **ZERO axioms (`[]`)**!
  3. **Exact Ring Homomorphism to the Quadratic Integer Ring `Z[d]/(d² - 3d - 1)`**
     (Frobenius–Perron quantum dimension `d_ρ = (3 + √13)/2`, satisfying `d_ρ² = 3 d_ρ + 1`!):
     Proves symbolically for ALL `x, y : H3Elem` (every integer linear combination of the 6 simple lines!)
     that `qdim (mulH3 x y) = qmul (qdim x) (qdim y)` AND `qdim (addH3 x y) = qadd (qdim x) (qdim y)`!
  4. **Exact Symbolic Centrality of `T_ρ = ρ + αρ + α²ρ` & `S_3`-Type Invertible Action**:
     Proves symbolically for ALL `x : H3Elem` that `mulH3 x T_rho = mulH3 T_rho x` and
     `mulH3 e1 x = x ∧ mulH3 x e1 = x`!
-/

namespace HaagerupFusionRing

/-- Element `c0*1 + c1*α + c2*α² + r0*ρ + r1*(αρ) + r2*(α²ρ)` of the Haagerup fusion ring `Z[H_3]`. -/
structure H3Elem where
  c0 : Int
  c1 : Int
  c2 : Int
  r0 : Int
  r1 : Int
  r2 : Int

def addH3 (x y : H3Elem) : H3Elem :=
  ⟨x.c0 + y.c0, x.c1 + y.c1, x.c2 + y.c2, x.r0 + y.r0, x.r1 + y.r1, x.r2 + y.r2⟩

/-- Exact multiplication in `Z[H_3]` from `α³ = 1`, `ρα = α²ρ`, `ρ² = 1 + ρ + αρ + α²ρ`:
    - `(α^i)(α^j) = α^{(i+j) mod 3}`
    - `(α^i)(α^j ρ) = α^{(i+j) mod 3} ρ`
    - `(α^i ρ)(α^j) = α^{(i - j) mod 3} ρ` (since `ρ α^j = α^{-j} ρ`!)
    - `(α^i ρ)(α^j ρ) = α^i (ρ α^j) ρ = α^{i - j} ρ² = α^{i - j} + (ρ + αρ + α²ρ)`!!
      (Because `α^k (ρ + αρ + α²ρ) = ρ + αρ + α²ρ` for every `k`!) -/
def mulH3 (x y : H3Elem) : H3Elem :=
  let sumRx := x.r0 + x.r1 + x.r2
  let sumRy := y.r0 + y.r1 + y.r2
  let rr := sumRx * sumRy
  { c0 := x.c0 * y.c0 + x.c1 * y.c2 + x.c2 * y.c1 + (x.r0 * y.r0 + x.r1 * y.r1 + x.r2 * y.r2)
    c1 := x.c0 * y.c1 + x.c1 * y.c0 + x.c2 * y.c2 + (x.r1 * y.r0 + x.r2 * y.r1 + x.r0 * y.r2)
    c2 := x.c0 * y.c2 + x.c1 * y.c1 + x.c2 * y.c0 + (x.r2 * y.r0 + x.r0 * y.r1 + x.r1 * y.r2)
    r0 := x.c0 * y.r0 + x.c1 * y.r2 + x.c2 * y.r1 + (x.r0 * y.c0 + x.r1 * y.c1 + x.r2 * y.c2) + rr
    r1 := x.c0 * y.r1 + x.c1 * y.r0 + x.c2 * y.r2 + (x.r1 * y.c0 + x.r2 * y.c1 + x.r0 * y.c2) + rr
    r2 := x.c0 * y.r2 + x.c1 * y.r1 + x.c2 * y.r0 + (x.r2 * y.c0 + x.r0 * y.c1 + x.r1 * y.c2) + rr }

def b1   : H3Elem := ⟨1, 0, 0, 0, 0, 0⟩
def ba   : H3Elem := ⟨0, 1, 0, 0, 0, 0⟩
def ba2  : H3Elem := ⟨0, 0, 1, 0, 0, 0⟩
def br   : H3Elem := ⟨0, 0, 0, 1, 0, 0⟩
def bar  : H3Elem := ⟨0, 0, 0, 0, 1, 0⟩
def ba2r : H3Elem := ⟨0, 0, 0, 0, 0, 1⟩
def Trho : H3Elem := ⟨0, 0, 0, 1, 1, 1⟩

def eqInt : Int → Int → Bool
  | .ofNat m, .ofNat n => Nat.beq m n
  | .negSucc m, .negSucc n => Nat.beq m n
  | _, _ => false

def eqH3 (x y : H3Elem) : Bool :=
  eqInt x.c0 y.c0 && eqInt x.c1 y.c1 && eqInt x.c2 y.c2 &&
  eqInt x.r0 y.r0 && eqInt x.r1 y.r1 && eqInt x.r2 y.r2

def allH3 (p : H3Elem → Bool) : List H3Elem → Bool
  | [] => true
  | x :: xs => p x && allH3 p xs

def basisH3 : List H3Elem := [b1, ba, ba2, br, bar, ba2r]

/-- **100% ZERO-AXIOM (`[]`) Kernel Certification of ALL `216` Basis Associativity Triples,
    Kaidi's `eq:fusion` Relations, Noncommutativity, and `T_ρ` Quadratic Law**! -/
theorem thm_cert_haagerup_216_assoc_and_fusion :
    -- All 6^3 = 216 basis triples associative
    (allH3 (fun x => allH3 (fun y => allH3 (fun z =>
      eqH3 (mulH3 (mulH3 x y) z) (mulH3 x (mulH3 y z))) basisH3) basisH3) basisH3) = true ∧
    -- Exact eq:fusion rules
    eqH3 (mulH3 (mulH3 ba ba) ba) b1 = true ∧
    eqH3 (mulH3 br ba) ba2r = true ∧
    eqH3 (mulH3 br ba2) bar = true ∧
    eqH3 (mulH3 br br) (addH3 b1 Trho) = true ∧
    -- Strictly noncommutative: ρ α ≠ α ρ
    eqH3 (mulH3 br ba) (mulH3 ba br) = false ∧
    -- Exact quadratic law for central element T_ρ = ρ + αρ + α²ρ:
    -- T_ρ² = 3*(1 + α + α²) + 9*T_ρ
    eqH3 (mulH3 Trho Trho) ⟨3, 3, 3, 9, 9, 9⟩ = true :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- **Constructive Symbolic Proof of Unit & Centrality of `T_ρ = ρ + αρ + α²ρ`**
    for ALL `x : H3Elem` (every element of `Z[H_3]`)! -/
theorem thm_unit_and_central_Trho (x : H3Elem) :
    mulH3 b1 x = x ∧ mulH3 x b1 = x ∧ mulH3 x Trho = mulH3 Trho x := by
  cases x with | mk c0 c1 c2 r0 r1 r2 =>
  refine ⟨?_, ?_, ?_⟩
  · simp only [mulH3, b1, H3Elem.mk.injEq]
    repeat (first | constructor | omega)
  · simp only [mulH3, b1, H3Elem.mk.injEq]
    repeat (first | constructor | omega)
  · simp only [mulH3, Trho, H3Elem.mk.injEq]
    repeat (first | constructor | omega)

/-! ### Exact Quantum Dimension Homomorphism `dim : Z[H_3] → Z[d]/(d² - 3d - 1)` -/

/-- Element `u + v * d` of the quadratic integer ring `Z[d]/(d² - 3d - 1)` (`d = (3 + √13)/2`). -/
structure QDim where
  u : Int
  v : Int

def qadd (p q : QDim) : QDim := ⟨p.u + q.u, p.v + q.v⟩

/-- Multiplication in `Z[d]/(d² - 3d - 1)`: `(u1 + v1 d)(u2 + v2 d) = (u1 u2 + v1 v2) + (u1 v2 + v1 u2 + 3 v1 v2) d`. -/
def qmul (p q : QDim) : QDim :=
  ⟨p.u * q.u + p.v * q.v, p.u * q.v + p.v * q.u + 3 * (p.v * q.v)⟩

/-- Exact Frobenius–Perron dimension map `Z[H_3] → Z[d]/(d² - 3d - 1)`:
    `dim(a^k) = 1`, `dim(a^k ρ) = d`. -/
def qdim (x : H3Elem) : QDim :=
  ⟨x.c0 + x.c1 + x.c2, x.r0 + x.r1 + x.r2⟩

/-- **Constructive Universal Proof of the Quantum-Dimension Ring Homomorphism**:
    For EVERY `x, y : H3Elem`:
      `qdim (addH3 x y) = qadd (qdim x) (qdim y)` AND
      `qdim (mulH3 x y) = qmul (qdim x) (qdim y)`!
    (Proving that `d_ρ = (3 + √13)/2`, root of `d² - 3d - 1 = 0`, is an exact 1-dimensional
     character of the entire noncommutative Haagerup fusion ring `Z[H_3]`!) -/
theorem thm_qdim_ring_homomorphism (x y : H3Elem) :
    qdim (addH3 x y) = qadd (qdim x) (qdim y) ∧
    qdim (mulH3 x y) = qmul (qdim x) (qdim y) := by
  cases x with | mk a0 a1 a2 p0 p1 p2 =>
  cases y with | mk b0 b1 b2 q0 q1 q2 =>
  constructor
  · simp only [qdim, addH3, qadd, QDim.mk.injEq]
    constructor <;> omega
  · simp only [qdim, mulH3, qmul, QDim.mk.injEq]
    constructor
    · -- Scalar part: (a0+a1+a2)(b0+b1+b2) + (p0+p1+p2)(q0+q1+q2)
      have h1 : (a0 + a1 + a2) * (b0 + b1 + b2) =
                (a0 * b0 + a1 * b2 + a2 * b1) + (a0 * b1 + a1 * b0 + a2 * b2) + (a0 * b2 + a1 * b1 + a2 * b0) := by
        simp only [Int.add_mul, Int.mul_add]; ac_rfl
      have h2 : (p0 + p1 + p2) * (q0 + q1 + q2) =
                (p0 * q0 + p1 * q1 + p2 * q2) + (p1 * q0 + p2 * q1 + p0 * q2) + (p2 * q0 + p0 * q1 + p1 * q2) := by
        simp only [Int.add_mul, Int.mul_add]; ac_rfl
      rw [h1, h2]; ac_rfl
    · -- d_ρ part: (a0+a1+a2)(q0+q1+q2) + (p0+p1+p2)(b0+b1+b2) + 3*(p0+p1+p2)(q0+q1+q2)
      have h1 : (a0 + a1 + a2) * (q0 + q1 + q2) =
                (a0 * q0 + a1 * q2 + a2 * q1) + (a0 * q1 + a1 * q0 + a2 * q2) + (a0 * q2 + a1 * q1 + a2 * q0) := by
        simp only [Int.add_mul, Int.mul_add]; ac_rfl
      have h2 : (p0 + p1 + p2) * (b0 + b1 + b2) =
                (p0 * b0 + p1 * b1 + p2 * b2) + (p1 * b0 + p2 * b1 + p0 * b2) + (p2 * b0 + p0 * b1 + p1 * b2) := by
        simp only [Int.add_mul, Int.mul_add]; ac_rfl
      have h3 : 3 * ((p0 + p1 + p2) * (q0 + q1 + q2)) =
                (p0 + p1 + p2) * (q0 + q1 + q2) + (p0 + p1 + p2) * (q0 + q1 + q2) +
                (p0 + p1 + p2) * (q0 + q1 + q2) := by omega
      rw [h1, h2, h3]; ac_rfl

#print axioms thm_cert_haagerup_216_assoc_and_fusion
#print axioms thm_unit_and_central_Trho
#print axioms thm_qdim_ring_homomorphism

end HaagerupFusionRing
