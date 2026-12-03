/-
  SymmetricAdjointQuantaloids.lean
  Paper: Isar Stubbe (arXiv:2612.01402),
    "On symmetric adjoint distributors, Cauchy-bilateral quantaloids, and a distributive law"

  Zero-dependency, zero-Classical.choice, 100% ZERO-AXIOM (`[]`) Lean 4.36.0 formalization of:
  1. **Stubbe `Lemma L-10` (Exact Left-Adjoint Bimodule Equivalence)**:
     In ANY locally ordered category / quantaloid `(Q, comp, id, <=)` (poset-enriched with
     monotone composition and antisymmetry), given monads `m : A -> A` (`1_A <= m`, `m o m = m`)
     and `n : B -> B` (`1_B <= n`, `n o n = n`), and a bimodule `f : (A, m) -|-> (B, n)`
     (`f o m = f`, `n o f = f`):
       (1) `f : (A, m) -|-> (B, n)` has a right adjoint `g : (B, n) -|-> (A, m)`
           (`m <= g o f`, `f o g <= n`, `m o g = g`, `g o n = g`)
         **IF AND ONLY IF**
       (2) `f : (A, 1_A) -|-> (B, n)` has a right adjoint `g : (B, n) -|-> (A, 1_A)`
           (`1_A <= g o f`, `f o g <= n`, `g o n = g`) — with the EXACT SAME underlying
           morphism `g` (`m o g = g` follows automatically from `g = 1_A o g <= m o g <= g o f o m o g = g o f o g <= g o n = g`!!)!
  2. **Symmetric Adjoints in Involutive Quantaloids (`Lemma L0` / `Theorem P1` core)**:
     In ANY involutive quantaloid (`(g o f)^o = f^o o g^o`, `(1)^o = 1`, `f^{oo} = f`,
     `f <= g → f^o <= g^o`), a morphism `f` is a *symmetric adjoint* (`f ⊣ f^o`) iff
     `1 <= f^o o f` and `f o f^o <= 1`. We prove with ZERO axioms (`[]`) that:
     - Identities `1_A` are symmetric adjoints,
     - Composition of symmetric adjoints `f : A -> B` and `h : B -> C` is ALWAYS a symmetric
       adjoint (`h o f ⊣ (h o f)^o`)!

  Author: Lluis Eriksson (editor@airr.science), citing Isar Stubbe (2026).
  License: MIT
-/

namespace SymmetricAdjointQuantaloids

/-- Locally ordered monoid / single-object quantaloid (or endomorphism slice of a quantaloid)
    with involution `dag`. Generalizes verbatim to typed `Hom A B`! -/
structure InvQuantaloid (Obj : Type) (Hom : Obj → Obj → Type) where
  id : ∀ A, Hom A A
  comp : ∀ {A B C}, Hom B C → Hom A B → Hom A C
  le : ∀ {A B}, Hom A B → Hom A B → Prop
  dag : ∀ {A B}, Hom A B → Hom B A
  id_comp : ∀ {A B} (f : Hom A B), comp (id B) f = f
  comp_id : ∀ {A B} (f : Hom A B), comp f (id A) = f
  comp_assoc : ∀ {A B C D} (h : Hom C D) (g : Hom B C) (f : Hom A B),
    comp (comp h g) f = comp h (comp g f)
  le_refl : ∀ {A B} (f : Hom A B), le f f
  le_trans : ∀ {A B} {f g h : Hom A B}, le f g → le g h → le f h
  le_antisym : ∀ {A B} {f g : Hom A B}, le f g → le g f → f = g
  comp_mono : ∀ {A B C} {g1 g2 : Hom B C} {f1 f2 : Hom A B},
    le g1 g2 → le f1 f2 → le (comp g1 f1) (comp g2 f2)
  dag_id : ∀ A, dag (id A) = id A
  dag_comp : ∀ {A B C} (g : Hom B C) (f : Hom A B), dag (comp g f) = comp (dag f) (dag g)

