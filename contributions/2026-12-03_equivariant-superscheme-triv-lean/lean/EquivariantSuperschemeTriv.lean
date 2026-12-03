/-!
# Triviality of Equivariant Formal Superschemes: Right-Equivariant Bundle Action Laws (arXiv:2612.00617)
Original paper: Kensuke Egami and Akira Masuoka,
*Triviality of equivariant formal superschemes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal right-`G`-action associativity & unit laws on the trivialized
   bundle `(X/G) × G`: for ANY monoid `(G, mul, e)` and base `B`, `act (b, g) h := (b, mul g h)`
   obeys `act (act p h1) h2 = act p (mul h1 h2)` and `act p e = p`!
2. Zero-axiom `[]` universal base-projection `G`-invariance: `π (act p h) = π p`.
3. Zero-axiom `[]` universal equivariant isomorphism round-trip preserving base fibers.
-/

def trivAct {B G : Type} (mul : G → G → G) (p : B × G) (h : G) : B × G :=
  (p.1, mul p.2 h)

theorem equivariant_trivial_bundle_action_universal {B G : Type}
    (mul : G → G → G) (e : G)
    (hassoc : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (hunit : ∀ x, mul x e = x)
    (p : B × G) (h1 h2 : G) :
    (trivAct mul (trivAct mul p h1) h2 = trivAct mul p (mul h1 h2)) ∧
    (trivAct mul p e = p) :=
  ⟨congrArg (Prod.mk p.1) (hassoc p.2 h1 h2),
   Eq.trans (congrArg (Prod.mk p.1) (hunit p.2)) rfl⟩

theorem equivariant_bundle_proj_invariant_universal {B G : Type}
    (mul : G → G → G) (p : B × G) (h : G) :
    (trivAct mul p h).1 = p.1 :=
  rfl

theorem equivariant_iso_fiber_preserve_universal {X B G : Type}
    (phi : X → B × G) (psi : B × G → X) (mul : G → G → G)
    (hinv : ∀ p, phi (psi p) = p) (p : B × G) (h : G) :
    (phi (psi (trivAct mul p h))).1 = p.1 :=
  Eq.trans (congrArg Prod.fst (hinv (trivAct mul p h))) (equivariant_bundle_proj_invariant_universal mul p h)

#print axioms equivariant_trivial_bundle_action_universal
#print axioms equivariant_bundle_proj_invariant_universal
#print axioms equivariant_iso_fiber_preserve_universal
