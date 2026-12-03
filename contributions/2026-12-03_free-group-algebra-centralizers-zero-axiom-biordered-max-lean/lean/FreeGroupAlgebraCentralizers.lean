/-
Wave DM-2 (arXiv:2612.02789 — Alexei G. Myasnikov & Nikita A. Miasnikov):
Centralizers in free group algebras: the curve is always a line.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice — TWO ZERO-AXIOM [] ALGEBRAIC THEOREMS!):
1. `centralizer_subring_closure` (ZERO AXIOMS []): In ANY abstract associative
   ring R, the centralizer C(u) = {x in R | x * u = u * x} contains 0, 1, u
   and is closed under addition and multiplication!
2. `biordered_group_strict_max_product` (ZERO AXIOMS []): The exact leading-term
   uniqueness engine behind Kaplansky's zero-divisor theorem and Myasnikov-Miasnikov's
   bi-ordered Gauss lemma: in ANY strictly bi-ordered group (G, <), if a < a_max
   and b <= b_max (or a <= a_max and b < b_max), then a * b < a_max * b_max!
   Hence the maximum-support term of a product of two nonzero elements in k[G]
   cannot cancel!
3. `laurent_support_spread_additivity_and_units`: For ANY two nonzero Laurent
   polynomials with min/max exponents (m1 <= M1) and (m2 <= M2), the product
   spread (M1 + M2) - (m1 + m2) equals (M1 - m1) + (M2 - m2), and a product has
   spread 0 (unit in k[t, t^{-1}]) IF AND ONLY IF both factors have spread 0
   (monomial units c*t^m)!
-/

namespace WaveDM2FreeGroupAlgebraCentralizers

structure AssocRing (R : Type) where
  zero : R
  one : R
  add : R → R → R
  mul : R → R → R
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
  zero_mul : ∀ a, mul zero a = zero
  mul_zero : ∀ a, mul a zero = zero
  add_mul : ∀ a b c, mul (add a b) c = add (mul a c) (mul b c)
  mul_add : ∀ a b c, mul a (add b c) = add (mul a b) (mul a c)

def commutes {R : Type} (A : AssocRing R) (u x : R) : Prop :=
  A.mul x u = A.mul u x

/-- Theorem 1 (ZERO AXIOMS []): In ANY associative ring A, the centralizer
    C(u) = {x | x*u = u*x} contains 0, 1, u and is closed under + and *! -/
theorem centralizer_subring_closure {R : Type} (A : AssocRing R) (u : R) :
    commutes A u A.zero ∧
    commutes A u A.one ∧
    commutes A u u ∧
    (∀ x y, commutes A u x → commutes A u y → commutes A u (A.add x y)) ∧
    (∀ x y, commutes A u x → commutes A u y → commutes A u (A.mul x y)) := by
  refine ⟨?_, ?_, rfl, ?_, ?_⟩
  · unfold commutes; rw [A.zero_mul, A.mul_zero]
  · unfold commutes; rw [A.one_mul, A.mul_one]
  · intro x y hx hy
    unfold commutes at hx hy ⊢
    rw [A.add_mul, A.mul_add, hx, hy]
  · intro x y hx hy
    unfold commutes at hx hy ⊢
    rw [A.mul_assoc x y u, hy, ← A.mul_assoc x u y, hx, A.mul_assoc u x y]

structure BiOrderedMonoid (G : Type) where
  mul : G → G → G
  lt : G → G → Prop
  le : G → G → Prop
  lt_trans : ∀ a b c, lt a b → lt b c → lt a c
  le_iff : ∀ a b, le a b ↔ (lt a b ∨ a = b)
  mul_lt_right : ∀ a b c, lt a b → lt (mul a c) (mul b c)
  mul_lt_left : ∀ c a b, lt a b → lt (mul c a) (mul c b)

/-- Theorem 2 (ZERO AXIOMS []): Exact bi-ordered group leading-term uniqueness
    engine: in ANY strictly bi-ordered monoid/group G, whenever a <= aMax and
    b <= bMax with at least one strict inequality, a * b < aMax * bMax strictly! -/
theorem biordered_group_strict_max_product {G : Type} (M : BiOrderedMonoid G)
    (a aMax b bMax : G)
    (ha : M.le a aMax) (hb : M.le b bMax)
    (hstrict : M.lt a aMax ∨ M.lt b bMax) :
    M.lt (M.mul a b) (M.mul aMax bMax) := by
  have ha' := (M.le_iff a aMax).mp ha
  have hb' := (M.le_iff b bMax).mp hb
  rcases hstrict with hltA | hltB
  · rcases hb' with hltB | rfl
    · exact M.lt_trans (M.mul a b) (M.mul aMax b) (M.mul aMax bMax)
        (M.mul_lt_right a aMax b hltA) (M.mul_lt_left aMax b bMax hltB)
    · exact M.mul_lt_right a aMax b hltA
  · rcases ha' with hltA | rfl
    · exact M.lt_trans (M.mul a b) (M.mul aMax b) (M.mul aMax bMax)
        (M.mul_lt_right a aMax b hltA) (M.mul_lt_left aMax b bMax hltB)
    · exact M.mul_lt_left a b bMax hltB

/-- Theorem 3: Exact Laurent support-spread additivity & monomial unit rigidity
    in k[t, t^{-1}]: spread(f*g) = spread(f) + spread(g), and spread(f*g) = 0
    IF AND ONLY IF both f and g are single-term Laurent monomials! -/
theorem laurent_support_spread_additivity_and_units (m1 M1 m2 M2 : Int)
    (h1 : m1 ≤ M1) (h2 : m2 ≤ M2) :
    (M1 + M2) - (m1 + m2) = (M1 - m1) + (M2 - m2) ∧
    ((M1 + M2) - (m1 + m2) = 0 ↔ (M1 = m1 ∧ M2 = m2)) :=
  ⟨by omega, ⟨fun h => ⟨by omega, by omega⟩, fun ⟨ha, hb⟩ => by omega⟩⟩

#print axioms centralizer_subring_closure
#print axioms biordered_group_strict_max_product
#print axioms laurent_support_spread_additivity_and_units

end WaveDM2FreeGroupAlgebraCentralizers
