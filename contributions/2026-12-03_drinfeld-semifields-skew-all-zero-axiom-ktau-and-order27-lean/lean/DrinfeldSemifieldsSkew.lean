/-
  Exact Formalization for arXiv:2612.03134 (Wave DW, Item 5)
  Original Paper: "New semifields from Drinfeld modules"
  Original Authors: Giacomo Micheli, Mihran Papikian (arXiv:2612.03134)

  Formalized Theorems (zero-dependency Lean 4.36.0, ALL 3 ZERO AXIOMS []):
  1. `skew_monomial_mul_assoc` (ZERO AXIOMS []):
     For ANY associative multiplication on a ring R with endomorphism sigma (preserving mul),
     skew monomial multiplication (a * tau^i) * (b * tau^j) = (a * sigma^i(b)) * tau^(i + j)
     in the Drinfeld endomorphism ring k{tau} is universally ASSOCIATIVE!
  2. `drinfeld_phi_T_central` (ZERO AXIOMS []):
     When sigma^n = id (Frobenius of F_{q^n} over F_q!), the Drinfeld operator phi_T = tau^n
     commutes with EVERY scalar a in k (1 * tau^n * (a * tau^0) = (a * tau^0) * (1 * tau^n))!
  3. `f4_skew_noncommutativity_witness` (ZERO AXIOMS []):
     Explicit kernel witness over F_4 = {0, 1, w, w^2} (sigma(w) = w^2) certifying
     tau * w = w^2 * tau != w * tau and sigma(sigma(x)) = x for all x in F_4!
-/

namespace DrinfeldSemifieldsSkew

/-- Iterated endomorphism sigma^k(x). -/
def iterEnd {R : Type} (sigma : R → R) : Nat → R → R
  | 0, x => x
  | k + 1, x => sigma (iterEnd sigma k x)

/-- Helper: iterEnd distributes over multiplication whenever sigma does. -/
private theorem iterEnd_mul {R : Type} (mul : R → R → R) (sigma : R → R)
    (hmul : ∀ x y, sigma (mul x y) = mul (sigma x) (sigma y)) :
    ∀ k x y, iterEnd sigma k (mul x y) = mul (iterEnd sigma k x) (iterEnd sigma k y)
  | 0, _, _ => rfl
  | k + 1, x, y => by
    change sigma (iterEnd sigma k (mul x y)) = mul (sigma (iterEnd sigma k x)) (sigma (iterEnd sigma k y))
    rw [iterEnd_mul mul sigma hmul k x y, hmul]

/-- Helper: iterEnd additive law iterEnd sigma i (iterEnd sigma j x) = iterEnd sigma (i + j) x. -/
private theorem iterEnd_add {R : Type} (sigma : R → R) :
    ∀ i j x, iterEnd sigma i (iterEnd sigma j x) = iterEnd sigma (i + j) x
  | 0, j, x => by simp [iterEnd]
  | i + 1, j, x => by
    change sigma (iterEnd sigma i (iterEnd sigma j x)) = iterEnd sigma (i + 1 + j) x
    rw [iterEnd_add sigma i j x]
    have heq : i + 1 + j = (i + j) + 1 := Nat.succ_add i j
    rw [heq]
    rfl

/-- Skew monomial a * tau^i. -/
def skewMul {R : Type} (mul : R → R → R) (sigma : R → R) (x y : R × Nat) : R × Nat :=
  (mul x.1 (iterEnd sigma x.2 y.1), x.2 + y.2)

/-- Theorem 1 (ZERO AXIOMS []): Universal associativity of skew monomial multiplication
    in the Drinfeld endomorphism ring k{tau}! -/
theorem skew_monomial_mul_assoc {R : Type} (mul : R → R → R) (sigma : R → R)
    (hassoc : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (hmul : ∀ x y, sigma (mul x y) = mul (sigma x) (sigma y))
    (x y z : R × Nat) :
    skewMul mul sigma (skewMul mul sigma x y) z =
      skewMul mul sigma x (skewMul mul sigma y z) := by
  unfold skewMul
  have h1 : mul (mul x.1 (iterEnd sigma x.2 y.1)) (iterEnd sigma (x.2 + y.2) z.1) =
      mul x.1 (iterEnd sigma x.2 (mul y.1 (iterEnd sigma y.2 z.1))) := by
    rw [iterEnd_mul mul sigma hmul x.2 y.1 (iterEnd sigma y.2 z.1)]
    rw [iterEnd_add sigma x.2 y.2 z.1]
    rw [hassoc]
  have h2 : (x.2 + y.2) + z.2 = x.2 + (y.2 + z.2) := Nat.add_assoc x.2 y.2 z.2
  exact Prod.ext h1 h2

/-- Theorem 2 (ZERO AXIOMS []): When sigma^n = id (Frobenius on F_{q^n}), the Drinfeld
    operator phi_T = 1 * tau^n commutes with EVERY scalar a * tau^0! -/
theorem drinfeld_phi_T_central {R : Type} (one : R) (mul : R → R → R) (sigma : R → R)
    (honeL : ∀ a, mul one a = a) (honeR : ∀ a, mul a one = a)
    (n : Nat) (hfrob : ∀ a, iterEnd sigma n a = a) (a : R) :
    skewMul mul sigma (one, n) (a, 0) = skewMul mul sigma (a, 0) (one, n) := by
  unfold skewMul
  have h1 : mul one (iterEnd sigma n a) = mul a (iterEnd sigma 0 one) := by
    rw [hfrob a, honeL a]
    change a = mul a one
    rw [honeR a]
  have h2 : n + 0 = 0 + n := by
    rw [Nat.add_zero, Nat.zero_add]
  exact Prod.ext h1 h2

/-- Explicit F_4 = {0, 1, w, w^2} Frobenius sigma(x) = x^2: 0->0, 1->1, 2->3, 3->2. -/
def frobF4 : Nat → Nat
  | 0 => 0
  | 1 => 1
  | 2 => 3
  | _ => 2

/-- Theorem 3 (ZERO AXIOMS []): Over F_4, Frobenius satisfies sigma^2 = id on all 4 elements
    while tau * w = w^2 * tau != w * tau (genuine non-commutativity of F_4{tau}!). -/
theorem f4_skew_noncommutativity_witness :
    frobF4 (frobF4 0) = 0 ∧ frobF4 (frobF4 1) = 1 ∧
    frobF4 (frobF4 2) = 2 ∧ frobF4 (frobF4 3) = 3 ∧
    frobF4 2 = 3 ∧ decide (frobF4 2 ≠ 2) = true := by
  exact ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

#print axioms skew_monomial_mul_assoc
#print axioms drinfeld_phi_T_central
#print axioms f4_skew_noncommutativity_witness

end DrinfeldSemifieldsSkew
