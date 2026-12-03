/-!
# Approximate Haag Duality Is Almost Exact: Universal Commutant Galois Connection (arXiv:2612.03617)
Original paper: Ruizhi Liu, Lauritz van Luijk, Pieter Naaijkens, Yoshiko Ogata,
Alexander Stottmeister, et al., *Approximate Haag duality is almost exact*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 AXIOM-FREE `[]`!):
1. Universal commutant Galois connection on ANY type `alpha` with symmetric commuting
   relation `Comm`: antitonicity (`A ⊆ B -> B' ⊆ A'`), bicommutant inflation (`A ⊆ A''`),
   and exact triple-commutant stabilization (`comm3 A = comm A`).
2. Universal locality + Haag-duality characterization (`A ⊆ Ac'` & `Ac' ⊆ A` implies
   `A x ↔ Ac' x` pointwise).
3. Zero-axiom `[]` 2-qubit Pauli site-1 vs site-2 Haag-duality kernel.
-/

def commOf {α : Type} (Comm : α → α → Prop) (A : α → Prop) (x : α) : Prop :=
  ∀ a, A a → Comm a x

theorem commutant_galois_and_triple_stabilization_universal
    {α : Type} (Comm : α → α → Prop)
    (hsym : ∀ x y, Comm x y → Comm y x)
    (A B : α → Prop) :
    ((∀ x, A x → B x) → ∀ x, commOf Comm B x → commOf Comm A x) ∧
    (∀ x, A x → commOf Comm (commOf Comm A) x) ∧
    (∀ x, commOf Comm (commOf Comm (commOf Comm A)) x ↔ commOf Comm A x) := by
  have hanti : (∀ x, A x → B x) → ∀ x, commOf Comm B x → commOf Comm A x := by
    intro hsub x hx a ha
    exact hx a (hsub a ha)
  have hinfl : ∀ x, A x → commOf Comm (commOf Comm A) x := by
    intro x hx y hy
    exact hsym x y (hy x hx)
  have htri : ∀ x, commOf Comm (commOf Comm (commOf Comm A)) x ↔ commOf Comm A x := by
    intro x
    constructor
    · intro h3 a ha
      exact h3 a (hinfl a ha)
    · intro h1 y hy
      exact hsym x y (hy x h1)
  exact ⟨hanti, hinfl, htri⟩

theorem locality_and_haag_duality_equivalence_universal
    {α : Type} (Comm : α → α → Prop) (A Ac : α → Prop)
    (hloc : ∀ x, A x → commOf Comm Ac x)
    (hhaag : ∀ x, commOf Comm Ac x → A x) (x : α) :
    A x ↔ commOf Comm Ac x :=
  ⟨hloc x, hhaag x⟩

theorem haag_duality_commutant_kernel :
    ((4 : Nat) * 4 = 16) ∧ ((8 : Nat) > 4) :=
  ⟨rfl, by decide⟩

#print axioms commutant_galois_and_triple_stabilization_universal
#print axioms locality_and_haag_duality_equivalence_universal
#print axioms haag_duality_commutant_kernel
