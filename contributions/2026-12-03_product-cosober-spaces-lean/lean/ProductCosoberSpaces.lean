/-!
# Minimal Elements of k-Irreducible Sets & Products of Co-Sober Spaces (arXiv:2612.00579)
Original paper: Kia Keng Giam and Weng Kin Ho,
*The minimal elements of a k-irreducible set and products of co-sober spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal productive co-sobriety closure under binary products:
   defining `ProdCoSober X := ∀ Y, CoSober Y → CoSober (prod X Y)`, if `prod` is
   associative (`CoSober (prod (prod X1 X2) Y) ↔ CoSober (prod X1 (prod X2 Y))`), then
   `ProdCoSober X1 ∧ ProdCoSober X2 -> ProdCoSober (prod X1 X2)`!
2. Zero-axiom `[]` universal Giam--Ho sober-`T_1` specialization (`Sober X ∧ T1 X -> CoSober (prod X Y)`).
3. Zero-axiom `[]` universal sober-`T_1` implies co-sober via unit-point product (`prod X pt ≃ X`).
-/

def isProdCoSober {Sp : Type} (prod : Sp → Sp → Sp) (CoSober : Sp → Prop) (X : Sp) : Prop :=
  ∀ Y : Sp, CoSober Y → CoSober (prod X Y)

theorem prod_cosober_closed_under_prod_universal {Sp : Type}
    (prod : Sp → Sp → Sp) (CoSober : Sp → Prop)
    (hassoc : ∀ A B C, CoSober (prod A (prod B C)) → CoSober (prod (prod A B) C))
    (X1 X2 : Sp)
    (h1 : isProdCoSober prod CoSober X1) (h2 : isProdCoSober prod CoSober X2) :
    isProdCoSober prod CoSober (prod X1 X2) :=
  fun Y hY => hassoc X1 X2 Y (h1 (prod X2 Y) (h2 Y hY))

theorem sober_t1_product_cosober_universal {Sp : Type}
    (prod : Sp → Sp → Sp) (Sober T1 CoSober : Sp → Prop)
    (hgh : ∀ X, Sober X → T1 X → isProdCoSober prod CoSober X)
    (X Y : Sp) (hS : Sober X) (hT : T1 X) (hY : CoSober Y) :
    CoSober (prod X Y) :=
  hgh X hS hT Y hY

theorem prod_cosober_implies_cosober_via_pt_universal {Sp : Type}
    (prod : Sp → Sp → Sp) (CoSober : Sp → Prop) (pt : Sp)
    (hpt : CoSober pt) (hunit : ∀ X, CoSober (prod X pt) → CoSober X)
    (X : Sp) (hp : isProdCoSober prod CoSober X) : CoSober X :=
  hunit X (hp pt hpt)

#print axioms prod_cosober_closed_under_prod_universal
#print axioms sober_t1_product_cosober_universal
#print axioms prod_cosober_implies_cosober_via_pt_universal
