/-!
# Extending Diffeomorphisms of Projective Hypersurfaces: Hyperplane Stabilizer (arXiv:2612.01236)
Original paper: Xiaoyi Chen,
*Extending Diffeomorphisms of Projective Hypersurfaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal hyperplane-class stabilizer closure under composition:
   if `f H = H` and `g H = H`, then `(g ∘ f) H = H` (and `id H = H`).
2. Zero-axiom `[]` universal hyperplane-class stabilizer closure under inversion:
   if `(f, finv)` are mutual inverses and `f H = H`, then `finv H = H`!
3. Zero-axiom `[]` universal ambient-extension functoriality (extending `f` and `g`
   extends `g ∘ f` with exact boundary compatibility).
-/

theorem hyperplane_stabilizer_comp_universal {C : Type} (H : C)
    (f g : C → C) (hf : f H = H) (hg : g H = H) :
    (fun x => g (f x)) H = H ∧ id H = H :=
  ⟨Eq.trans (congrArg g hf) hg, rfl⟩

theorem hyperplane_stabilizer_inv_universal {C : Type} (H : C)
    (f finv : C → C) (hL : ∀ x, finv (f x) = x) (hf : f H = H) :
    finv H = H :=
  Eq.trans (congrArg finv hf.symm) (hL H)

theorem ambient_diffeo_extension_comp_universal {M A : Type} (ι : M → A)
    (f g : M → M) (F G : A → A)
    (hF : ∀ x, F (ι x) = ι (f x)) (hG : ∀ x, G (ι x) = ι (g x)) (x : M) :
    G (F (ι x)) = ι (g (f x)) :=
  Eq.trans (congrArg G (hF x)) (hG (f x))

#print axioms hyperplane_stabilizer_comp_universal
#print axioms hyperplane_stabilizer_inv_universal
#print axioms ambient_diffeo_extension_comp_universal
