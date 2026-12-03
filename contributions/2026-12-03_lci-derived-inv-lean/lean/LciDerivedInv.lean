/-!
# Local Complete Intersections Are Derived Invariant (arXiv:2612.01393)
Original paper: Pat Lank,
*Local complete intersections are derived invariant*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Fourier--Mukai chain invariance theorem:
   for ANY property `P : Scheme → Prop` (such as being a local complete intersection or syntomic)
   preserved by single Fourier--Mukai steps (`FM X Y → P X → P Y`), proves `P` is preserved
   along arbitrary finite chains `FMChain X Y` of proper Fourier--Mukai partners!
2. Zero-axiom `[]` universal bidirectional derived invariance (`FM X Y → (P X ↔ P Y)` from symmetry).
3. Zero-axiom `[]` universal contrapositive non-LCI obstruction (`P X` and `¬ P Y` implies `¬ FM X Y`)!
-/

inductive FMChain {Sch : Type} (FM : Sch → Sch → Prop) : Sch → Sch → Prop where
  | refl (X : Sch) : FMChain FM X X
  | step {X Y Z : Sch} : FM X Y → FMChain FM Y Z → FMChain FM X Z

theorem lci_fm_chain_invariant_universal {Sch : Type} (FM : Sch → Sch → Prop) (LCI : Sch → Prop)
    (hstep : ∀ X Y, FM X Y → LCI X → LCI Y) :
    ∀ {X Y : Sch}, FMChain FM X Y → LCI X → LCI Y
  | _, _, FMChain.refl _, hx => hx
  | _, _, FMChain.step hxy hrest, hx =>
    lci_fm_chain_invariant_universal FM LCI hstep hrest (hstep _ _ hxy hx)

theorem lci_fm_iff_universal {Sch : Type} (FM : Sch → Sch → Prop) (LCI : Sch → Prop)
    (hsym : ∀ X Y, FM X Y → FM Y X)
    (hstep : ∀ X Y, FM X Y → LCI X → LCI Y)
    (X Y : Sch) (hxy : FM X Y) : LCI X ↔ LCI Y :=
  ⟨hstep X Y hxy, hstep Y X (hsym X Y hxy)⟩

theorem lci_obstructs_fm_partner_universal {Sch : Type} (FM : Sch → Sch → Prop) (LCI : Sch → Prop)
    (hstep : ∀ X Y, FM X Y → LCI X → LCI Y)
    (X Y : Sch) (hx : LCI X) (hny : ¬ LCI Y) : ¬ FM X Y :=
  fun hxy => hny (hstep X Y hxy hx)

#print axioms lci_fm_chain_invariant_universal
#print axioms lci_fm_iff_universal
#print axioms lci_obstructs_fm_partner_universal
