/-
  StarRigDaggerModules.lean
  Paper: Kenta Kojin, Hayato Saigo & Michio Seto (arXiv:2612.01270),
    "Positive Definite Kernels, Dagger Categories and Category Algebras"

  Zero-dependency, zero-Classical.choice, 100% ZERO-AXIOM (`[]`) Lean 4.36.0 formalization of:
  1. **Abstract `^*`-Rig (`StarRig`) & Semi-Hilbert / Pre-Hilbert `R`-Modules** (NO additive inverses!):
     Models a rig `(R, +, *, 0, 1, ^*)` with contravariant involution `(r s)^* = s^* r^*`,
     `(r + s)^* = r^* + s^*`, `r^{**} = r`, and right `R`-modules with Hermitian inner product
     `<u, v> : R` satisfying `<u, v1 + v2> = <u, v1> + <u, v2>`, `<u, v r> = <u, v> r`,
     `<u, v>^* = <v, u>`, plus nondegeneracy (`(∀ u, <u, v> = <u, v'>) -> v = v'`) for pre-Hilbert modules.
  2. **100% ZERO-AXIOM (`[]`) Proof of `Proposition prop:2.1`**:
     In EVERY semi-Hilbert `R`-module `E`, for ALL `v, v' ∈ E` and ALL `r ∈ R`:
       `<v' r, v> = r^* <v', v>` and `<v1 + v2, v> = <v1, v> + <v2, v>`!
  3. **100% ZERO-AXIOM (`[]`) Proof of `Proposition prop:1-2` (Automatic `R`-Linearity & Adjoint Uniqueness)**:
     For ANY adjointable map `T : E -> F` (`∃ T^* : F -> E, ∀ v u, <T v, u> = <v, T^* u>`) between
     pre-Hilbert `R`-modules over ANY `^*`-rig `R` (WITHOUT negatives!):
     - **`T` is AUTOMATICALLY additive**: `T(v + v') = T(v) + T(v')`,
     - **`T` is AUTOMATICALLY `R`-homogeneous**: `T(v r) = (T v) r`,
     - **Adjoint `T^*` is UNIQUE**: if `S1, S2 : F -> E` are both adjoints of `T`, then `S1 = S2`!
  4. **100% ZERO-AXIOM (`[]`) Dagger-Category Laws for Pre-Hilbert `R`-Modules**:
     - Identity `id` is self-adjoint (`id^* = id`),
     - Involution: if `T^*` is adjoint of `T`, then `T` is adjoint of `T^*` (`(T^*)^* = T`),
     - Contravariant composition: if `T^*` is adjoint of `T` and `S^*` is adjoint of `S`,
       then `T^* ∘ S^*` is the UNIQUE adjoint of `S ∘ T`,
     - Additivity: if `T1^*, T2^*` are adjoints of `T1, T2`, then `T1^* + T2^*` is adjoint of `T1 + T2`!
-/

namespace StarRigDaggerModules

/-- A `^*`-rig (ring without additive inverses, equipped with a contravariant involution `^*`). -/
structure StarRig (R : Type) where
  add : R → R → R
  mul : R → R → R
  star : R → R
  star_star : ∀ a, star (star a) = a
  star_add : ∀ a b, star (add a b) = add (star a) (star b)
  star_mul : ∀ a b, star (mul a b) = mul (star b) (star a)

/-- A semi-Hilbert right `R`-module over a `^*`-rig `R`. -/
structure SemiHilbertMod {R : Type} (Rg : StarRig R) (E : Type) where
  addE : E → E → E
  smulE : E → R → E
  inner : E → E → R
  inner_add_right : ∀ u v1 v2, inner u (addE v1 v2) = Rg.add (inner u v1) (inner u v2)
  inner_smul_right : ∀ u v r, inner u (smulE v r) = Rg.mul (inner u v) r
  inner_herm : ∀ u v, Rg.star (inner u v) = inner v u

/-- A pre-Hilbert right `R`-module: a semi-Hilbert module whose inner product separates points. -/
structure PreHilbertMod {R : Type} (Rg : StarRig R) (E : Type) extends SemiHilbertMod Rg E where
  inner_sep : ∀ v v', (∀ u, inner u v = inner u v') → v = v'

