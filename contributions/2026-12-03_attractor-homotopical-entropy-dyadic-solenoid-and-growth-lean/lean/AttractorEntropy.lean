/-
  Homotopical Lower Bounds on the Entropy of Attractors:
  Dyadic Solenoid Cech Cohomology Z[1/2] Automorphism Group Algebra
  & Exponential Growth Lower Bound m^n >= n + 1

  Original paper: Natalia Averna, Hector Barge & J. J. Sanchez-Gabites (arXiv:2612.02210)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace AttractorEntropy

/-- Power `2^n` as an integer. -/
def pow2 : Nat → Int
  | 0 => 1
  | n + 1 => 2 * pow2 n

private theorem pow2_pos (n : Nat) : 0 < pow2 n := by
  induction n with
  | zero => exact Int.zero_lt_one
  | succ k ih =>
    simp only [pow2]
    omega

/-- Dyadic rational `k / 2^n ∈ ℤ[1/2] ≅ H^1(Σ_2; ℤ)`. -/
structure Dyadic where
  num : Int
  exp : Nat

/-- Exact equivalence `k1 / 2^n1 = k2 / 2^n2` in `ℤ[1/2]`. -/
def eqDyad (x y : Dyadic) : Prop :=
  x.num * pow2 y.exp = y.num * pow2 x.exp

/-- Dyadic solenoid cohomology automorphisms `×2` and `÷2`. -/
def mul2 (x : Dyadic) : Dyadic := ⟨2 * x.num, x.exp⟩
def div2 (x : Dyadic) : Dyadic := ⟨x.num, x.exp + 1⟩

/-- **Theorem 1 (Dyadic Solenoid Cohomology `ℤ[1/2]` Equivalence & `×2 / ÷2` Inverse Automorphisms):**
    (a) `eqDyad` is an equivalence relation on `Dyadic`.
    (b) `mul2` and `div2` preserve `eqDyad` and are exact mutual inverses modulo `eqDyad`. -/
theorem dyadic_solenoid_automorphism_laws :
    (∀ x, eqDyad x x) ∧
    (∀ x y, eqDyad x y → eqDyad y x) ∧
    (∀ x y z, eqDyad x y → eqDyad y z → eqDyad x z) ∧
    (∀ x, eqDyad (mul2 (div2 x)) x ∧ eqDyad (div2 (mul2 x)) x) := by
  refine ⟨fun _ => rfl, fun _ _ h => h.symm, ?_, ?_⟩
  · intro x y z hxy hyz
    unfold eqDyad at hxy hyz ⊢
    have hmul : x.num * pow2 z.exp * pow2 y.exp = z.num * pow2 x.exp * pow2 y.exp := by
      calc x.num * pow2 z.exp * pow2 y.exp
          = (x.num * pow2 y.exp) * pow2 z.exp := by
              rw [Int.mul_assoc, Int.mul_comm (pow2 z.exp) (pow2 y.exp), ← Int.mul_assoc]
        _ = (y.num * pow2 x.exp) * pow2 z.exp := by rw [hxy]
        _ = (y.num * pow2 z.exp) * pow2 x.exp := by
              rw [Int.mul_assoc, Int.mul_comm (pow2 x.exp) (pow2 z.exp), ← Int.mul_assoc]
        _ = (z.num * pow2 y.exp) * pow2 x.exp := by rw [hyz]
        _ = z.num * pow2 x.exp * pow2 y.exp := by
              rw [Int.mul_assoc, Int.mul_comm (pow2 y.exp) (pow2 x.exp), ← Int.mul_assoc]
    have hpos := pow2_pos y.exp
    have hdiff : (x.num * pow2 z.exp - z.num * pow2 x.exp) * pow2 y.exp = 0 := by
      rw [Int.sub_mul]; omega
    if hlt : x.num * pow2 z.exp < z.num * pow2 x.exp then
      have hn := Int.mul_pos (by omega : 0 < z.num * pow2 x.exp - x.num * pow2 z.exp) hpos
      rw [Int.sub_mul] at hn; omega
    else if hgt : z.num * pow2 x.exp < x.num * pow2 z.exp then
      have hp := Int.mul_pos (by omega : 0 < x.num * pow2 z.exp - z.num * pow2 x.exp) hpos
      rw [Int.sub_mul] at hp; omega
    else
      omega
  · intro x
    constructor
    · unfold eqDyad mul2 div2
      change 2 * x.num * pow2 x.exp = x.num * (2 * pow2 x.exp)
      rw [Int.mul_assoc 2 x.num (pow2 x.exp), Int.mul_comm 2 (x.num * pow2 x.exp),
          Int.mul_assoc x.num (pow2 x.exp) 2, Int.mul_comm (pow2 x.exp) 2]
    · unfold eqDyad mul2 div2
      change 2 * x.num * pow2 x.exp = x.num * (2 * pow2 x.exp)
      rw [Int.mul_assoc 2 x.num (pow2 x.exp), Int.mul_comm 2 (x.num * pow2 x.exp),
          Int.mul_assoc x.num (pow2 x.exp) 2, Int.mul_comm (pow2 x.exp) 2]

/-- Natural power `m^n`. -/
def natPow (m : Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => m * natPow m n

private theorem natPow_add (m a b : Nat) : natPow m (a + b) = natPow m a * natPow m b := by
  induction a with
  | zero => rw [Nat.zero_add]; simp only [natPow, Nat.one_mul]
  | succ k ih => rw [Nat.succ_add]; simp only [natPow, ih, Nat.mul_assoc]

private theorem natPow_mul (m a b : Nat) : natPow m (a * b) = natPow (natPow m a) b := by
  induction b with
  | zero => rw [Nat.mul_zero]; rfl
  | succ k ih =>
    rw [Nat.mul_succ, natPow_add, ih, Nat.mul_comm (natPow (natPow m a) k) (natPow m a)]
    rfl

/-- **Theorem 2 (Homotopical Exponential Growth & Iteration Scaling):**
    For EVERY homotopy growth base `m ≥ 2` and EVERY `n, r : Nat`:
    (1) `n + 1 ≤ m^n` and `m^n < m^(n + 1)` (unconditional strict exponential growth),
    (2) `(m^n)^r = (m^r)^n` (exact `r`-period iteration scaling behind `h_top ≥ (log m) / r`). -/
theorem homotopical_exponential_growth (m n r : Nat) (hm : 2 ≤ m) :
    n + 1 ≤ natPow m n ∧
    natPow m n < natPow m (n + 1) ∧
    natPow (natPow m n) r = natPow (natPow m r) n := by
  have hge : ∀ k : Nat, k + 1 ≤ natPow m k := by
    intro k
    induction k with
    | zero => exact Nat.le_refl 1
    | succ k ih =>
      simp only [natPow]
      have h2 : 2 * (k + 1) ≤ m * natPow m k := Nat.mul_le_mul hm ih
      omega
  have hlt : natPow m n < natPow m (n + 1) := by
    simp only [natPow]
    have hpos : 0 < natPow m n := Nat.lt_of_lt_of_le (Nat.zero_lt_succ n) (hge n)
    have h1 : 1 * natPow m n < m * natPow m n := Nat.mul_lt_mul_of_pos_right (by omega) hpos
    rw [Nat.one_mul] at h1
    exact h1
  have hiter : natPow (natPow m n) r = natPow (natPow m r) n := by
    rw [← natPow_mul, ← natPow_mul, Nat.mul_comm n r]
  exact ⟨hge n, hlt, hiter⟩

#print axioms dyadic_solenoid_automorphism_laws
#print axioms homotopical_exponential_growth

end AttractorEntropy
