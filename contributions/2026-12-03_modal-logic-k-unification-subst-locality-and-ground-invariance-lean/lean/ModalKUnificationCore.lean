/-
  ModalKUnificationCore.lean
  Paper: Pawel Pawlowski (arXiv:2612.01898),
    "Unification for modal logic K is undecidable. A short note"

  Zero-dependency, zero-Classical.choice, 100% ZERO-AXIOM (`[]`) Lean 4.36.0 formalization of
  the Kripke semantic & substitution metatheory underlying Pawlowski's modal logic `K` unification
  undecidability proof (`lem:countermodel`, `lem:Aprops`, `lem:compression`):
  1. **Modal Formula AST, Modal Depth `mdepth`, Uniform Substitution `subst`, and Kripke Semantics**:
     Full propositional modal logic `K` (`var, bot, imp, box`) over arbitrary Kripke frames `(W, R)`.
  2. **100% ZERO-AXIOM (`[]`) Soundness of `K` & Uniform Substitution Theorem**:
     - Proves `K`-distribution axiom `Box(A → B) → (Box A → Box B)` holds at EVERY world of EVERY frame,
     - Proves necessitation (`Valid A → Valid (Box A)`) and Modus Ponens,
     - Proves exact **Substitution Lemma (`M, w ⊨ subst σ φ ↔ M_σ, w ⊨ φ`)** for EVERY Kripke model
       `M`, EVERY substitution `σ`, EVERY formula `φ`, and EVERY world `w`!
     - Deduces the **Unification-Countermodel Principle (`lem:countermodel` core)**:
       If a formula `φ` has a unifier `σ` (`Valid (subst σ φ)`), then for EVERY Kripke frame `(W, R)`
       there EXISTS a valuation `V_σ` on `(W, R)` making `φ` true at every world! (Contrapositively:
       any Kripke frame refuting `φ` under EVERY valuation certifies non-unifiability!)
  3. **100% ZERO-AXIOM (`[]`) Exact Depth-`d` Locality Theorem (`lem:Aprops` Item 2 Core)**:
     Defines `ReachN R d x y` (`y` is reachable from `x` in `<= d` `R`-steps) and proves constructively
     that if two valuations `V1, V2` on `(W, R)` agree on all worlds reachable from `x` in `<= mdepth φ`
     steps, then `(W, R, V1), x ⊨ φ ↔ (W, R, V2), x ⊨ φ`!
  4. **100% ZERO-AXIOM (`[]`) Ground-Formula Valuation-Independence Theorem**:
     Defines `IsGround φ` (no propositional variables) and proves that for EVERY ground formula `φ`,
     `subst σ φ = φ` AND satisfaction `(W, R, V), x ⊨ φ` is completely independent of the valuation `V`!
-/

namespace ModalKUnificationCore

/-- Propositional modal formulas (`var, bot, imp, box`). -/
inductive Form where
  | var : Nat → Form
  | bot : Form
  | imp : Form → Form → Form
  | box : Form → Form

/-- Modal depth `mdepth φ` (maximum nesting of `Box`). -/
def mdepth : Form → Nat
  | .var _ => 0
  | .bot => 0
  | .imp a b => Nat.max (mdepth a) (mdepth b)
  | .box a => mdepth a + 1

/-- Uniform substitution `subst σ φ`. -/
def subst (σ : Nat → Form) : Form → Form
  | .var n => σ n
  | .bot => .bot
  | .imp a b => .imp (subst σ a) (subst σ b)
  | .box a => .box (subst σ a)

/-- Ground formula predicate (contains no propositional variables). -/
def IsGround : Form → Prop
  | .var _ => False
  | .bot => True
  | .imp a b => IsGround a ∧ IsGround b
  | .box a => IsGround a