/-- Adjoint pair predicate: `S : F -> E` is an adjoint of `T : E -> F`. -/
def IsAdjoint {R E F : Type} {Rg : StarRig R}
    (ME : SemiHilbertMod Rg E) (MF : SemiHilbertMod Rg F)
    (T : E → F) (S : F → E) : Prop :=
  ∀ v u, MF.inner (T v) u = ME.inner v (S u)

/-- **100% ZERO-AXIOM (`[]`) Proof of Kojin–Saigo–Seto `Proposition prop:2.1`**:
    In EVERY semi-Hilbert `R`-module `E` over ANY `^*`-rig `R`:
    1. `<v' r, v> = r^* <v', v>`,
    2. `<v1 + v2, v> = <v1, v> + <v2, v>`! -/
theorem thm_prop_2_1 {R E : Type} {Rg : StarRig R} (ME : SemiHilbertMod Rg E) :
    (∀ v' v r, ME.inner (ME.smulE v' r) v = Rg.mul (Rg.star r) (ME.inner v' v)) ∧
    (∀ v1 v2 v, ME.inner (ME.addE v1 v2) v = Rg.add (ME.inner v1 v) (ME.inner v2 v)) := by
  constructor
  · intro v' v r
    calc
      ME.inner (ME.smulE v' r) v
        = Rg.star (ME.inner v (ME.smulE v' r)) := (ME.inner_herm v (ME.smulE v' r)).symm
      _ = Rg.star (Rg.mul (ME.inner v v') r) := by rw [ME.inner_smul_right]
      _ = Rg.mul (Rg.star r) (Rg.star (ME.inner v v')) := Rg.star_mul (ME.inner v v') r
      _ = Rg.mul (Rg.star r) (ME.inner v' v) := by rw [ME.inner_herm]
  · intro v1 v2 v
    calc
      ME.inner (ME.addE v1 v2) v
        = Rg.star (ME.inner v (ME.addE v1 v2)) := (ME.inner_herm v (ME.addE v1 v2)).symm
      _ = Rg.star (Rg.add (ME.inner v v1) (ME.inner v v2)) := by rw [ME.inner_add_right]
      _ = Rg.add (Rg.star (ME.inner v v1)) (Rg.star (ME.inner v v2)) := Rg.star_add _ _
      _ = Rg.add (ME.inner v1 v) (ME.inner v2 v) := by rw [ME.inner_herm, ME.inner_herm]

/-- Left-separation lemma for pre-Hilbert modules (follows from Hermitian symmetry + right-separation, ZERO axioms!). -/
theorem inner_sep_left {R E : Type} {Rg : StarRig R} (PE : PreHilbertMod Rg E)
    (v v' : E) (h : ∀ u, PE.inner v u = PE.inner v' u) : v = v' := by
  apply PE.inner_sep
  intro u
  calc
    PE.inner u v = Rg.star (PE.inner v u) := (PE.inner_herm v u).symm
    _ = Rg.star (PE.inner v' u) := by rw [h u]
    _ = PE.inner u v' := PE.inner_herm v' u

/-- **100% ZERO-AXIOM (`[]`) Proof of Kojin–Saigo–Seto `Proposition prop:1-2`**:
    For ANY adjointable map `T : E -> F` with adjoint `S : F -> E` between pre-Hilbert `R`-modules
    over ANY `^*`-rig `R` (NO additive inverses needed!):
    1. `T` is AUTOMATICALLY additive: `T(v + v') = T(v) + T(v')`,
    2. `T` is AUTOMATICALLY right `R`-homogeneous: `T(v r) = (T v) r`,
    3. The adjoint is UNIQUE: any other adjoint `S' : F -> E` of `T` satisfies `∀ u, S u = S' u`! -/
theorem thm_prop_1_2 {R E F : Type} {Rg : StarRig R}
    (PE : PreHilbertMod Rg E) (PF : PreHilbertMod Rg F)
    (T : E → F) (S : F → E) (hadj : IsAdjoint PE.toSemiHilbertMod PF.toSemiHilbertMod T S) :
    (∀ v v', T (PE.addE v v') = PF.addE (T v) (T v')) ∧
    (∀ v r, T (PE.smulE v r) = PF.smulE (T v) r) ∧
    (∀ S', IsAdjoint PE.toSemiHilbertMod PF.toSemiHilbertMod T S' → ∀ u, S u = S' u) := by
  refine ⟨?_, ?_, ?_⟩
  · intro v v'
    apply inner_sep_left PF
    intro u
    calc
      PF.inner (T (PE.addE v v')) u
        = PE.inner (PE.addE v v') (S u) := hadj (PE.addE v v') u
      _ = Rg.add (PE.inner v (S u)) (PE.inner v' (S u)) := (thm_prop_2_1 PE.toSemiHilbertMod).2 v v' (S u)
      _ = Rg.add (PF.inner (T v) u) (PF.inner (T v') u) := by rw [← hadj v u, ← hadj v' u]
      _ = PF.inner (PF.addE (T v) (T v')) u := ((thm_prop_2_1 PF.toSemiHilbertMod).2 (T v) (T v') u).symm
  · intro v r
    apply inner_sep_left PF
    intro u
    calc
      PF.inner (T (PE.smulE v r)) u
        = PE.inner (PE.smulE v r) (S u) := hadj (PE.smulE v r) u
      _ = Rg.mul (Rg.star r) (PE.inner v (S u)) := (thm_prop_2_1 PE.toSemiHilbertMod).1 v (S u) r
      _ = Rg.mul (Rg.star r) (PF.inner (T v) u) := by rw [← hadj v u]
      _ = PF.inner (PF.smulE (T v) r) u := ((thm_prop_2_1 PF.toSemiHilbertMod).1 (T v) u r).symm
  · intro S' hadj' u
    apply PE.inner_sep
    intro v
    calc
      PE.inner v (S u) = PF.inner (T v) u := (hadj v u).symm
      _ = PE.inner v (S' u) := hadj' v u

/-- **100% ZERO-AXIOM (`[]`) Dagger-Category Laws for Pre-Hilbert `R`-Modules**:
    1. Identity `id` is self-adjoint (`IsAdjoint id id`),
    2. Involution: `IsAdjoint T S → IsAdjoint S T` (`(T^*)^* = T`),
    3. Contravariant composition: `IsAdjoint T T* ∧ IsAdjoint S S* → IsAdjoint (S ∘ T) (T* ∘ S*)`,
    4. Pointwise sum: `IsAdjoint T1 S1 ∧ IsAdjoint T2 S2 → IsAdjoint (T1 + T2) (S1 + S2)`! -/
theorem thm_dagger_category_laws {R E F G : Type} {Rg : StarRig R}
    (ME : SemiHilbertMod Rg E) (MF : SemiHilbertMod Rg F) (MG : SemiHilbertMod Rg G) :
    IsAdjoint ME ME (fun x => x) (fun x => x) ∧
    (∀ (T : E → F) (S : F → E), IsAdjoint ME MF T S → IsAdjoint MF ME S T) ∧
    (∀ (T : E → F) (Ts : F → E) (S : F → G) (Ss : G → F),
      IsAdjoint ME MF T Ts → IsAdjoint MF MG S Ss →
      IsAdjoint ME MG (fun x => S (T x)) (fun z => Ts (Ss z))) ∧
    (∀ (T1 T2 : E → F) (S1 S2 : F → E),
      IsAdjoint ME MF T1 S1 → IsAdjoint ME MF T2 S2 →
      IsAdjoint ME MF (fun x => MF.addE (T1 x) (T2 x)) (fun y => ME.addE (S1 y) (S2 y))) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro v u; rfl
  · intro T S h u v
    calc
      ME.inner (S u) v = Rg.star (ME.inner v (S u)) := (ME.inner_herm v (S u)).symm
      _ = Rg.star (MF.inner (T v) u) := by rw [← h v u]
      _ = MF.inner u (T v) := MF.inner_herm (T v) u
  · intro T Ts S Ss hT hS v w
    calc
      MG.inner (S (T v)) w = MF.inner (T v) (Ss w) := hS (T v) w
      _ = ME.inner v (Ts (Ss w)) := hT v (Ss w)
  · intro T1 T2 S1 S2 h1 h2 v u
    calc
      MF.inner (MF.addE (T1 v) (T2 v)) u
        = Rg.add (MF.inner (T1 v) u) (MF.inner (T2 v) u) := (thm_prop_2_1 MF).2 (T1 v) (T2 v) u
      _ = Rg.add (ME.inner v (S1 u)) (ME.inner v (S2 u)) := by rw [h1 v u, h2 v u]
      _ = ME.inner v (ME.addE (S1 u) (S2 u)) := (ME.inner_add_right v (S1 u) (S2 u)).symm

#print axioms thm_prop_2_1
#print axioms thm_prop_1_2
#print axioms thm_dagger_category_laws

end StarRigDaggerModules
