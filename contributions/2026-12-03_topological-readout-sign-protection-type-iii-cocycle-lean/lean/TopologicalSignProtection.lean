/-
  Coherent Records Protect the Sign of a Topological Readout:
  Positive Gram-Overlap Sign Protection, Exhaustive Zero-Axiom Z_2^3 Type-III
  3-Cocycle Identity & Slant-Product Invariant (-1), and Quadratic Ratio Stability

  Original paper: Yi Liang (arXiv:2612.01317)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace TopologicalSignProtection

/-- **Theorem 1 (Uncalibrated Positive Gram-Overlap Sign Protection):**
    Multiplying a topological readout sign `s ∈ {-1, 1}` by ANY strictly positive
    uncalibrated Gram overlap `g > 0` strictly preserves the sign and precludes zero. -/
theorem gram_overlap_sign_protection (s g : Int) (hs : s = 1 ∨ s = -1) (hg : 0 < g) :
    (0 < g * s ↔ s = 1) ∧ (g * s < 0 ↔ s = -1) ∧ g * s ≠ 0 := by
  rcases hs with rfl | rfl
  · rw [Int.mul_one]
    exact ⟨⟨fun _ => rfl, fun _ => hg⟩, ⟨fun h => by omega, fun h => by omega⟩, by omega⟩
  · rw [Int.mul_neg, Int.mul_one]
    exact ⟨⟨fun h => by omega, fun h => by omega⟩, ⟨fun _ => rfl, fun _ => by omega⟩, by omega⟩

/-- Elements of `ℤ_2^3` represented as `Bool × Bool × Bool`. -/
abbrev Z2_3 := Bool × Bool × Bool

def xor3 (a b : Z2_3) : Z2_3 :=
  (xor a.1 b.1, xor a.2.1 b.2.1, xor a.2.2 b.2.2)

/-- Type-III `ℤ_2^3` 3-cocycle `ω(a, b, c) = (-1)^(a_1 b_2 c_3)`. -/
def omega3 (a b c : Z2_3) : Int :=
  if a.1 && b.2.1 && c.2.2 then -1 else 1

/-- Slant product `(i_g ω)(a, b) = ω(g, a, b) ω(a, b, g) ω(a, g, b)` for `ℤ_2^3`. -/
def slant3 (g a b : Z2_3) : Int :=
  omega3 g a b * omega3 a b g * omega3 a g b

/-- **Theorem 2 (Zero-Axiom Type-III `ℤ_2^3` 3-Cocycle Condition & Nontrivial Invariant `-1`):**
    (1) `ω` satisfies the exact multiplicative 3-cocycle identity on ALL `a, b, c, d ∈ ℤ_2^3`.
    (2) The slant-product commutator on the 3 generators equals `-1`, certifying Type-III nontriviality. -/
theorem type_iii_cocycle_and_slant_cert :
    (∀ a b c d : Z2_3,
      omega3 b c d * omega3 (xor3 a b) c d * omega3 a (xor3 b c) d *
      omega3 a b (xor3 c d) * omega3 a b c = 1) ∧
    (slant3 (true, false, false) (false, true, false) (false, false, true) *
     slant3 (true, false, false) (false, false, true) (false, true, false) = -1) := by
  constructor
  · rintro ⟨a1, a2, a3⟩ ⟨b1, b2, b3⟩ ⟨c1, c2, c3⟩ ⟨d1, d2, d3⟩
    cases a1 <;> cases b1 <;> cases b2 <;> cases c2 <;> cases c3 <;> cases d3 <;> rfl
  · rfl

def absInt (x : Int) : Int := if 0 ≤ x then x else -x

private theorem ite_pos {c : Prop} [Decidable c] {a b : Int} (h : c) :
    (if c then a else b) = a := by
  split
  · rfl
  · contradiction

private theorem ite_neg {c : Prop} [Decidable c] {a b : Int} (h : ¬c) :
    (if c then a else b) = b := by
  split
  · contradiction
  · rfl

/-- **Theorem 3 (Exact Cleared-Denominator Quadratic Ratio Perturbation Bound):**
    For target `T = s * (D - u)` and control `C = D - v` with `s ∈ {-1, 1}`,
    `0 < D`, and `2 * v ≤ D` (so `D ≤ 2 * C`), the cleared-denominator ratio error
    satisfies `D * |T - s * C| ≤ 2 * C * |u - v|`. -/
theorem quadratic_ratio_stability (s D u v : Int)
    (hs : s = 1 ∨ s = -1) (_hD : 0 < D) (hv : 2 * v ≤ D) :
    let T := s * (D - u)
    let C := D - v
    absInt (T - s * C) = absInt (u - v) ∧
    D * absInt (T - s * C) ≤ 2 * C * absInt (u - v) := by
  dsimp only
  have hdiff : absInt (s * (D - u) - s * (D - v)) = absInt (u - v) := by
    rcases hs with rfl | rfl
    · rw [Int.one_mul, Int.one_mul]
      have heq : D - u - (D - v) = -(u - v) := by omega
      rw [heq]
      unfold absInt
      if h1 : 0 ≤ -(u - v) then
        rw [ite_pos h1]
        if h2 : 0 ≤ u - v then rw [ite_pos h2]; omega else rw [ite_neg h2]
      else
        have h2 : 0 ≤ u - v := by omega
        rw [ite_neg h1, ite_pos h2]; omega
    · rw [Int.neg_mul, Int.one_mul, Int.neg_mul, Int.one_mul]
      have heq : -(D - u) - -(D - v) = u - v := by omega
      rw [heq]
  have hnn : 0 ≤ absInt (u - v) := by
    unfold absInt
    if h : 0 ≤ u - v then rw [ite_pos h]; exact h else rw [ite_neg h]; omega
  constructor
  · exact hdiff
  · rw [hdiff]
    have hC : 0 ≤ 2 * (D - v) - D := by omega
    have hmul := Int.mul_nonneg hC hnn
    rw [Int.sub_mul] at hmul
    omega

#print axioms gram_overlap_sign_protection
#print axioms type_iii_cocycle_and_slant_cert
#print axioms quadratic_ratio_stability

end TopologicalSignProtection