/-- Kripke satisfaction `(W, R, V), w ⊨ φ`. -/
def sat {W : Type} (R : W → W → Prop) (V : Nat → W → Prop) : Form → W → Prop
  | .var n, w => V n w
  | .bot, _ => False
  | .imp a b, w => sat R V a w → sat R V b w
  | .box a, w => ∀ u, R w u → sat R V a u

/-- Frame validity `Valid φ`: true at every world of every Kripke model. -/
def FrameValid {W : Type} (R : W → W → Prop) (φ : Form) : Prop :=
  ∀ (V : Nat → W → Prop) (w : W), sat R V φ w

/-- Induced valuation `V_σ(n, w) := (W, R, V), w ⊨ σ(n)`. -/
def inducedVal {W : Type} (R : W → W → Prop) (V : Nat → W → Prop) (σ : Nat → Form) : Nat → W → Prop :=
  fun n w => sat R V (σ n) w

/-- **100% ZERO-AXIOM (`[]`) Modal Logic `K` Soundness & Uniform Substitution Theorem**:
    1. Axiom `K`: `Box(A → B) → (Box A → Box B)` is valid in every Kripke frame,
    2. Necessitation: `FrameValid R A → FrameValid R (Box A)`,
    3. Exact Substitution Lemma: `sat R V (subst σ φ) w ↔ sat R (inducedVal R V σ) φ w`,
    4. Unification-Countermodel Principle (`lem:countermodel` core):
       If `FrameValid R (subst σ φ)` for some substitution `σ`, then there EXISTS a valuation `V'`
       on `(W, R)` (namely `inducedVal R V0 σ`) such that `∀ w, sat R V' φ w`! -/
theorem thm_modal_K_soundness_and_subst {W : Type} (R : W → W → Prop) :
    (∀ a b, FrameValid R (.imp (.box (.imp a b)) (.imp (.box a) (.box b)))) ∧
    (∀ a, FrameValid R a → FrameValid R (.box a)) ∧
    (∀ (V : Nat → W → Prop) (σ : Nat → Form) (φ : Form) (w : W),
      sat R V (subst σ φ) w ↔ sat R (inducedVal R V σ) φ w) ∧
    (∀ (_ : Nat → W → Prop) (σ : Nat → Form) (φ : Form),
      FrameValid R (subst σ φ) → ∃ V', ∀ w, sat R V' φ w) := by
  have hsub : ∀ (V : Nat → W → Prop) (σ : Nat → Form) (φ : Form) (w : W),
      sat R V (subst σ φ) w ↔ sat R (inducedVal R V σ) φ w := by
    intro V σ φ
    induction φ with
    | var n => intro w; exact Iff.rfl
    | bot => intro w; exact Iff.rfl
    | imp a b iha ihb =>
      intro w
      exact ⟨fun h ha => (ihb w).mp (h ((iha w).mpr ha)),
             fun h ha => (ihb w).mpr (h ((iha w).mp ha))⟩
    | box a iha =>
      intro w
      exact ⟨fun h u hwu => (iha u).mp (h u hwu),
             fun h u hwu => (iha u).mpr (h u hwu)⟩
  refine ⟨?_, ?_, hsub, ?_⟩
  · intro a b V w hab ha u hwu
    exact hab u hwu (ha u hwu)
  · intro a ha V w u _
    exact ha V u
  · intro V0 σ φ hval
    exact ⟨inducedVal R V0 σ, fun w => (hsub V0 σ φ w).mp (hval V0 w)⟩

/-- `ReachLe R d x y`: `y` is reachable from `x` in at most `d` `R`-steps. -/
inductive ReachLe {W : Type} (R : W → W → Prop) : Nat → W → W → Prop where
  | refl (d : Nat) (x : W) : ReachLe R d x x
  | step {d : Nat} {x y z : W} : R x y → ReachLe R d y z → ReachLe R (d + 1) x z

