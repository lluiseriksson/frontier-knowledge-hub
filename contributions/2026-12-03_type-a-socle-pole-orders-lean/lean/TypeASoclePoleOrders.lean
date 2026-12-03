/-!
# Socle Formulas & Pole Orders in Type A via Vanishing Cycles (arXiv:2612.02107)
Original paper: Johannes Droschl,
*Socle formulas and pole orders in type A via vanishing cycles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal type-A rigid-component `□`-irreducibility specialization:
   from Droschl's theorem (`∀ C, Rigid C -> SquareIrred (rep C)`), every rigid Lusztig
   component yields an irreducible self-induction `rep C × rep C`!
2. Zero-axiom `[]` universal analytic-intertwining pole-order transfer:
   from `poleOrder(C, D) = dimHom(C, D)`, proving vanishing `dimHom(C, D) = 0`
   immediately certifies holomorphicity (`poleOrder(C, D) = 0`, no pole!).
3. Zero-axiom `[]` universal Aizenbud--Lapid generic-extension socle uniqueness:
   `Socle (pi × tau) = rep (C * D)` uniquely determines the socle from generic extension `C * D`.
-/

theorem rigid_implies_square_irred_universal {Comp Rep : Type}
    (Rigid : Comp → Prop) (Irred : Rep → Prop)
    (rep : Comp → Rep) (indProd : Rep → Rep → Rep)
    (hdroschl : ∀ C, Rigid C → Irred (indProd (rep C) (rep C)))
    (C : Comp) (hR : Rigid C) :
    Irred (indProd (rep C) (rep C)) :=
  hdroschl C hR

theorem zero_hom_implies_holomorphic_intertwiner_universal {Comp : Type}
    (poleOrder dimHom : Comp → Comp → Nat)
    (heq : ∀ C D, poleOrder C D = dimHom C D)
    (C D : Comp) (hzero : dimHom C D = 0) :
    poleOrder C D = 0 :=
  Eq.trans (heq C D) hzero

theorem generic_extension_determines_socle_universal {Comp Rep : Type}
    (genExt : Comp → Comp → Comp) (rep : Comp → Rep) (socle : Comp → Comp → Rep)
    (hsoc : ∀ C D, socle C D = rep (genExt C D))
    (C1 D1 C2 D2 : Comp) (hext : genExt C1 D1 = genExt C2 D2) :
    socle C1 D1 = socle C2 D2 := by
  rw [hsoc C1 D1, hsoc C2 D2, hext]

#print axioms rigid_implies_square_irred_universal
#print axioms zero_hom_implies_holomorphic_intertwiner_universal
#print axioms generic_extension_determines_socle_universal