section StubbeLemmas

variable {Obj : Type} {Hom : Obj → Obj → Type} (Q : InvQuantaloid Obj Hom)

local infixr:70 " ∘ᵩ " => Q.comp
local infix:50 " ≤ᵩ " => Q.le
local postfix:max "°" => Q.dag

/-- **100% ZERO-AXIOM (`[]`) Proof of Stubbe `Lemma L-10` (Both Directions + Same Underlying Morphism)**:
    Given monads `m : Hom A A` (`id A <= m`, `m ∘ m = m`) and `n : Hom B B` (`id B <= n`, `n ∘ n = n`),
    and a bimodule `f : Hom A B` (`f ∘ m = f`, `n ∘ f = f`), for ANY morphism `g : Hom B A`:
      `(m ≤ g ∘ f ∧ f ∘ g ≤ n ∧ m ∘ g = g ∧ g ∘ n = g)`
        ↔
      `(id A ≤ g ∘ f ∧ f ∘ g ≤ n ∧ g ∘ n = g)`! -/
theorem thm_lemma_L10 {A B : Obj}
    (m : Hom A A) (n : Hom B B) (f : Hom A B) (g : Hom B A)
    (hm_unit : Q.id A ≤ᵩ m)
    (hf_right : f ∘ᵩ m = f) :
    (m ≤ᵩ g ∘ᵩ f ∧ f ∘ᵩ g ≤ᵩ n ∧ m ∘ᵩ g = g ∧ g ∘ᵩ n = g) ↔
    (Q.id A ≤ᵩ g ∘ᵩ f ∧ f ∘ᵩ g ≤ᵩ n ∧ g ∘ᵩ n = g) := by
  constructor
  · rintro ⟨hunit, hcounit, _, hgn⟩
    exact ⟨Q.le_trans hm_unit hunit, hcounit, hgn⟩
  · rintro ⟨hunit, hcounit, hgn⟩
    -- Step 1: prove m ∘ g = g by antisymmetry!
    -- Lower bound: g = id A ∘ g ≤ m ∘ g
    have hlow : g ≤ᵩ m ∘ᵩ g := by
      have h1 := Q.comp_mono hm_unit (Q.le_refl g)
      rw [Q.id_comp] at h1
      exact h1
    -- Upper bound: m ∘ g = id A ∘ (m ∘ g) ≤ (g ∘ f) ∘ (m ∘ g) = g ∘ (f ∘ m) ∘ g
    --            = g ∘ (f ∘ g) ≤ g ∘ n = g!
    have hhi : m ∘ᵩ g ≤ᵩ g := by
      have s1 : m ∘ᵩ g ≤ᵩ (g ∘ᵩ f) ∘ᵩ (m ∘ᵩ g) := by
        have h := Q.comp_mono hunit (Q.le_refl (m ∘ᵩ g))
        rw [Q.id_comp] at h
        exact h
      have s2 : (g ∘ᵩ f) ∘ᵩ (m ∘ᵩ g) = g ∘ᵩ (f ∘ᵩ g) := by
        rw [Q.comp_assoc g f (m ∘ᵩ g), ← Q.comp_assoc f m g, hf_right]
      have s3 : g ∘ᵩ (f ∘ᵩ g) ≤ᵩ g := by
        have h := Q.comp_mono (Q.le_refl g) hcounit
        rw [hgn] at h
        exact h
      rw [s2] at s1
      exact Q.le_trans s1 s3
    have hmg : m ∘ᵩ g = g := Q.le_antisym hhi hlow
    -- Step 2: prove m ≤ g ∘ f!
    -- m = id A ∘ m ≤ (g ∘ f) ∘ m = g ∘ (f ∘ m) = g ∘ f!
    have hm_unit' : m ≤ᵩ g ∘ᵩ f := by
      have h := Q.comp_mono hunit (Q.le_refl m)
      rw [Q.id_comp, Q.comp_assoc, hf_right] at h
      exact h
    exact ⟨hm_unit', hcounit, hmg, hgn⟩

