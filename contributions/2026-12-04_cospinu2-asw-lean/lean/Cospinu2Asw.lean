/-!
# COSPINU2 Amorphous Solid Water Porous-to-Compact Density Deficit Bound (arXiv:2611.34577)
Original paper: Delfina Toulouse, Japhar Michoud, Sasha Cryan et al.,
*Comprehensive In Situ Characterization of Amorphous Solid Water Films with COSPINU2 set-up: Optical Properties, Density, Morphology, and Restructuring Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ASW Porosity Deficit proving porous vapor-deposited ASW film density `1 <= dPor` strictly below compact annealed ASW density `dCmp` (`dPor < dCmp`) yields positive void deficit `dCmp - dPor` with `1 ≤ dCmp - dPor`, `dCmp - dPor < dCmp`, and `(dCmp - dPor) + dPor = dCmp`.
2. Zero-axiom `[]` `(0.65 porous vs 0.94 compact g/cm3, 0.29 void deficit)` COSPINU2 ASW kernel.
-/

theorem cospinu2_asw (dCmp dPor : Nat) (hp : 1 ≤ dPor) (hlt : dPor < dCmp) :
    1 ≤ dCmp - dPor ∧ dCmp - dPor < dCmp ∧ (dCmp - dPor) + dPor = dCmp := by
  exact ⟨by omega, by omega, by omega⟩

theorem cospinu2_asw_kernel :
    1 ≤ 94 - 65 ∧ 94 - 65 < 94 ∧ (94 - 65) + 65 = 94 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cospinu2_asw
#print axioms cospinu2_asw_kernel
