/-
Wave DG-1 (arXiv:2612.02916 — Fernando Tohme):
Deep Current Sets (families of closure operators ordered by depth).

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice — ALL THREE HEADLINE THEOREMS ARE 100% ZERO-AXIOM []!):
1. `deep_consequence_requires_nonempty_evidence` (ZERO AXIOMS []): If evidence
   set A has ANY deep consequence x at depth d over surface 0 (x in C_d A,
   x not in C_0 A, x not in C_d empty), then A cannot be empty (¬ ∀ e, ¬ A e)!
2. `surface_closure_preserves_deep_closure` (ZERO AXIOMS []): Replacing
   evidence A by its surface closure C_0 A leaves every deeper closure C_d
   identically unchanged: C_d (C_0 A) x ↔ C_d A x!
3. `deep_consequence_depth_propagation` (ZERO AXIOMS []): Any deep consequence
   x of A at depth d1 <= d2 that is not already a pure law of depth d2
   (x not in C_d2 empty) remains a deep consequence of A at depth d2!
-/

namespace WaveDG1DeepCurrentSets

/-- Family of closure operators C : Nat -> (X -> Prop) -> (X -> Prop)
    ordered by depth (d1 <= d2 -> C d1 A <= C d2 A). -/
structure DepthClosureFamily (X : Type) where
  cl : Nat → (X → Prop) → (X → Prop)
  ext : ∀ d A x, A x → cl d A x
  mono : ∀ d A B, (∀ y, A y → B y) → ∀ x, cl d A x → cl d B x
  idem : ∀ d A x, cl d (cl d A) x → cl d A x
  depth_mono : ∀ d1 d2, d1 ≤ d2 → ∀ A x, cl d1 A x → cl d2 A x

def EmptyEv (X : Type) : X → Prop := fun _ => False

def IsDeepConsequence {X : Type} (F : DepthClosureFamily X) (d : Nat) (A : X → Prop) (x : X) : Prop :=
  F.cl d A x ∧ ¬ F.cl 0 A x ∧ ¬ F.cl d (EmptyEv X) x

/-- Theorem 1 (ZERO AXIOMS []): Any evidence set A admitting a deep consequence
    at depth d cannot be empty! -/
theorem deep_consequence_requires_nonempty_evidence {X : Type}
    (F : DepthClosureFamily X) (d : Nat) (A : X → Prop) (x : X)
    (hdeep : IsDeepConsequence F d A x) :
    ¬ (∀ y, ¬ A y) := by
  intro hempty
  have hsub : ∀ y, A y → EmptyEv X y := fun y hy => False.elim (hempty y hy)
  have hmem : F.cl d (EmptyEv X) x := F.mono d A (EmptyEv X) hsub x hdeep.1
  exact hdeep.2.2 hmem

/-- Theorem 2 (ZERO AXIOMS []): Surface closure invariance: for every depth d,
    C_d (C_0 A) coincides pointwise with C_d A! -/
theorem surface_closure_preserves_deep_closure {X : Type}
    (F : DepthClosureFamily X) (d : Nat) (A : X → Prop) (x : X) :
    F.cl d (F.cl 0 A) x ↔ F.cl d A x := by
  constructor
  · intro h
    have h0d : ∀ y, F.cl 0 A y → F.cl d A y := fun y hy => F.depth_mono 0 d (Nat.zero_le d) A y hy
    have hdd : F.cl d (F.cl d A) x := F.mono d (F.cl 0 A) (F.cl d A) h0d x h
    exact F.idem d A x hdd
  · intro h
    have hsub : ∀ y, A y → F.cl 0 A y := fun y hy => F.ext 0 A y hy
    exact F.mono d A (F.cl 0 A) hsub x h

/-- Theorem 3 (ZERO AXIOMS []): Depth propagation of deep consequences:
    if x is a deep consequence of A at depth d1 <= d2 and is not forced by
    depth-d2 assumptions alone, then x is a deep consequence of A at depth d2! -/
theorem deep_consequence_depth_propagation {X : Type}
    (F : DepthClosureFamily X) (d1 d2 : Nat) (hle : d1 ≤ d2)
    (A : X → Prop) (x : X)
    (hdeep1 : IsDeepConsequence F d1 A x)
    (hnotlaw2 : ¬ F.cl d2 (EmptyEv X) x) :
    IsDeepConsequence F d2 A x :=
  ⟨F.depth_mono d1 d2 hle A x hdeep1.1, hdeep1.2.1, hnotlaw2⟩

#print axioms deep_consequence_requires_nonempty_evidence
#print axioms surface_closure_preserves_deep_closure
#print axioms deep_consequence_depth_propagation

end WaveDG1DeepCurrentSets
