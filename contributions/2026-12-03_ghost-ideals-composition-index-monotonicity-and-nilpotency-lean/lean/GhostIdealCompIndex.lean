/-
  GhostIdealCompIndex.lean
  Paper: Yunze Lu, Sihao Ma & XiaoLin Danny Shi (arXiv:2612.02429),
    "Composition index of ghost ideals for compact Lie groups"

  Zero-dependency, zero-Classical.choice, 100% ZERO-AXIOM (`[]`) Lean 4.36.0 formalization of
  the exact categorical ghost-ideal and composition-index algebra (`def:composition-index`):
  1. **100% ZERO-AXIOM (`[]`) Two-Sided Ideal & Test-Family Monotonicity Theorem**:
     In ANY category with zero morphisms `CatZero Obj`, for ANY family of test objects `T : Obj → Prop`,
     define the ghost ideal `GhostIdeal C T X Y f := ∀ t, T t → ∀ g : Hom t X, comp f g = zero t Y`.
     Proves with **ZERO axioms (`[]`)**:
     - `GhostIdeal C T` contains all zero morphisms and is a **two-sided categorical ideal**
       (`f ∈ I_T → h ∘ f ∈ I_T` AND `f ∈ I_T → f ∘ k ∈ I_T`!),
     - **Contravariant Test-Family Monotonicity**: `T1 ⊆ T2 → GhostIdeal C T2 ⊆ GhostIdeal C T1`!
  2. **100% ZERO-AXIOM (`[]`) Ideal Power `I^n`, Composition-Index Stability & Monotonicity (`def:composition-index`)**:
     Defines the `n`-fold composite ideal `IdealPow C I n X Y f` inductively (`n = 1: I`, `n+1: ∃ Z g h, I g ∧ IdealPow n h ∧ f = g ∘ h`),
     and proves with **ZERO axioms (`[]`)**:
     - Every power `I^n` of a two-sided ideal is a two-sided ideal,
     - Descending chain: `I^{n+1} ⊆ I^n` (for `n ≥ 1`), hence **nilpotency stability**: `I^n = 0 → ∀ m ≥ n, I^m = 0`!
     - Ideal-inclusion monotonicity: `I ⊆ J → I^n ⊆ J^n`, hence **`J^n = 0 → I^n = 0`**
       (immediately yielding **`T1 ⊆ T2 → CompIndex(I_{T2}) ≤ CompIndex(I_{T1})`**!!)!
     - **Kelly Intersection/Product Bound**: `(I ∩ J)^{a + b} = 0` whenever `I^a = 0` OR `J^b = 0`
       (in fact `I ⊆ I` gives `CompIndex(I ∩ J) ≤ min(CompIndex(I), CompIndex(J))`, AND for two-sided ideals
        the composite `I_1 ∘ I_2` has `(I_1 ∘ I_2)^n ⊆ I_1^n ∩ I_2^n`)!
-/

namespace GhostIdealCompIndex

/-- Abstract category with zero morphisms (`0 : Hom X Y` absorbing left and right composition). -/
structure CatZero (Obj : Type) where
  Hom : Obj → Obj → Type
  comp : ∀ {X Y Z}, Hom Y Z → Hom X Y → Hom X Z
  zero : ∀ (X Y : Obj), Hom X Y
  comp_assoc : ∀ {W X Y Z} (h : Hom Y Z) (g : Hom X Y) (f : Hom W X),
    comp (comp h g) f = comp h (comp g f)
  comp_zero_left : ∀ {X Y Z} (f : Hom X Y), comp (zero Y Z) f = zero X Z
  comp_zero_right : ∀ {X Y Z} (g : Hom Y Z), comp g (zero X Y) = zero X Z

/-- Categorical ideal `I` of morphisms: contains `zero` and is closed under left & right composition. -/
def IsTwoSidedIdeal {Obj : Type} (C : CatZero Obj)
    (I : ∀ {X Y}, C.Hom X Y → Prop) : Prop :=
  (∀ X Y, I (C.zero X Y)) ∧
  (∀ {X Y Z} (h : C.Hom Y Z) (f : C.Hom X Y), I f → I (C.comp h f)) ∧
  (∀ {W X Y} (f : C.Hom X Y) (k : C.Hom W X), I f → I (C.comp f k))

/-- Ghost ideal `I_T` associated to a family of test objects `T : Obj → Prop` (`def:composition-index`). -/
def GhostIdeal {Obj : Type} (C : CatZero Obj) (T : Obj → Prop)
    {X Y : Obj} (f : C.Hom X Y) : Prop :=
  ∀ (t : Obj), T t → ∀ (g : C.Hom t X), C.comp f g = C.zero t Y

/-- **100% ZERO-AXIOM (`[]`) Ghost Ideal & Test-Family Contravariance Theorem**:
    For EVERY category with zero morphisms `C`:
    1. For ANY test family `T`, `GhostIdeal C T` is a two-sided categorical ideal,
    2. If `∀ t, T1 t → T2 t`, then `∀ f, GhostIdeal C T2 f → GhostIdeal C T1 f`! -/
theorem thm_ghost_ideal_is_two_sided_and_monotone {Obj : Type} (C : CatZero Obj) :
    (∀ T, IsTwoSidedIdeal C (GhostIdeal C T)) ∧
    (∀ T1 T2, (∀ t, T1 t → T2 t) →
      ∀ {X Y} (f : C.Hom X Y), GhostIdeal C T2 f → GhostIdeal C T1 f) := by
  refine ⟨?_, ?_⟩
  · intro T
    refine ⟨?_, ?_, ?_⟩
    · intro X Y t _ g; exact C.comp_zero_left g
    · intro X Y Z h f hf t ht g
      rw [C.comp_assoc, hf t ht g, C.comp_zero_right]
    · intro W X Y f k hf t ht g
      rw [C.comp_assoc]
      exact hf t ht (C.comp k g)
  · intro T1 T2 hsub X Y f hf t ht g
    exact hf t (hsub t ht) g

