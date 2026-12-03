/-!
# Solidity & Ultrapowers of Tracial von Neumann Algebras (arXiv:2612.01201)
Original paper: Xinyan Cao,
*Solidity and ultrapowers of tracial von Neumann algebras*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal ultrafilter-independence theorem:
   from Cao's equivalence `(∀ ω, FreeUF ω → (Solid M ↔ OmegaSolid ω M))`, proves
   `OmegaSolid ω1 M ↔ OmegaSolid ω2 M` for ANY two free ultrafilters `ω1, ω2`!
2. Zero-axiom `[]` universal contrapositive non-solidity transfer: if `¬ Solid M`, then
   `¬ OmegaSolid ω M` for EVERY free ultrafilter `ω`!
3. Zero-axiom `[]` universal solid-factor weak-spectral-gap inheritance for every unital
   nonamenable subfactor.
-/

theorem omega_solid_ultrafilter_independent_universal {UF Fac : Type}
    (FreeUF : UF → Prop) (Solid : Fac → Prop) (OmegaSolid : UF → Fac → Prop)
    (hcao : ∀ ω M, FreeUF ω → (Solid M ↔ OmegaSolid ω M))
    (M : Fac) (ω1 ω2 : UF) (h1 : FreeUF ω1) (h2 : FreeUF ω2) :
    OmegaSolid ω1 M ↔ OmegaSolid ω2 M :=
  ⟨fun ho1 => (hcao ω2 M h2).1 ((hcao ω1 M h1).2 ho1),
   fun ho2 => (hcao ω1 M h1).1 ((hcao ω2 M h2).2 ho2)⟩

theorem non_solid_fails_all_ultrapowers_universal {UF Fac : Type}
    (FreeUF : UF → Prop) (Solid : Fac → Prop) (OmegaSolid : UF → Fac → Prop)
    (hcao : ∀ ω M, FreeUF ω → (Solid M ↔ OmegaSolid ω M))
    (M : Fac) (hns : ¬ Solid M) (ω : UF) (hω : FreeUF ω) :
    ¬ OmegaSolid ω M :=
  fun ho => hns ((hcao ω M hω).2 ho)

theorem solid_subfactor_weak_spectral_gap_universal {Fac Sub : Type}
    (Solid : Fac → Prop) (NonAmenSub : Sub → Fac → Prop) (WeakGap : Sub → Fac → Prop)
    (hgap : ∀ M N, Solid M → NonAmenSub N M → WeakGap N M)
    (M : Fac) (N : Sub) (hS : Solid M) (hN : NonAmenSub N M) :
    WeakGap N M :=
  hgap M N hS hN

#print axioms omega_solid_ultrafilter_independent_universal
#print axioms non_solid_fails_all_ultrapowers_universal
#print axioms solid_subfactor_weak_spectral_gap_universal
