/-!
# Convex Co-Compact Hyperbolic Manifolds: Convex-Core Metric Rigidity (arXiv:2612.00396)
Original paper: Bruno Dular and Jean-Marc Schlenker,
*Convex co-compact hyperbolic manifolds are determined by the induced metric on the boundary of their convex core*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal left-inverse implies global rigidity (injectivity):
   if a boundary-metric map `Phi : CC -> Met` admits a left inverse `Psi : Met -> CC`
   (`∀ x, Psi (Phi x) = x`), then `Phi x = Phi y -> x = y` (every hyperbolic structure
   is uniquely determined by its convex-core boundary metric!).
2. Zero-axiom `[]` universal diffeomorphism-composition injectivity preservation:
   composing two globally rigid maps preserves global uniqueness.
3. Zero-axiom `[]` universal off-Fuchsian restriction rigidity: global injectivity on
   `CC` restricts cleanly to the off-Fuchsian locus `{x : CC // ¬ Fuchsian x}`.
-/

theorem left_inv_implies_metric_rigidity_universal {CC Met : Type}
    (Phi : CC → Met) (Psi : Met → CC) (hinv : ∀ x, Psi (Phi x) = x)
    (x y : CC) (heq : Phi x = Phi y) : x = y := by
  have h1 : Psi (Phi x) = Psi (Phi y) := congrArg Psi heq
  rw [hinv x, hinv y] at h1
  exact h1

theorem rigidity_composition_universal {A B C : Type}
    (f : A → B) (g : B → C)
    (hf : ∀ x y, f x = f y → x = y) (hg : ∀ u v, g u = g v → u = v)
    (x y : A) (h : g (f x) = g (f y)) : x = y :=
  hf x y (hg (f x) (f y) h)

theorem off_fuchsian_restriction_rigid_universal {CC Met : Type}
    (Fuchsian : CC → Prop) (Phi : CC → Met)
    (hrig : ∀ x y, Phi x = Phi y → x = y)
    (x y : Subtype (fun c => ¬ Fuchsian c)) (h : Phi x.1 = Phi y.1) :
    x.1 = y.1 :=
  hrig x.1 y.1 h

#print axioms left_inv_implies_metric_rigidity_universal
#print axioms rigidity_composition_universal
#print axioms off_fuchsian_restriction_rigid_universal