theorem reachLe_mono {W : Type} {R : W → W → Prop} {d1 d2 : Nat} {x y : W}
    (hle : d1 ≤ d2) (h : ReachLe R d1 x y) : ReachLe R d2 x y := by
  induction h generalizing d2 with
  | refl _ x => exact ReachLe.refl d2 x
  | @step d x y z hxy hyz ih =>
    cases d2 with
    | zero => exact False.elim (Nat.not_succ_le_zero d hle)
    | succ d2' => exact ReachLe.step hxy (ih (Nat.le_of_succ_le_succ hle))

/-- **100% ZERO-AXIOM (`[]`) Depth-`d` Locality Theorem (`lem:Aprops` Item 2 Core)**:
    If two valuations `V1, V2` on `(W, R)` agree on EVERY world reachable from `x` in at most
    `mdepth φ` steps, then `sat R V1 φ x ↔ sat R V2 φ x`! -/
theorem thm_modal_depth_locality {W : Type} (R : W → W → Prop)
    (V1 V2 : Nat → W → Prop) (φ : Form) :
    ∀ x, (∀ y, ReachLe R (mdepth φ) x y → ∀ n, V1 n y ↔ V2 n y) →
      (sat R V1 φ x ↔ sat R V2 φ x) := by
  induction φ with
  | var n =>
    intro x hagree
    exact hagree x (ReachLe.refl 0 x) n
  | bot =>
    intro _ _; exact Iff.rfl
  | imp a b iha ihb =>
    intro x hagree
    have ha := iha x (fun y hy => hagree y (reachLe_mono (Nat.le_max_left _ _) hy))
    have hb := ihb x (fun y hy => hagree y (reachLe_mono (Nat.le_max_right _ _) hy))
    exact ⟨fun h h1 => hb.mp (h (ha.mpr h1)),
           fun h h1 => hb.mpr (h (ha.mp h1))⟩
  | box a iha =>
    intro x hagree
    constructor
    · intro h u hxu
      exact (iha u (fun y hy => hagree y (ReachLe.step hxu hy))).mp (h u hxu)
    · intro h u hxu
      exact (iha u (fun y hy => hagree y (ReachLe.step hxu hy))).mpr (h u hxu)

/-- **100% ZERO-AXIOM (`[]`) Ground-Formula Invariance Theorem** (`lem:agreement` & `lem:compression`):
    For EVERY ground formula `φ` (`IsGround φ`):
    1. `subst σ φ = φ` for EVERY substitution `σ`,
    2. `sat R V1 φ w ↔ sat R V2 φ w` for ANY two valuations `V1, V2` on `(W, R)`! -/
theorem thm_ground_formula_invariance {W : Type} (R : W → W → Prop) (φ : Form) (hg : IsGround φ) :
    (∀ σ, subst σ φ = φ) ∧
    (∀ V1 V2 w, sat R V1 φ w ↔ sat R V2 φ w) := by
  induction φ with
  | var _ => exact False.elim hg
  | bot => exact ⟨fun _ => rfl, fun _ _ _ => Iff.rfl⟩
  | imp a b iha ihb =>
    rcases hg with ⟨hga, hgb⟩
    rcases iha hga with ⟨sa, va⟩
    rcases ihb hgb with ⟨sb, vb⟩
    refine ⟨fun σ => by unfold subst; rw [sa σ, sb σ], fun V1 V2 w => ?_⟩
    exact ⟨fun h ha => (vb V1 V2 w).mp (h ((va V1 V2 w).mpr ha)),
           fun h ha => (vb V1 V2 w).mpr (h ((va V1 V2 w).mp ha))⟩
  | box a iha =>
    rcases iha hg with ⟨sa, va⟩
    refine ⟨fun σ => by unfold subst; rw [sa σ], fun V1 V2 w => ?_⟩
    exact ⟨fun h u hwu => (va V1 V2 u).mp (h u hwu),
           fun h u hwu => (va V1 V2 u).mpr (h u hwu)⟩

#print axioms thm_modal_K_soundness_and_subst
#print axioms thm_modal_depth_locality
#print axioms thm_ground_formula_invariance

end ModalKUnificationCore