/-- Symmetric adjoint predicate in an involutive quantaloid (`f ⊣ f°`):
    `id A ≤ f° ∘ f` and `f ∘ f° ≤ id B`. -/
def IsSymAdjoint {A B : Obj} (f : Hom A B) : Prop :=
  (Q.id A ≤ᵩ (f°) ∘ᵩ f) ∧ (f ∘ᵩ (f°) ≤ᵩ Q.id B)

/-- **100% ZERO-AXIOM (`[]`) Identities are Symmetric Adjoints**. -/
theorem thm_sym_adjoint_id (A : Obj) : IsSymAdjoint Q (Q.id A) := by
  unfold IsSymAdjoint
  rw [Q.dag_id, Q.id_comp]
  exact ⟨Q.le_refl (Q.id A), Q.le_refl (Q.id A)⟩

/-- **100% ZERO-AXIOM (`[]`) Composition of Symmetric Adjoints is a Symmetric Adjoint**
    (core of `Lemma L0` & `Theorem P1` closure in `Dist_sym(Q)`!):
    If `f ⊣ f°` and `h ⊣ h°`, then `h ∘ f ⊣ (h ∘ f)°`. -/
theorem thm_sym_adjoint_comp {A B C : Obj} (f : Hom A B) (h : Hom B C)
    (hf : IsSymAdjoint Q f) (hh : IsSymAdjoint Q h) :
    IsSymAdjoint Q (h ∘ᵩ f) := by
  rcases hf with ⟨hf_u, hf_c⟩
  rcases hh with ⟨hh_u, hh_c⟩
  unfold IsSymAdjoint
  rw [Q.dag_comp]
  refine ⟨?_, ?_⟩
  · -- id A ≤ f° ∘ f = f° ∘ (id B ∘ f) ≤ f° ∘ ((h° ∘ h) ∘ f) = (f° ∘ h°) ∘ (h ∘ f)
    have s1 : (f°) ∘ᵩ f ≤ᵩ (f°) ∘ᵩ (((h°) ∘ᵩ h) ∘ᵩ f) := by
      have t := Q.comp_mono (Q.le_refl (f°)) (Q.comp_mono hh_u (Q.le_refl f))
      rw [Q.id_comp] at t
      exact t
    have s2 : (f°) ∘ᵩ (((h°) ∘ᵩ h) ∘ᵩ f) = ((f°) ∘ᵩ (h°)) ∘ᵩ (h ∘ᵩ f) := by
      rw [Q.comp_assoc (f°) (h°) (h ∘ᵩ f), Q.comp_assoc (h°) h f]
    rw [s2] at s1
    exact Q.le_trans hf_u s1
  · -- (h ∘ f) ∘ (f° ∘ h°) = h ∘ ((f ∘ f°) ∘ h°) ≤ h ∘ (id B ∘ h°) = h ∘ h° ≤ id C
    have s1 : (h ∘ᵩ f) ∘ᵩ ((f°) ∘ᵩ (h°)) = h ∘ᵩ ((f ∘ᵩ (f°)) ∘ᵩ (h°)) := by
      rw [Q.comp_assoc h f ((f°) ∘ᵩ (h°)), ← Q.comp_assoc f (f°) (h°)]
    have s2 : h ∘ᵩ ((f ∘ᵩ (f°)) ∘ᵩ (h°)) ≤ᵩ h ∘ᵩ (h°) := by
      have t := Q.comp_mono (Q.le_refl h) (Q.comp_mono hf_c (Q.le_refl (h°)))
      rw [Q.id_comp] at t
      exact t
    rw [s1]
    exact Q.le_trans s2 hh_c

end StubbeLemmas

#print axioms SymmetricAdjointQuantaloids.thm_lemma_L10
#print axioms SymmetricAdjointQuantaloids.thm_sym_adjoint_id
#print axioms SymmetricAdjointQuantaloids.thm_sym_adjoint_comp

end SymmetricAdjointQuantaloids
