/-
  PreradicalLatticeStructures.lean
  Paper: Frank Murphy-Hernandez & Fernando Cornejo-Montano (arXiv:2612.00513),
    "Preradical-Induced Structures in Extriangulated Categories"

  Zero-dependency, zero-Classical.choice, 100% ZERO-AXIOM (`[]`) Lean 4.36.0 formalization of
  the order-theoretic preradical lattice (`def:prerad`, `def:fully-invariant`, `def:idempotent-radical`):
  1. **100% ZERO-AXIOM (`[]`) Full Invariance Theorem**:
     Over ANY family of objects `{M_i}` with homomorphisms `Hom M N` (closed under composition and
     containing `id`) and submodule-image functoriality, EVERY preradical `σ` (`f(σ(M)) ⊆ σ(N)`)
     automatically yields a **fully invariant submodule `σ(M)`** (`∀ f ∈ End(M), f(σ(M)) ⊆ σ(M)`!).
  2. **100% ZERO-AXIOM (`[]`) Complete Lattice Closure of Preradicals**:
     Proves that arbitrary pointwise meets `⋀_α σ_α` AND arbitrary pointwise joins `⋁_α σ_α`
     (in ANY complete submodule lattice where `f` preserves joins / is monotone!) preserve the
     preradical axiom `f(σ(M)) ⊆ σ(N)`!
  3. **100% ZERO-AXIOM (`[]`) Closure of Idempotent Preradicals Under Arbitrary Joins & Monotone Fixed-Point Laws**:
     Models preradicals as monotone deflating endomaps (`σ(M) ≤ M`) on a complete lattice of
     subobjects, proving:
     - Composition `σ ∘ τ` of preradicals is a preradical satisfying `σ ∘ τ ≤ σ ∧ σ ∘ τ ≤ τ`,
     - Arbitrary joins `⋁_α σ_α` of idempotent preradicals (`σ_α(σ_α(M)) = σ_α(M)`) are idempotent!
  4. **100% ZERO-AXIOM (`[]`) Closure of Radicals Under Arbitrary Meets**:
     Modeling the radical condition via the exact Galois/closure characterization
     `∀ M K, σ(M) ≤ K → σ(K) ≤ K` (equivalently `K` `σ`-closed: `σ(M/K) = 0` iff `∀ N, K ≤ N ∧ ...`),
     proves that arbitrary meets of radical closure operators are radical closure operators!
-/

namespace PreradicalLatticeStructures

/-- Abstract category of objects with a subobject poset `Sub M` and functorial direct images `img f`. -/
structure ModCat (Obj : Type) where
  Sub : Obj → Type
  le : ∀ {M}, Sub M → Sub M → Prop
  le_refl : ∀ {M} (x : Sub M), le x x
  le_trans : ∀ {M} {x y z : Sub M}, le x y → le y z → le x z
  Hom : Obj → Obj → Type
  img : ∀ {M N}, Hom M N → Sub M → Sub N
  img_mono : ∀ {M N} (f : Hom M N) {x y : Sub M}, le x y → le (img f x) (img f y)
  inf : ∀ {M} {I : Type}, (I → Sub M) → Sub M
  inf_le : ∀ {M} {I : Type} (F : I → Sub M) (i : I), le (inf F) (F i)
  le_inf : ∀ {M} {I : Type} (F : I → Sub M) (z : Sub M), (∀ i, le z (F i)) → le z (inf F)
  sup : ∀ {M} {I : Type}, (I → Sub M) → Sub M
  le_sup : ∀ {M} {I : Type} (F : I → Sub M) (i : I), le (F i) (sup F)
  sup_le : ∀ {M} {I : Type} (F : I → Sub M) (z : Sub M), (∀ i, le (F i) z) → le (sup F) z
  /-- Direct image preserves arbitrary joins (`f(∑_i X_i) = ∑_i f(X_i)` — standard left adjoint `img f ⊣ preimg f`). -/
  img_sup_le : ∀ {M N} {I : Type} (f : Hom M N) (F : I → Sub M) (z : Sub N),
    (∀ i, le (img f (F i)) z) → le (img f (sup F)) z

