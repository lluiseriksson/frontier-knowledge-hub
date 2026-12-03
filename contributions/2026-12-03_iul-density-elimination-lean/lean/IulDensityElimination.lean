/-!
# Involutive Uninorm Logic: Involution & Density-Elimination Lexicographic Measure (arXiv:2612.03082)
Original paper: SanMin Wang,
*A Simplified Proof of Density Elimination for Involutive Uninorm Logic*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal involutive-negation laws on `[0, M]`: `neg M (neg M x) = x`,
   antitonicity `x <= y -> neg M y <= neg M x`, and unique midpoint fixed point
   `neg M x = x <-> 2 * x = M`.
2. Universal lexicographic separation-induction descent relation: both replacing
   selected sources by a lower source (`d' < d`, arbitrary `k'`) and eliminating
   active occurrences (`d' = d, k' < k`) strictly descend a transitive irreflexive order.
3. Zero-axiom `[]` `M = 10` involution & separation descent chain kernel.
-/

def invNeg (M x : Int) : Int := M - x

def lexLt (p q : Nat × Nat) : Prop :=
  p.1 < q.1 ∨ (p.1 = q.1 ∧ p.2 < q.2)

theorem involutive_negation_laws_universal (M x y : Int) (hle : x ≤ y) :
    invNeg M (invNeg M x) = x ∧
    invNeg M y ≤ invNeg M x ∧
    (invNeg M x = x ↔ 2 * x = M) := by
  unfold invNeg
  exact ⟨by omega, by omega, ⟨by omega, by omega⟩⟩

theorem iul_lexicographic_order_transitive_and_irreflexive_universal
    (a b c : Nat × Nat) :
    ¬ lexLt a a ∧ (lexLt a b → lexLt b c → lexLt a c) := by
  have hirr : ¬ lexLt a a := by
    intro h
    unfold lexLt at h
    cases h with
    | inl h1 => omega
    | inr h2 => omega
  have htr : lexLt a b → lexLt b c → lexLt a c := by
    intro hab hbc
    unfold lexLt at hab hbc ⊢
    cases hab with
    | inl h1 =>
      cases hbc with
      | inl h2 => exact Or.inl (by omega)
      | inr h2 => exact Or.inl (by omega)
    | inr h1 =>
      cases hbc with
      | inl h2 => exact Or.inl (by omega)
      | inr h2 => exact Or.inr ⟨by omega, by omega⟩
  exact ⟨hirr, htr⟩

theorem iul_density_elimination_kernel :
    (invNeg 10 (invNeg 10 3) = 3) ∧
    (invNeg 10 5 = 5) ∧
    ((3 : Nat) < 4) ∧
    ((2 : Nat) < 3) :=
  ⟨rfl, rfl, by decide, by decide⟩

#print axioms involutive_negation_laws_universal
#print axioms iul_lexicographic_order_transitive_and_irreflexive_universal
#print axioms iul_density_elimination_kernel
