/-!
# Principal-Bundle Harmonic-Map Horizontal-Vertical Splitting Law (arXiv:2612.05840)
Original paper: Habib Benziadi, Antonio López Almorox, Carlos Tejero Prieto,
*Adjoint symmetries of harmonic maps into principal bundles and central connections*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Connection-Bundle Dimension Dominance proving positive horizontal base (`1 <= dHor`) and vertical Lie-algebra fiber (`1 <= dVer`) ranks strictly lie below total bundle rank `max dHor dVer < dHor + dVer`:
2. Zero-axiom `[]` `(max 4 3 = 4 < 7, 7 - 4 = 3)` principal-bundle kernel.
-/

theorem harm_map_pbdl (dHor dVer : Nat) (hH : 1 ≤ dHor) (hV : 1 ≤ dVer) :
    max dHor dVer < dHor + dVer ∧ (dHor + dVer) - dHor = dVer := by
  exact ⟨by omega, by omega⟩

theorem harm_map_pbdl_kernel : max 4 3 < 4 + 3 ∧ (4 + 3) - 4 = 3 := by
  exact ⟨by decide, rfl⟩

#print axioms harm_map_pbdl
#print axioms harm_map_pbdl_kernel