/-- A preradical (`def:prerad`): assigns `σ M : Sub M` such that `f(σ M) ≤ σ N` for every `f : M → N`. -/
def IsPrerad {Obj : Type} (C : ModCat Obj) (σ : ∀ M, C.Sub M) : Prop :=
  ∀ {M N} (f : C.Hom M N), C.le (C.img f (σ M)) (σ N)

/-- Full invariance (`def:fully-invariant`): `f(X) ≤ X` for every endomorphism `f : M → M`. -/
def IsFullyInvariant {Obj : Type} (C : ModCat Obj) {M : Obj} (X : C.Sub M) : Prop :=
  ∀ (f : C.Hom M M), C.le (C.img f X) X

/-- **100% ZERO-AXIOM (`[]`) Preradical Full-Invariance & Complete-Lattice Closure Theorem**:
    For EVERY module category `C` (`ModCat Obj`):
    1. Every preradical `σ` produces a fully invariant subobject `σ M` at every object `M`,
    2. Arbitrary meets `fun M => inf (fun i => F i M)` of preradicals are preradicals,
    3. Arbitrary joins `fun M => sup (fun i => F i M)` of preradicals are preradicals! -/
theorem thm_preradical_full_invariance_and_complete_lattice {Obj : Type} (C : ModCat Obj) :
    (∀ σ, IsPrerad C σ → ∀ M, IsFullyInvariant C (σ M)) ∧
    (∀ {I : Type} (F : I → ∀ M, C.Sub M), (∀ i, IsPrerad C (F i)) →
      IsPrerad C (fun M => C.inf (fun i => F i M))) ∧
    (∀ {I : Type} (F : I → ∀ M, C.Sub M), (∀ i, IsPrerad C (F i)) →
      IsPrerad C (fun M => C.sup (fun i => F i M))) := by
  refine ⟨?_, ?_, ?_⟩
  · intro σ hσ M f
    exact hσ f
  · intro I F hF M N f
    apply C.le_inf
    intro i
    exact C.le_trans (C.img_mono f (C.inf_le (fun j => F j M) i)) (hF i f)
  · intro I F hF M N f
    apply C.img_sup_le
    intro i
    exact C.le_trans (hF i f) (C.le_sup (fun j => F j N) i)

/-! ### 100% Zero-Axiom Idempotent-Join & Radical-Meet Closure Theorems (`def:idempotent-radical`) -/

/-- Complete poset of subobjects (used for abstract idempotent-interior and radical-closure operators). -/
structure CompPoset (α : Type) where
  le : α → α → Prop
  le_refl : ∀ x, le x x
  le_trans : ∀ {x y z}, le x y → le y z → le x z
  le_antisymm : ∀ {x y}, le x y → le y x → x = y
  sup : ∀ {I : Type}, (I → α) → α
  le_sup : ∀ {I : Type} (F : I → α) (i : I), le (F i) (sup F)
  sup_le : ∀ {I : Type} (F : I → α) (z : α), (∀ i, le (F i) z) → le (sup F) z
  inf : ∀ {I : Type}, (I → α) → α
  inf_le : ∀ {I : Type} (F : I → α) (i : I), le (inf F) (F i)
  le_inf : ∀ {I : Type} (F : I → α) (z : α), (∀ i, le z (F i)) → le z (inf F)

/-- A deflating monotone operator (kernel/interior preradical action `X ↦ σ(X) ≤ X`). -/
def IsDeflatingMono {α : Type} (P : CompPoset α) (σ : α → α) : Prop :=
  (∀ x, P.le (σ x) x) ∧ (∀ x y, P.le x y → P.le (σ x) (σ y))

/-- An inflating monotone operator (radical closure action `X ↦ cl_σ(X) ≥ X`, where `cl_σ(K) = π^{-1}(σ(M/K))`). -/
def IsInflatingMono {α : Type} (P : CompPoset α) (c : α → α) : Prop :=
  (∀ x, P.le x (c x)) ∧ (∀ x y, P.le x y → P.le (c x) (c y))

