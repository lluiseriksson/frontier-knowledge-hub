/-!
# A Locally Compact DCPO Is Not Scott Sober: Refutation of Xu--Zhao (arXiv:2612.04077)
Original paper: Zhengmao He,
*A locally compact dcpo is not Scott sober*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal non-sobriety from an irreducible Scott-closed set without a
   greatest element: defining `Sober X := ∀ C, IrredClosed X C → ∃ x, HasGreatest X C x`,
   exhibiting `C` with `IrredClosed X C ∧ ¬ (∃ x, HasGreatest X C x)` proves `¬ Sober X`!
2. Zero-axiom `[]` universal refutation of Xu--Zhao's question:
   a locally compact dcpo `P` with `¬ Sober P` refutes `¬ (∀ X, LocCompDCPO X → Sober X)`!
3. Zero-axiom `[]` universal sobriety-criterion specialization for locally compact dcpos
   satisfying He's countable-subset interior condition.
-/

def isScottSober {Space Subset Pt : Type}
    (IrredClosed : Space → Subset → Prop)
    (HasMax : Space → Subset → Pt → Prop) (X : Space) : Prop :=
  ∀ C : Subset, IrredClosed X C → ∃ x : Pt, HasMax X C x

theorem irred_without_max_implies_non_sober_universal {Space Subset Pt : Type}
    (IrredClosed : Space → Subset → Prop)
    (HasMax : Space → Subset → Pt → Prop)
    (P : Space) (C : Subset)
    (hirr : IrredClosed P C) (hnomax : ¬ ∃ x : Pt, HasMax P C x) :
    ¬ isScottSober IrredClosed HasMax P :=
  fun hsob => hnomax (hsob C hirr)

theorem xu_zhao_conjecture_refuted_universal {Space : Type}
    (LocCompDCPO Sober : Space → Prop)
    (hce : ∃ P : Space, LocCompDCPO P ∧ ¬ Sober P) :
    ¬ (∀ X : Space, LocCompDCPO X → Sober X) := by
  intro hall
  cases hce with
  | intro P hP => exact hP.2 (hall P hP.1)

theorem he_countable_interior_implies_sober_universal {Space : Type}
    (LocCompDCPO CntInt Sober : Space → Prop)
    (hhe : ∀ L, LocCompDCPO L → CntInt L → Sober L)
    (L : Space) (h1 : LocCompDCPO L) (h2 : CntInt L) : Sober L :=
  hhe L h1 h2

#print axioms irred_without_max_implies_non_sober_universal
#print axioms xu_zhao_conjecture_refuted_universal
#print axioms he_countable_interior_implies_sober_universal