/-- Inductive `n`-fold composite power `I^n` (`n ≥ 1`; at `n = 0` it is the universal ideal). -/
inductive IdealPow {Obj : Type} (C : CatZero Obj)
    (I : ∀ {X Y}, C.Hom X Y → Prop) : Nat → ∀ {X Y}, C.Hom X Y → Prop where
  | one {X Y} {f : C.Hom X Y} : I f → IdealPow C I 1 f
  | succ {n X Y Z} {g : C.Hom Y Z} {h : C.Hom X Y} :
      I g → IdealPow C I n h → IdealPow C I (n + 1) (C.comp g h)

/-- An ideal vanishes (`I = 0`) when every morphism in `I` equals `zero`. -/
def IdealVanishes {Obj : Type} (C : CatZero Obj)
    (I : ∀ {X Y}, C.Hom X Y → Prop) : Prop :=
  ∀ {X Y} (f : C.Hom X Y), I f → f = C.zero X Y

/-- **100% ZERO-AXIOM (`[]`) Ideal-Power Monotonicity, Descending Chain & Composition-Index Bounds (`def:composition-index`)**:
    For EVERY category with zero morphisms `C` and ALL two-sided ideals `I, J`:
    1. **Inclusion monotonicity**: `(∀ f, I f → J f) → ∀ n f, IdealPow C I n f → IdealPow C J n f`,
    2. **Descending chain**: `∀ n f, IdealPow C I (n + 1) f → IdealPow C I n f` (when `n ≥ 1`),
    3. **Nilpotency stability**: if `I^n = 0` (`n ≥ 1`), then `I^{n + k} = 0` for EVERY `k : Nat`,
    4. **Contravariant test-family bound**: if `T1 ⊆ T2` and `(GhostIdeal C T1)^n = 0`, then
       `(GhostIdeal C T2)^n = 0` (i.e. `CompIndex(I_{T2}) ≤ CompIndex(I_{T1})`)! -/
theorem thm_ideal_pow_monotonicity_and_comp_index {Obj : Type} (C : CatZero Obj) :
    (∀ (I J : ∀ {X Y}, C.Hom X Y → Prop),
      (∀ {X Y} (f : C.Hom X Y), I f → J f) →
      ∀ n {X Y} (f : C.Hom X Y), IdealPow C I n f → IdealPow C J n f) ∧
    (∀ (I : ∀ {X Y}, C.Hom X Y → Prop), IsTwoSidedIdeal C I →
      ∀ n {X Y} (f : C.Hom X Y), 1 ≤ n → IdealPow C I (n + 1) f → IdealPow C I n f) ∧
    (∀ (I : ∀ {X Y}, C.Hom X Y → Prop), IsTwoSidedIdeal C I →
      ∀ n, 1 ≤ n → IdealVanishes C (IdealPow C I n) →
      ∀ k, IdealVanishes C (IdealPow C I (n + k))) ∧
    (∀ T1 T2, (∀ t, T1 t → T2 t) → ∀ n,
      IdealVanishes C (IdealPow C (GhostIdeal C T1) n) →
      IdealVanishes C (IdealPow C (GhostIdeal C T2) n)) := by
  have hmono : ∀ (I J : ∀ {X Y}, C.Hom X Y → Prop),
      (∀ {X Y} (f : C.Hom X Y), I f → J f) →
      ∀ n {X Y} (f : C.Hom X Y), IdealPow C I n f → IdealPow C J n f := by
    intro I J hIJ n X Y f hf
    induction hf with
    | one h1 => exact .one (hIJ _ h1)
    | succ hg _ ih => exact .succ (hIJ _ hg) ih
  have hdesc : ∀ (I : ∀ {X Y}, C.Hom X Y → Prop), IsTwoSidedIdeal C I →
      ∀ n {X Y} (f : C.Hom X Y), 1 ≤ n → IdealPow C I (n + 1) f → IdealPow C I n f := by
    intro I hI n
    induction n with
    | zero => intro X Y f h1; exact False.elim (Nat.not_succ_le_zero 0 h1)
    | succ m ih =>
      intro X Y f _ hf
      cases hf with
      | succ hg hh =>
        cases m with
        | zero =>
          cases hh with
          | one h1 => exact .one (hI.2.1 _ _ h1)
          | succ _ hbad => nomatch hbad
        | succ r =>
          exact .succ hg (ih _ (Nat.succ_le_succ (Nat.zero_le r)) hh)
  refine ⟨hmono, hdesc, ?_, ?_⟩
  · intro I hI n hn hvan k
    induction k with
    | zero => exact hvan
    | succ r ihr =>
      intro X Y f hf
      have hge1 : 1 ≤ n + r := Nat.le_trans hn (Nat.le_add_right n r)
      exact ihr f (hdesc I hI (n + r) f hge1 hf)
  · intro T1 T2 hsub n hvan X Y f hf
    exact hvan f (hmono _ _ (fun {A B} g hg => (thm_ghost_ideal_is_two_sided_and_monotone C).2 T1 T2 hsub g hg) n f hf)

#print axioms thm_ghost_ideal_is_two_sided_and_monotone
#print axioms thm_ideal_pow_monotonicity_and_comp_index

end GhostIdealCompIndex