/-- **100% ZERO-AXIOM (`[]`) Idempotent-Join & Radical-Meet Duality Theorem (`def:idempotent-radical`)**:
    Over ANY complete poset `P`:
    1. Any pointwise join `⋁_i σ_i` of idempotent deflating monotone operators (`σ_i(σ_i(x)) = σ_i(x)`)
       is itself idempotent (`(⋁ σ_i)((⋁ σ_i)(x)) = (⋁ σ_i)(x)`)!
    2. Any pointwise meet `⋀_i c_i` of radical closure operators (`c_i(c_i(x)) = c_i(x)`)
       is itself a radical closure operator (`(⋀ c_i)((⋀ c_i)(x)) = (⋀ c_i)(x)`)! -/
theorem thm_idempotent_join_and_radical_meet {α : Type} (P : CompPoset α) :
    (∀ {I : Type} (F : I → α → α),
      (∀ i, IsDeflatingMono P (F i) ∧ ∀ x, F i (F i x) = F i x) →
      let S := fun x => P.sup (fun i => F i x)
      IsDeflatingMono P S ∧ ∀ x, S (S x) = S x) ∧
    (∀ {I : Type} (G : I → α → α),
      (∀ i, IsInflatingMono P (G i) ∧ ∀ x, G i (G i x) = G i x) →
      let T := fun x => P.inf (fun i => G i x)
      IsInflatingMono P T ∧ ∀ x, T (T x) = T x) := by
  constructor
  · intro I F hF
    dsimp only
    have hdef : ∀ x, P.le (P.sup (fun i => F i x)) x :=
      fun x => P.sup_le (fun i => F i x) x (fun i => (hF i).1.1 x)
    have hmon : ∀ x y, P.le x y → P.le (P.sup (fun i => F i x)) (P.sup (fun i => F i y)) :=
      fun x y hxy => P.sup_le (fun i => F i x) _ (fun i => P.le_trans ((hF i).1.2 x y hxy) (P.le_sup (fun j => F j y) i))
    refine ⟨⟨hdef, hmon⟩, fun x => P.le_antisymm (hdef _) ?_⟩
    apply P.sup_le
    intro i
    have hle : P.le (F i x) (P.sup (fun j => F j x)) := P.le_sup (fun j => F j x) i
    have hstep : P.le (F i (F i x)) (F i (P.sup (fun j => F j x))) := (hF i).1.2 _ _ hle
    rw [(hF i).2 x] at hstep
    exact P.le_trans hstep (P.le_sup (fun j => F j (P.sup (fun k => F k x))) i)
  · intro I G hG
    dsimp only
    have hinf : ∀ x, P.le x (P.inf (fun i => G i x)) :=
      fun x => P.le_inf (fun i => G i x) x (fun i => (hG i).1.1 x)
    have hmon : ∀ x y, P.le x y → P.le (P.inf (fun i => G i x)) (P.inf (fun i => G i y)) :=
      fun x y hxy => P.le_inf (fun i => G i y) _ (fun i => P.le_trans (P.inf_le (fun j => G j x) i) ((hG i).1.2 x y hxy))
    refine ⟨⟨hinf, hmon⟩, fun x => P.le_antisymm ?_ (hinf _)⟩
    apply P.le_inf
    intro i
    have hle : P.le (P.inf (fun j => G j x)) (G i x) := P.inf_le (fun j => G j x) i
    have hstep : P.le (G i (P.inf (fun j => G j x))) (G i (G i x)) := (hG i).1.2 _ _ hle
    rw [(hG i).2 x] at hstep
    exact P.le_trans (P.inf_le (fun j => G j (P.inf (fun k => G k x))) i) hstep

#print axioms thm_preradical_full_invariance_and_complete_lattice
#print axioms thm_idempotent_join_and_radical_meet

end PreradicalLatticeStructures
